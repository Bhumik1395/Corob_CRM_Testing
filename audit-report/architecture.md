# Architecture & Security Review Baseline

## 1. Product, Principals, and Authority
- **Product**: Corob CRM & Service Analytics Portal (FastAPI backend + React Vite frontend + MySQL databases).
- **Principals**:
  - `admin`: Full system control, upload access (when Excel mode enabled), source cache refresh, employee mappings, reviews, and cross-customer visibility.
  - `corob_employee`: Field engineers and service staff. Broad operational visibility across all customer machine metrics, engineer utilization, PM dashboards, and service call reports. No direct Excel upload or admin settings.
  - `customer`: External customer accounts bound strictly to their assigned company (`user.company`). Read-only access to their specific company's PM data, ticket status, and reports.
  - Unauthenticated / Anonymous: Limited strictly to `/api/auth/login`, health checks, and static assets.

## 2. Tech Stack & Boundaries
- **Backend**: Python 3.14 / FastAPI / PyMySQL / DBUtils Connection Pools / PyJWT / bcrypt / WeasyPrint / Pandas.
- **Frontend**: React 19 / TypeScript / Vite / TailwindCSS / TanStack Query & Table / Lucide React.
- **Databases**:
  1. Main App Database (`corob_service`): Users, authentication records, review rules, overrides, employee mappings, audit logs, and rate limit tracking.
  2. Source Analytics Database (`corob_source`): Read-only mirror containing dumped raw tables (`table_pm`, `table_installation`, `table_service_calls`). Bound to read-only transaction state.

## 3. Strongest Source-Visible Controls
1. **CSRF & Origin Enforcement**: `CsrfOriginCheckMiddleware` ensures state-changing requests originate strictly from the configured `ALLOWED_ORIGIN`.
2. **Strict Security Headers**: HSTS, nosniff, DENY frame options, and `no-store` caching on all `/api/` endpoints.
3. **Multi-tiered Login Throttling**: Double-barrier brute force defence tracking per-device/IP and per-account lockout state in MySQL.
4. **Data Isolation & Tenant Filtering**: Customer users are bounded to `user.company` via `resolve_company()` which rejects attempts to query other companies or specify `__all__`.
5. **SSRF Defence in PDF Generator**: `weasyprint.urls.URLFetcher` restricted exclusively to `data:` protocol URIs, blocking local file read and intranet scanning.
6. **Upload Bomb & DoS Hardening**: `read_capped` strictly enforces 100MB stream caps and 800MB unzipped decompression bounds.

