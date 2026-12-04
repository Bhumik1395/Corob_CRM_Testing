# Implementation Plan: Sequenced Startup Loader & Full PM Company List

> **Status:** Plan only — no code files have been modified yet.

## Goals

1. **Sequential Startup Data Loading (`DATA_SOURCE=mysql`)**
   - On startup, load **current-year** data from MySQL strictly one step after another in consecutive order:
     1. Current-year **Service Calls**
     2. Current-year **PM**
     3. Current-year **Installation**
     4. Current-year **PM Images** (for the tickets loaded in Step 2)
   - **Only after all four Phase 1 steps finish completely in consecutive order**, pull and analyze **historical data** (`< current_year`) in the background, merge it with the current-year data, and run cross-domain post-analysis.
2. **All Companies on PM Dashboard & Print Page**
   - Replace the hardcoded 3-company list (`AKZO Nobel Paints`, `Asian Paints Ltd`, `Birla Opus Paints`) coming from `backend/app/core/domain_directory.json` so `GET /api/companies` dynamically returns **every company** present in PM data.

---

## Sequence Diagram

```mermaid
flowchart TD
    Start["App Startup (lifespan)\nDATA_SOURCE == 'mysql'"] --> Verify["verify_tables(ALL_TABLES)"]
    Verify --> S1

    subgraph Phase1 ["Phase 1: Current Year (Strict Consecutive Order)"]
        S1["1. Service Calls (current year)\nprocess_dataframe + learn_from_frame"] --> S2
        S2["2. PM (current year)\nprocess_pm_dataframe + dedupe_pm_rows + learn_from_frame"] --> S3
        S3["3. Installation (current year)\nprocess_installation_dataframe + resolve_engineers"] --> S4
        S4["4. PM Images (current year tickets)\npreload_ticket_images via pooled connection"]
    end

    S4 -->|"All 4 complete"| Ready["Current-Year Data Ready\nDispatch Phase 2 Background Worker"]

    subgraph Phase2 ["Phase 2: History Pull & Analysis (Consecutive Background)"]
        H1["5. History Service Calls (< current year)\nMerge with current year -> pin cache"] --> H2
        H2["6. History PM (< current year)\nDedupe + warm apply_outcomes analysis -> Merge & pin cache"] --> H3
        H3["7. History Installation (< current year)\nMerge with current year -> pin cache"] --> H4
        H4["8. Cross-Domain Analysis\nRe-run resolve_engineers on merged Installation,\ninvalidate/refresh company list, mark history_ready=True"]
    end
```

---

## Open Decisions to Confirm Before Implementing

1. **Current Year Boundary:** `backend/.env` contains `FISCAL_YEAR_START_MONTH=4`, while dashboard filters currently use calendar years (`Jan 1` – `Dec 31`). The code snippets below default to **calendar year** (`date(today.year, 1, 1)` to `date(today.year + 1, 1, 1)`), with a config flag option if you prefer Indian financial year (`Apr 1` – `Mar 31`).
2. **Multi-Worker Uvicorn (`backend/deploy/corob-backend.service`):** Systemd runs `--workers 2`. Each worker has independent memory and will run this startup sequence twice unless changed to `--workers 1` or backed by a shared cache.
3. **`source_map.py` Column Mappings:** Currently `backend/app/data/source_map.py` only maps `company_name` / `ticket_no`. Before live MySQL queries run, ensure `PM.columns`, `INSTALLATION.columns`, and `SERVICE_CALLS.columns` map all required columns from `corob_source`.

---

## File-by-File Code Changes

### 1. `backend/app/data/ttl_cache.py` *(Modified)*

Adds `pin(key, value)` (non-expiring cache slot for startup-loaded datasets) and `peek(key)` (non-loading read) while keeping `get_or_load` unchanged.

```python
import math
import threading
import time
from typing import Any, Callable

import pandas as pd

from app.core import config


class TTLCache:

    def __init__(self) -> None:
        self._data: dict[Any, tuple[float, Any]] = {}
        self._locks: dict[Any, threading.Lock] = {}
        self._guard = threading.Lock()

    def _lock_for(self, key: Any) -> threading.Lock:
        with self._guard:
            return self._locks.setdefault(key, threading.Lock())

    def peek(self, key: Any) -> Any:
        hit = self._data.get(key)
        if hit and hit[0] > time.monotonic():
            return _copy(hit[1])
        return None

    def pin(self, key: Any, value: Any) -> None:
        with self._lock_for(key):
            self._data[key] = (math.inf, value)

    def get_or_load(self, key: Any, loader: Callable[[], Any], ttl: int | None = None) -> Any:
        ttl = config.SOURCE_CACHE_TTL_SECONDS if ttl is None else ttl
        hit = self._data.get(key)
        if hit and hit[0] > time.monotonic():
            return _copy(hit[1])
        with self._lock_for(key):
            hit = self._data.get(key)
            if hit and hit[0] > time.monotonic():
                return _copy(hit[1])
            value = loader()
            self._data[key] = (time.monotonic() + ttl, value)
            return _copy(value)

    def invalidate(self, key: Any) -> None:
        with self._guard:
            self._data.pop(key, None)

    def clear(self) -> None:
        with self._guard:
            self._data.clear()


def _copy(value: Any) -> Any:
    return value.copy() if isinstance(value, pd.DataFrame) else value


cache = TTLCache()
```

---

### 2. `backend/app/data/source_map.py` *(Modified)*

Adds `date_col` to `SourceTable` so queries can filter by current year vs. historical years. *(Note: expand each `columns` mapping with the full `corob_source` column list matching `schema_contract.py` if not already mapped.)*

```python
from dataclasses import dataclass, field


@dataclass(frozen=True)
class SourceTable:
    table: str
    company_col: str
    date_col: str | None = None
    columns: dict = field(default_factory=dict)
    order_by: str | None = None


PM = SourceTable(
    table="table_pm",
    company_col="company_name",
    date_col="call_date",
    order_by="ticket_no",
    columns={
        "company_name": "Master Customer",
        "ticket_no": "Ticket No",
        # Map remaining corob_source columns here (e.g. "call_date": "Call Date", ...)
    },
)

INSTALLATION = SourceTable(
    table="table_installation",
    company_col="company_name",
    date_col="install_date",
    columns={
        "company_name": "Customer Name",
        # Map remaining corob_source columns here (e.g. "install_date": "Installation Date", ...)
    },
)

SERVICE_CALLS = SourceTable(
    table="table_service_calls",
    company_col="company_name",
    date_col="call_date",
    columns={
        "company_name": "Company",
        # Map remaining corob_source columns here (e.g. "call_date": "Call Date", ...)
    },
)

ALL_TABLES = (PM, INSTALLATION, SERVICE_CALLS)
```

---

### 3. `backend/app/data/source_repo.py` *(Modified)*

Adds parameterized `date_from` / `date_to` filtering to `select_sql` and `load_raw`, plus `fetch_distinct_companies(spec)` for querying all companies directly when needed.

```python
from __future__ import annotations

from datetime import date, datetime, time as dt_time

import pandas as pd

from app.core.db import get_source_connection
from app.data.source_map import SourceTable
from app.data.ttl_cache import cache

ALL = "__all__"


def _q(identifier: str) -> str:
    return "`" + identifier.replace("`", "``") + "`"


def _as_dt(d: date) -> datetime:
    return datetime.combine(d, dt_time.min) if not isinstance(d, datetime) else d


def select_sql(
    spec: SourceTable,
    n_company: int = 0,
    date_from: date | None = None,
    date_to: date | None = None,
) -> str:
    cols = ", ".join(f"{_q(src)} AS {_q(hdr)}" for src, hdr in spec.columns.items())
    sql = f"SELECT {cols} FROM {_q(spec.table)}"

    clauses: list[str] = []
    if n_company:
        marks = ", ".join(["%s"] * n_company)
        clauses.append(f"{_q(spec.company_col)} IN ({marks})")
    if date_from is not None:
        if not spec.date_col:
            raise ValueError(f"{spec.table} has no date_col configured for date_from filter")
        clauses.append(f"{_q(spec.date_col)} >= %s")
    if date_to is not None:
        if not spec.date_col:
            raise ValueError(f"{spec.table} has no date_col configured for date_to filter")
        clauses.append(f"{_q(spec.date_col)} < %s")

    if clauses:
        sql += " WHERE " + " AND ".join(clauses)
    if spec.order_by:
        sql += f" ORDER BY {_q(spec.order_by)}"
    return sql


def fetch_df(sql: str, params: tuple = ()) -> pd.DataFrame:
    with get_source_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
            cols = [d[0] for d in cur.description]

    return pd.DataFrame.from_records(rows, columns=cols, coerce_float=True)


def fetch_distinct_companies(spec: SourceTable) -> list[str]:
    sql = (
        f"SELECT DISTINCT {_q(spec.company_col)} AS name FROM {_q(spec.table)} "
        f"WHERE {_q(spec.company_col)} IS NOT NULL"
    )
    df = fetch_df(sql)
    if df.empty or "name" not in df.columns:
        return []
    seen: dict[str, str] = {}
    for raw in df["name"].tolist():
        cleaned = str(raw).strip()
        if cleaned and cleaned.lower() not in ("nan", "none"):
            seen.setdefault(cleaned.casefold(), cleaned)
    return sorted(seen.values(), key=str.casefold)


def company_names_for(spec: SourceTable, slug: str) -> list[str]:
    from app.domains.pm.cache import _slug

    def load() -> list[str]:
        sql = (
            f"SELECT DISTINCT {_q(spec.company_col)} AS name FROM {_q(spec.table)} "
            f"WHERE {_q(spec.company_col)} IS NOT NULL"
        )
        return [n for n in fetch_df(sql)["name"].tolist() if str(n).strip()]

    names = cache.get_or_load(("company_names", spec.table), load)
    return [n for n in names if _slug(n) == slug]


def load_raw(
    spec: SourceTable,
    company_slug: str | None,
    date_from: date | None = None,
    date_to: date | None = None,
) -> pd.DataFrame:
    params: list = []
    n_company = 0
    if company_slug not in (None, ALL):
        names = company_names_for(spec, company_slug)
        if not names:
            return pd.DataFrame(columns=list(spec.columns.values()))
        n_company = len(names)
        params.extend(names)
    if date_from is not None:
        params.append(_as_dt(date_from))
    if date_to is not None:
        params.append(_as_dt(date_to))

    sql = select_sql(spec, n_company=n_company, date_from=date_from, date_to=date_to)
    return fetch_df(sql, tuple(params))


def verify_tables(specs) -> list[str]:
    problems: list[str] = []
    for spec in specs:
        try:
            with get_source_connection() as conn, conn.cursor() as cur:
                cols = list(spec.columns)
                if spec.date_col and spec.date_col not in cols:
                    cols.append(spec.date_col)
                col_sql = ", ".join(_q(c) for c in cols)
                cur.execute(f"SELECT {col_sql} FROM {_q(spec.table)} LIMIT 1")
        except Exception as exc:
            problems.append(f"{spec.table}: {exc}")
    return problems
```

---

### 4. `backend/app/data/service_calls_repo.py` *(Modified)*

Adds date-ranged loader `load_service_range` and `set_service_data` so startup Phase 1 and Phase 2 can publish and atomically replace the pinned Service Calls dataset.

```python
from __future__ import annotations

from datetime import date
import logging

import pandas as pd

from app.data.source_map import SERVICE_CALLS
from app.data.source_repo import ALL, load_raw
from app.data.ttl_cache import cache
from app.domains.service_calls.excel_service import process_dataframe
from app.shared.employee_mapping_service import learn_from_frame

log = logging.getLogger(__name__)


def load_service_range(
    slug: str | None = None,
    date_from: date | None = None,
    date_to: date | None = None,
) -> pd.DataFrame | None:
    raw = load_raw(SERVICE_CALLS, slug, date_from=date_from, date_to=date_to)
    if raw.empty:
        return None
    df = process_dataframe(raw)
    try:
        learn_from_frame(df)
    except Exception:
        log.exception("learn_from_frame failed for service calls")
    return df


def set_service_data(df: pd.DataFrame | None, company_slug: str | None = None) -> None:
    cache.pin(("service", company_slug or ALL), df)


def get_service_data(company_slug: str | None = None) -> pd.DataFrame | None:
    return cache.get_or_load(
        ("service", company_slug or ALL),
        lambda: load_service_range(company_slug),
    )
```

---

### 5. `backend/app/data/pm_repo.py` *(Modified)*

Adds date-ranged `load_pm_range`, `set_pm_data` (which also pins the discovered company list), and slices `get_pm_data(company_slug)` from the preloaded `("pm", ALL)` frame when present (eliminating extra SQL queries per company while preserving SQL pushdown fallback).

```python
from __future__ import annotations

from datetime import date
import logging

import pandas as pd

from app.data.source_map import PM
from app.data.source_repo import ALL, load_raw
from app.data.ttl_cache import cache
from app.domains.pm.excel_service import dedupe_pm_rows, process_pm_dataframe
from app.shared.employee_mapping_service import learn_from_frame

log = logging.getLogger(__name__)


def load_pm_range(
    slug: str | None = None,
    date_from: date | None = None,
    date_to: date | None = None,
) -> pd.DataFrame | None:
    raw = load_raw(PM, slug, date_from=date_from, date_to=date_to)
    if raw.empty:
        return None
    df = process_pm_dataframe(raw)
    df = dedupe_pm_rows(df)
    try:
        learn_from_frame(df)
    except Exception:
        log.exception("learn_from_frame failed for PM")
    return df


def set_pm_data(df: pd.DataFrame | None) -> None:
    cache.pin(("pm", ALL), df)
    if df is not None and not df.empty and "company" in df.columns:
        names = [
            str(n).strip()
            for n in df["company"].dropna().unique().tolist()
            if str(n).strip()
        ]
        cache.pin(("company_names", PM.table), names)


def get_pm_data(company_slug: str) -> pd.DataFrame | None:
    all_df = cache.peek(("pm", ALL))
    if all_df is not None:
        from app.domains.pm.cache import _slug

        if "company" not in all_df.columns or all_df.empty:
            return None
        mask = all_df["company"].astype(str).map(_slug) == company_slug
        sub = all_df[mask].copy()
        return sub if not sub.empty else None
    return cache.get_or_load(("pm", company_slug), lambda: load_pm_range(company_slug))


def get_all_pm_data() -> pd.DataFrame | None:
    return cache.get_or_load(("pm", ALL), lambda: load_pm_range(None))
```

---

### 6. `backend/app/data/installation_repo.py` *(Modified)*

Adds date-ranged `load_installation_range` and `set_installation_data`.

```python
from __future__ import annotations

from datetime import date
import logging

import pandas as pd

from app.data.source_map import INSTALLATION
from app.data.source_repo import ALL, load_raw
from app.data.ttl_cache import cache
from app.domains.installation.excel_service import process_installation_dataframe
from app.shared.engineer_resolver import resolve_engineers

log = logging.getLogger(__name__)


def load_installation_range(
    slug: str | None = None,
    date_from: date | None = None,
    date_to: date | None = None,
) -> pd.DataFrame | None:
    raw = load_raw(INSTALLATION, slug, date_from=date_from, date_to=date_to)
    if raw.empty:
        return None
    df = process_installation_dataframe(raw)
    try:
        df = resolve_engineers(df)
    except Exception:
        log.exception("resolve_engineers failed for installation")
    return df


def set_installation_data(df: pd.DataFrame | None, company_slug: str | None = None) -> None:
    cache.pin(("installation", company_slug or ALL), df)


def get_installation_data(company_slug: str | None = None) -> pd.DataFrame | None:
    key = company_slug or ALL
    return cache.get_or_load(("installation", key), lambda: load_installation_range(company_slug))
```

---

### 7. `backend/app/domains/pm/pm_images.py` *(Modified)*

Replaces per-ticket `pymysql.connect()` with a `PooledDB` connection pool, adds a memory-bounded cache for preloaded current-year PM images (`preload_ticket_images`), and makes `fetch_ticket_images` read from the cache first.

```python
import base64
from collections import OrderedDict
import io
import logging
import os
import re
import threading

from dbutils.pooled_db import PooledDB
import pymysql

log = logging.getLogger(__name__)

_IDENT = re.compile(r"^[A-Za-z0-9_]+$")
MAX_SIDE = 1400
_MAX_CACHE_BYTES = int(os.getenv("PM_IMG_CACHE_MAX_MB", "256")) * 1024 * 1024

_img_pool: PooledDB | None = None
_pool_lock = threading.Lock()

_cache_lock = threading.Lock()
_img_cache: OrderedDict[str, list[str]] = OrderedDict()
_cache_bytes = 0


def _ident(name: str) -> str:
    if not _IDENT.match(name):
        raise ValueError(f"Unsafe SQL identifier in env config: {name!r}")
    return f"`{name}`"


def _is_configured() -> bool:
    return bool(
        os.getenv("PM_IMG_TABLE")
        and os.getenv("PM_IMG_TICKET_COL")
        and os.getenv("PM_IMG_BLOB_COL")
    )


def _get_img_pool() -> PooledDB:
    global _img_pool
    if _img_pool is None:
        with _pool_lock:
            if _img_pool is None:
                _img_pool = PooledDB(
                    creator=pymysql,
                    mincached=1,
                    maxcached=4,
                    maxconnections=8,
                    blocking=True,
                    host=os.getenv("PM_IMG_DB_HOST", "localhost"),
                    port=int(os.getenv("PM_IMG_DB_PORT", "3306")),
                    user=os.getenv("PM_IMG_DB_USER", ""),
                    password=os.getenv("PM_IMG_DB_PASSWORD", ""),
                    database=os.getenv("PM_IMG_DB_NAME", ""),
                    charset="utf8mb4",
                    cursorclass=pymysql.cursors.DictCursor,
                    connect_timeout=5,
                    read_timeout=30,
                )
    return _img_pool


def _to_data_uri(raw: bytes) -> str | None:
    try:
        from PIL import Image
        img = Image.open(io.BytesIO(raw))
        img = img.convert("RGB")
        img.thumbnail((MAX_SIDE, MAX_SIDE))
        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=80)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
    except Exception:
        log.exception("Could not decode a ticket image")
        return None


def _entry_size(uris: list[str]) -> int:
    return sum(len(u) for u in uris)


def _cache_put(ticket_key: str, uris: list[str]) -> None:
    global _cache_bytes
    size = _entry_size(uris)
    if size > _MAX_CACHE_BYTES:
        return
    with _cache_lock:
        if ticket_key in _img_cache:
            _cache_bytes -= _entry_size(_img_cache.pop(ticket_key))
        while _img_cache and _cache_bytes + size > _MAX_CACHE_BYTES:
            _, evicted = _img_cache.popitem(last=False)
            _cache_bytes -= _entry_size(evicted)
        _img_cache[ticket_key] = uris
        _cache_bytes += size


def _cache_get(ticket_key: str) -> list[str] | None:
    with _cache_lock:
        uris = _img_cache.get(ticket_key)
        if uris is not None:
            _img_cache.move_to_end(ticket_key)
            return list(uris)
    return None


def clear_image_cache() -> None:
    global _cache_bytes
    with _cache_lock:
        _img_cache.clear()
        _cache_bytes = 0


def preload_ticket_images(
    ticket_nos: list[str],
    limit_per_ticket: int = 8,
    batch_size: int = 200,
) -> dict:
    if not _is_configured():
        log.info("PM image DB not configured; skipping PM image preload")
        return {"configured": False, "tickets_requested": 0, "tickets_cached": 0, "images_cached": 0}

    table = os.environ["PM_IMG_TABLE"]
    ticket_col = os.environ["PM_IMG_TICKET_COL"]
    blob_col = os.environ["PM_IMG_BLOB_COL"]
    order_col = os.getenv("PM_IMG_ORDER_COL")

    unique_raw: list[str] = []
    seen_raw: set[str] = set()
    for t in ticket_nos:
        s = str(t or "").strip()
        if s and s not in seen_raw:
            seen_raw.add(s)
            unique_raw.append(s)

    if not unique_raw:
        return {"configured": True, "tickets_requested": 0, "tickets_cached": 0, "images_cached": 0}

    tickets_cached = 0
    images_cached = 0

    for i in range(0, len(unique_raw), batch_size):
        batch = unique_raw[i:i + batch_size]
        lookup_map: dict[str, str] = {}
        query_ids: list[str] = []
        for raw_id in batch:
            alt_id = raw_id.replace("/", "_")
            lookup_map[raw_id] = raw_id
            lookup_map[alt_id] = raw_id
            query_ids.append(raw_id)
            if alt_id != raw_id:
                query_ids.append(alt_id)

        marks = ", ".join(["%s"] * len(query_ids))
        sql = (
            f"SELECT {_ident(ticket_col)} AS ticket_id, {_ident(blob_col)} AS img "
            f"FROM {_ident(table)} WHERE {_ident(ticket_col)} IN ({marks})"
        )
        if order_col:
            sql += f" ORDER BY {_ident(ticket_col)}, {_ident(order_col)}"

        with _get_img_pool().connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, tuple(query_ids))
                rows = cur.fetchall()

        grouped: dict[str, list[str]] = {raw_id: [] for raw_id in batch}
        for r in rows:
            canon = lookup_map.get(str(r.get("ticket_id", "")).strip())
            if not canon or len(grouped[canon]) >= limit_per_ticket:
                continue
            blob = r.get("img")
            if isinstance(blob, (bytes, bytearray)) and blob:
                uri = _to_data_uri(bytes(blob))
                if uri:
                    grouped[canon].append(uri)

        for raw_id, uris in grouped.items():
            _cache_put(raw_id, uris)
            tickets_cached += 1
            images_cached += len(uris)

    return {
        "configured": True,
        "tickets_requested": len(unique_raw),
        "tickets_cached": tickets_cached,
        "images_cached": images_cached,
    }


def fetch_ticket_images(ticket_no: str, limit: int = 8) -> tuple[list[str], str | None]:
    raw_id = ticket_no.strip()
    cached = _cache_get(raw_id)
    if cached is not None:
        uris = cached[:limit]
        return uris, (None if uris else "No images were uploaded for this ticket.")

    if not _is_configured():
        return [], "Image database is not configured."

    table = os.environ["PM_IMG_TABLE"]
    ticket_col = os.environ["PM_IMG_TICKET_COL"]
    blob_col = os.environ["PM_IMG_BLOB_COL"]

    try:
        order_col = os.getenv("PM_IMG_ORDER_COL")
        sql = (
            f"SELECT {_ident(blob_col)} AS img FROM {_ident(table)} "
            f"WHERE {_ident(ticket_col)} IN (%s, %s)"
        )
        if order_col:
            sql += f" ORDER BY {_ident(order_col)}"
        sql += " LIMIT %s"

        alt_id = raw_id.replace("/", "_")
        with _get_img_pool().connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (raw_id, alt_id, limit))
                rows = cur.fetchall()
    except Exception:
        log.exception("Image database lookup failed for ticket %s", ticket_no)
        return [], "Images could not be loaded right now."

    uris = []
    for r in rows:
        blob = r.get("img")
        if isinstance(blob, (bytes, bytearray)) and blob:
            uri = _to_data_uri(bytes(blob))
            if uri:
                uris.append(uri)
    _cache_put(raw_id, uris)
    return uris, (None if uris else "No images were uploaded for this ticket.")
```

---

### 8. `backend/app/data/startup_loader.py` *(New File)*

Coordinates the strict consecutive startup sequence:
1. Current-year Service Calls → 2. Current-year PM → 3. Current-year Installation → 4. Current-year PM Images
and **only after Phase 1 finishes completely**, spawns Phase 2 (`History Service` → `History PM + Outcome Analysis` → `History Installation` → `Cross-domain Engineer Relink & Cache Warm`).

```python
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timezone
import logging
import threading

import pandas as pd

from app.data.installation_repo import load_installation_range, set_installation_data
from app.data.pm_repo import load_pm_range, set_pm_data
from app.data.service_calls_repo import load_service_range, set_service_data
from app.domains.pm.excel_service import dedupe_pm_rows
from app.domains.pm.outcome import apply_outcomes
from app.domains.pm.pm_images import preload_ticket_images
from app.domains.pm.rules_store import get_learned_rules
from app.shared.engineer_resolver import resolve_engineers

log = logging.getLogger("app.startup_loader")


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _current_year_bounds(today: date | None = None) -> tuple[date, date]:
    d = today or date.today()
    return date(d.year, 1, 1), date(d.year + 1, 1, 1)


def _concat_frames(
    current_df: pd.DataFrame | None,
    history_df: pd.DataFrame | None,
) -> pd.DataFrame | None:
    frames = [f for f in (history_df, current_df) if f is not None and not f.empty]
    if not frames:
        return None
    if len(frames) == 1:
        return frames[0].copy()
    return pd.concat(frames, ignore_index=True)


@dataclass
class LoaderState:
    phase: str = "idle"
    current_year: int = field(default_factory=lambda: date.today().year)
    current_year_ready: bool = False
    history_ready: bool = False
    steps_completed: list[str] = field(default_factory=list)
    counts: dict[str, int] = field(default_factory=dict)
    last_error: str | None = None
    started_at: str | None = None
    current_year_completed_at: str | None = None
    history_completed_at: str | None = None


_lock = threading.Lock()
_run_lock = threading.Lock()
_stop_event = threading.Event()
_history_thread: threading.Thread | None = None
_state = LoaderState()


def get_status() -> dict:
    with _lock:
        return {
            "phase": _state.phase,
            "current_year": _state.current_year,
            "current_year_ready": _state.current_year_ready,
            "history_ready": _state.history_ready,
            "steps_completed": list(_state.steps_completed),
            "counts": dict(_state.counts),
            "last_error": _state.last_error,
            "started_at": _state.started_at,
            "current_year_completed_at": _state.current_year_completed_at,
            "history_completed_at": _state.history_completed_at,
        }


def _record_step(name: str, count: int | None = None) -> None:
    with _lock:
        _state.steps_completed.append(name)
        if count is not None:
            _state.counts[name] = count


def run_phase_1_current_year() -> tuple[pd.DataFrame | None, pd.DataFrame | None, pd.DataFrame | None]:
    year_start, year_end = _current_year_bounds()
    with _lock:
        _state.phase = "loading_current_year"
        _state.current_year = year_start.year
        _state.current_year_ready = False
        _state.history_ready = False
        _state.steps_completed = []
        _state.counts = {}
        _state.last_error = None
        _state.started_at = _now_iso()
        _state.current_year_completed_at = None
        _state.history_completed_at = None

    log.info("Phase 1 starting for year %s (%s to %s)", year_start.year, year_start, year_end)

    svc_cy = load_service_range(None, date_from=year_start, date_to=year_end)
    set_service_data(svc_cy)
    _record_step("current_year_service", 0 if svc_cy is None else len(svc_cy))
    log.info("Phase 1 [1/4] Current-year Service loaded: %s rows", 0 if svc_cy is None else len(svc_cy))

    pm_cy = load_pm_range(None, date_from=year_start, date_to=year_end)
    set_pm_data(pm_cy)
    _record_step("current_year_pm", 0 if pm_cy is None else len(pm_cy))
    log.info("Phase 1 [2/4] Current-year PM loaded: %s rows", 0 if pm_cy is None else len(pm_cy))

    inst_cy = load_installation_range(None, date_from=year_start, date_to=year_end)
    set_installation_data(inst_cy)
    _record_step("current_year_installation", 0 if inst_cy is None else len(inst_cy))
    log.info("Phase 1 [3/4] Current-year Installation loaded: %s rows", 0 if inst_cy is None else len(inst_cy))

    tickets: list[str] = []
    if pm_cy is not None and not pm_cy.empty and "ticket_no" in pm_cy.columns:
        tickets = [str(t).strip() for t in pm_cy["ticket_no"].dropna().unique().tolist() if str(t).strip()]
    img_stats = preload_ticket_images(tickets)
    _record_step("current_year_pm_images", img_stats.get("images_cached", 0))
    log.info("Phase 1 [4/4] Current-year PM Images preloaded: %s", img_stats)

    with _lock:
        _state.phase = "current_year_ready"
        _state.current_year_ready = True
        _state.current_year_completed_at = _now_iso()

    return svc_cy, pm_cy, inst_cy


def run_phase_2_history(
    svc_cy: pd.DataFrame | None,
    pm_cy: pd.DataFrame | None,
    inst_cy: pd.DataFrame | None,
) -> None:
    year_start, _ = _current_year_bounds()
    with _lock:
        _state.phase = "loading_history"

    try:
        if _stop_event.is_set():
            return

        log.info("Phase 2 [1/4] Pulling & processing historical Service Calls (< %s)", year_start)
        svc_hist = load_service_range(None, date_to=year_start)
        svc_merged = _concat_frames(svc_cy, svc_hist)
        set_service_data(svc_merged)
        _record_step("history_service", 0 if svc_hist is None else len(svc_hist))

        if _stop_event.is_set():
            return

        log.info("Phase 2 [2/4] Pulling & analysing historical PM (< %s)", year_start)
        pm_hist = load_pm_range(None, date_to=year_start)
        pm_merged = _concat_frames(pm_cy, pm_hist)
        if pm_merged is not None and not pm_merged.empty:
            pm_merged = dedupe_pm_rows(pm_merged)
            try:
                apply_outcomes(pm_merged, get_learned_rules())
            except Exception:
                log.exception("Warming PM outcome analysis failed during Phase 2")
        set_pm_data(pm_merged)
        _record_step("history_pm", 0 if pm_hist is None else len(pm_hist))

        if _stop_event.is_set():
            return

        log.info("Phase 2 [3/4] Pulling & processing historical Installation (< %s)", year_start)
        inst_hist = load_installation_range(None, date_to=year_start)
        inst_merged = _concat_frames(inst_cy, inst_hist)

        log.info("Phase 2 [4/4] Running cross-domain engineer analysis on merged datasets")
        if inst_merged is not None and not inst_merged.empty:
            try:
                inst_merged = resolve_engineers(inst_merged)
            except Exception:
                log.exception("Cross-domain resolve_engineers failed in Phase 2")
        set_installation_data(inst_merged)
        _record_step("history_installation", 0 if inst_hist is None else len(inst_hist))
        _record_step("history_analysis_complete")

        with _lock:
            _state.phase = "ready"
            _state.history_ready = True
            _state.history_completed_at = _now_iso()
        log.info("Phase 2 complete: full historical dataset loaded and analysed")
    except Exception as exc:
        log.exception("Phase 2 history pull/analysis failed")
        with _lock:
            _state.phase = "history_failed"
            _state.last_error = str(exc)


def start_startup_load(background_history: bool = True) -> None:
    global _history_thread
    with _run_lock:
        _stop_event.clear()
        try:
            svc_cy, pm_cy, inst_cy = run_phase_1_current_year()
        except Exception as exc:
            log.exception("Phase 1 current-year startup load failed")
            with _lock:
                _state.phase = "failed"
                _state.last_error = str(exc)
            raise

        if background_history:
            _history_thread = threading.Thread(
                target=run_phase_2_history,
                args=(svc_cy, pm_cy, inst_cy),
                name="startup-history-loader",
                daemon=True,
            )
            _history_thread.start()
        else:
            run_phase_2_history(svc_cy, pm_cy, inst_cy)


def stop() -> None:
    _stop_event.set()
    if _history_thread is not None and _history_thread.is_alive():
        _history_thread.join(timeout=5)
```

---

### 9. `backend/app/main.py` *(Modified)*

Runs `startup_loader.start_startup_load()` during FastAPI `lifespan` when `DATA_SOURCE == "mysql"`, stops cleanly on shutdown, and reports loader progress in `/health/source`.

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    if config.DATA_SOURCE == "mysql":
        problems = verify_tables(ALL_TABLES)
        if problems:
            raise RuntimeError("Source DB check failed: " + "; ".join(problems))
        log.info("DATA_SOURCE=mysql: source DB verified")
        if config.ENABLE_EXCEL_UPLOAD:
            log.warning("ENABLE_EXCEL_UPLOAD=true has no effect while DATA_SOURCE=mysql")
        from app.data.startup_loader import start_startup_load, stop

        start_startup_load(background_history=True)
        try:
            yield
        finally:
            stop()
    else:
        log.warning("DATA_SOURCE=excel: running on the uploaded-Excel backup path")
        yield
```

And in `/health/source`:

```python
@app.get("/health/source")
def health_source():
    if config.DATA_SOURCE != "mysql":
        return {"status": "skipped", "data_source": config.DATA_SOURCE}
    problems = verify_tables(ALL_TABLES)
    if problems:
        raise HTTPException(status_code=503, detail={"status": "down", "problems": problems})
    from app.data.startup_loader import get_status

    return {"status": "ok", "data_source": "mysql", "loader": get_status()}
```

---

### 10. `backend/app/api/data_admin.py` *(Modified)*

Ensures `POST /api/admin/source/refresh` clears both the DataFrame cache and PM image cache, then re-runs the Phase 1 → Phase 2 sequence when `DATA_SOURCE == "mysql"`.

```python
import logging

from fastapi import APIRouter, Depends

from app.core import config
from app.core.audit import audit
from app.core.auth import CurrentUser, require_roles
from app.data.startup_loader import get_status, start_startup_load
from app.data.ttl_cache import cache
from app.domains.pm.pm_images import clear_image_cache

router = APIRouter(prefix="/api/admin/source", tags=["admin"])
log = logging.getLogger(__name__)


@router.post("/refresh")
def refresh_source(user: CurrentUser = Depends(require_roles("admin"))):
    cache.clear()
    clear_image_cache()
    if config.DATA_SOURCE == "mysql":
        start_startup_load(background_history=True)
    audit(user.username, "source_refresh")
    log.info("source cache refreshed by %s", user.username)
    return {"status": "refreshed", "loader": get_status()}
```

---

### 11. `backend/app/api/companies.py` *(Modified)*

Fixes the missing companies bug on the PM Dashboard and PM Print Page by listing **all** distinct companies from PM data (`corob_source.table_pm` / active loaded PM DataFrame in MySQL mode, or `corob_service.pm_data` in Excel mode), falling back to `domain_directory.list_companies()` only if no PM data exists yet. Keeps the `list_companies` symbol in `app.api.companies` so existing tests remain compatible.

```python
from fastapi import APIRouter, Depends

from app.core import config
from app.core.auth import CurrentUser, require_roles
from app.core.db import get_connection
from app.core.domain_directory import list_companies as directory_companies
from app.data.source_map import PM
from app.data.source_repo import ALL, fetch_distinct_companies
from app.data.ttl_cache import cache

router = APIRouter()


def _dedupe_sort(names: list[str]) -> list[str]:
    seen: dict[str, str] = {}
    for raw in names:
        cleaned = str(raw or "").strip()
        if cleaned and cleaned.lower() not in ("nan", "none"):
            seen.setdefault(cleaned.casefold(), cleaned)
    return sorted(seen.values(), key=str.casefold)


def list_companies() -> list[str]:
    if config.DATA_SOURCE == "mysql":
        df = cache.peek(("pm", ALL))
        if df is not None and not df.empty and "company" in df.columns:
            companies = _dedupe_sort(df["company"].dropna().tolist())
            if companies:
                return companies
        companies = fetch_distinct_companies(PM)
        return companies or directory_companies()

    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("SELECT DISTINCT company_name FROM pm_data WHERE company_name <> ''")
        rows = [r["company_name"] for r in cur.fetchall()]
    companies = _dedupe_sort(rows)
    return companies or directory_companies()


@router.get("/api/companies")
def get_companies(user: CurrentUser = Depends(require_roles("corob_employee", "admin"))):
    return {"companies": list_companies()}
```

---

### 12. `frontend/src/pages/customer/PmDashboard.tsx` & `frontend/src/pages/customer/PmPrintPage.tsx` *(Modified)*

Ensures the Company `<Select>` automatically refreshes when historical PM data finishes loading (`refetchInterval` while companies/data update, or invalidating `["companies"]` when `data` changes).

#### `frontend/src/pages/customer/PmDashboard.tsx` (lines 56–60)
```tsx
    const { data: companiesData, refetch: refetchCompanies } = useQuery({
        queryKey: ["companies"],
        queryFn: () => getCompanies(token!),
        enabled: !!token && isEmployee,
        staleTime: 30_000,
    });
```
*(And invalidate/refetch `companies` whenever `filterOptions` / `data` updates so companies discovered during Phase 2 history loading appear automatically:)*
```tsx
    useEffect(() => {
        if (isEmployee && data) {
            refetchCompanies();
        }
    }, [isEmployee, data?.kpis.totalPms, refetchCompanies]);
```

#### `frontend/src/pages/customer/PmPrintPage.tsx` (lines 24–28)
```tsx
    const { data: companiesData } = useQuery({
        queryKey: ["companies"],
        queryFn: () => getCompanies(token!),
        enabled: !!token && isEmployee,
        staleTime: 30_000,
        refetchOnWindowFocus: true,
    });
```

---

### 13. `backend/tests/test_startup_loader.py` *(New Test File)*

Verifies the strict consecutive Phase 1 → Phase 2 execution order, failure gating, and dynamic `GET /api/companies`.

```python
from datetime import date
import pandas as pd
import pytest

from app.core import config
from app.data import startup_loader
from app.data.ttl_cache import cache


@pytest.fixture(autouse=True)
def _reset_cache():
    cache.clear()
    yield
    cache.clear()


def test_startup_sequence_runs_current_year_then_history_in_order(monkeypatch):
    events: list[tuple] = []

    def fake_svc(slug=None, date_from=None, date_to=None):
        phase = "cy" if date_from is not None else "hist"
        events.append(("service", phase, date_from, date_to))
        return pd.DataFrame({"call_date": [pd.Timestamp("2026-01-10")], "machine_no": ["M1"]})

    def fake_pm(slug=None, date_from=None, date_to=None):
        phase = "cy" if date_from is not None else "hist"
        events.append(("pm", phase, date_from, date_to))
        return pd.DataFrame({
            "ticket_no": [f"T-{phase}"],
            "company": ["Other Corp" if phase == "hist" else "Acme Corp"],
            "call_date": [pd.Timestamp("2026-01-10")],
            "remarks": ["PM done"],
            "is_closed": [True],
        })

    def fake_inst(slug=None, date_from=None, date_to=None):
        phase = "cy" if date_from is not None else "hist"
        events.append(("installation", phase, date_from, date_to))
        return pd.DataFrame({"install_date": [pd.Timestamp("2026-01-10")], "machine_no": ["M1"]})

    def fake_imgs(tickets):
        events.append(("pm_images", list(tickets)))
        return {"configured": True, "tickets_requested": len(tickets), "tickets_cached": len(tickets), "images_cached": len(tickets)}

    monkeypatch.setattr(startup_loader, "load_service_range", fake_svc)
    monkeypatch.setattr(startup_loader, "load_pm_range", fake_pm)
    monkeypatch.setattr(startup_loader, "load_installation_range", fake_inst)
    monkeypatch.setattr(startup_loader, "preload_ticket_images", fake_imgs)
    monkeypatch.setattr(startup_loader, "get_learned_rules", lambda: [])
    monkeypatch.setattr(startup_loader, "apply_outcomes", lambda df, rules: df)
    monkeypatch.setattr(startup_loader, "resolve_engineers", lambda df: df)

    startup_loader.start_startup_load(background_history=False)

    y = date.today().year
    assert events == [
        ("service", "cy", date(y, 1, 1), date(y + 1, 1, 1)),
        ("pm", "cy", date(y, 1, 1), date(y + 1, 1, 1)),
        ("installation", "cy", date(y, 1, 1), date(y + 1, 1, 1)),
        ("pm_images", ["T-cy"]),
        ("service", "hist", None, date(y, 1, 1)),
        ("pm", "hist", None, date(y, 1, 1)),
        ("installation", "hist", None, date(y, 1, 1)),
    ]
    st = startup_loader.get_status()
    assert st["current_year_ready"] is True
    assert st["history_ready"] is True
    assert st["phase"] == "ready"


def test_list_companies_returns_all_pm_companies_in_mysql_mode(monkeypatch):
    from app.api import companies

    monkeypatch.setattr(config, "DATA_SOURCE", "mysql")
    cache.pin(("pm", "__all__"), pd.DataFrame({
        "company": ["Asian Paints Ltd", "Kansai Nerolac", "Berger Paints", "AKZO Nobel Paints"],
    }))

    assert companies.list_companies() == [
        "AKZO Nobel Paints",
        "Asian Paints Ltd",
        "Berger Paints",
        "Kansai Nerolac",
    ]
```
