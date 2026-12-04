# remember.md — Corob CRM (updated 2026-12-04)

## Stack
FastAPI backend (app/core, app/data, app/domains, app/api), React/TS frontend, MySQL source DB (corob_source) + Excel upload as admin-only backup.

## Decisions
- Backend moving from Excel-upload data to MySQL-only (DATA_SOURCE=mysql); Excel kept as backup, admin dashboard only.
- GET ban on API calls: deferred.
- Point Table: Excel rules as-is, PM target 20/engineer/month, live compute; extra nav page "Machine Ownership" planned.

## This session: sequenced startup loader + all PM companies
- Phase 1 (current year, strict order): Service Calls -> PM -> Installation -> PM Images.
- Phase 2 (background, only after Phase 1): history (< current year) Service -> PM (+apply_outcomes warm) -> Installation -> resolve_engineers; then history_ready=True.
- New: cache.pin/peek, SourceTable.date_col, *_range loaders, startup_loader.py, pooled PM image preload + bounded cache.
- /api/companies now returns all distinct PM companies (loaded frame, else SQL DISTINCT, else domain_directory fallback).
- Delivered as a patch bundle (not applied to repo): needs merge by user.

## Bug (2026-12-04)
- Machine Ownership and Point Table pages return 500. ROOT CAUSE FOUND: backend/app/domains/_adapters.py line 9, get_db() is a stub that raises NotImplementedError("Wire get_db in app/domains/_adapters.py"); POST /api/point-table (and ownership routes) depend on it.
- _adapters.py has TWO stubs: get_db() and require_employee() (write_audit is log-only, fine). Draft fix delivered in fix/_adapters.py: get_db yields get_connection() conn + commit; require_employee = require_roles("corob_employee","admin"). Unverified: whether routers expect pymysql conn vs SQLAlchemy session.
- Fix pending (confirm after restart): wire get_db to the app's DB connection (app.core.db.get_connection, pymysql DictCursor context manager). Need to see _adapters.py and how the point-table/ownership routers use `db` (cursor vs SQLAlchemy session) to confirm return type.
- Debug tip: journalctl -u corob-backend --no-pager -n 400 -o cat | grep -E "Error|Exception|File \"/var/www" | tail -30

## After wiring _adapters.py (2026-12-04)
- Point Table and Machine Ownership now show {"error":"missing_token"} (auth now runs, so the 500 is past). Request reaches require_roles without a token: suspect the frontend API functions for point-table/ownership don't send the Authorization header (other pages use getX(token!)). On the server /var/www/corob-analytics/frontend has NO src/ folder (likely only built output); frontend source is on the user's Windows dev machine: C:\Users\Bhumik\OneDrive\Desktop\Corob-crm_PersonalServer\Dad-main\Dad-main\Corob_CRM\frontend (PowerShell; no grep, use Select-String). Frontend files involved: src/api/pointTable.ts, src/api/machineOwnership.ts, src/pages/PointTable.tsx, src/pages/MachineOwnership.tsx, DashboardShell.tsx, App.tsx. Read both: they call api()/upload() from src/api/http.ts and pass NO token explicitly (getCompanies is in src/api/pm.ts and takes token). http.ts authHeaders() reads localStorage key "token" ONLY; pm.ts functions take token param from auth context. CONFIRMED: login stores the token in localStorage key "corob_token" (seen in DevTools), http.ts reads "token" -> missing_token. Fix: change authHeaders() in src/api/http.ts to read "corob_token", then npm run build and redeploy dist to the server. Token fix worked: POST /api/point-table/filters now reaches backend but returns 500 (2026-12-04). Traceback: point_table/storage.py line 59 get_filters -> db.execute(...) and line 38 get_service_frame -> db.connection(): 'SteadyDBConnection' has no attribute execute/connection. So point_table (and likely machine ownership) expect a SQLAlchemy Session, but get_db yields a pymysql/DBUtils pooled connection. Fix: make get_db yield a SQLAlchemy Session (engine built from same DB config). DONE: SQLAlchemy 2.0.57 installed; core/db.py already lazily imports `engine` and `SessionLocal` from app.domains._adapters, so _adapters.py must define them. New fix/_adapters.py builds engine from MYSQL_* env vars (plain pymysql, not DictCursor), SessionLocal, get_db yields session with commit/rollback, require_employee=require_roles(corob_employee, admin). User tested: Machine Ownership WORKS now; Point Table still 500 (2026-12-04), ROOT CAUSE: point_table/storage.py (get_filters line 59, get_service_frame line 38) queries table corob_service.service_calls which does not exist. Service data actually lives in source DB (corob_source.table_service_calls) in MySQL mode, or Excel-upload tables in excel mode. Fix: rewrite storage.py to read via service_calls_repo.get_service_data() (respects DATA_SOURCE) or point at the real table. corob_service tables: audit_log, companies, engineer_directory, installation_data, login_attempts, machine_owner, machine_owner_conflict, machine_owner_history, open_installation, pm_data, pm_phrase_rule_log, pm_phrase_rules, point_manual, service_call_sessions, users (NO service_calls). Still need storage.py contents; also DESCRIBE service_call_sessions. Need frontend api file for these two pages + Network-tab request headers.

## Data location clarified (2026-12-04)
- [stated] service, PM and installation data come from ANOTHER database on the same server (corob_source), not corob_service. corob_service holds app tables only (users, machine_owner*, point_manual, pm_phrase_rules, etc.).
- Point Table storage.py must read via repos (service_calls_repo / pm_repo / installation_repo -> source DB) instead of corob_service.service_calls. Needs: storage.py, DESCRIBE of table_service_calls/table_pm/table_installation, and schema_contract.py headers to finish source_map.py column mappings.

## Point Table storage.py rewrite (2026-12-04)
- Original storage.py read SERVICE_TABLE="service_calls" and PM_TABLE="pm_calls" via the app-DB SQLAlchemy session (tables don't exist there). Draft fix/storage.py reads them from the SOURCE DB (get_source_connection, read-only) using table_service_calls / table_pm and %(s)s params. SERVICE_MAP / PM_MAP right-hand column names are still the OLD guesses and must be replaced from DESCRIBE table_service_calls / table_pm. Owner/open-installation/manual functions unchanged (app DB). Pasted file ended mid get_manual without `return out` (likely truncated); draft adds it.
- DESCRIBE service_call_sessions = upload-session store (session_id, payload longblob, expires_at, created_at, owner_sub) -> NOT call data, irrelevant to Point Table.
- DESCRIBE pm_data (company_slug, company_name, payload longblob, expires_at, updated_at) and installation_data (id, payload longblob, expires_at, updated_at) = Excel-path blob caches in corob_service, NOT queryable call data. Source tables (table_service_calls/table_pm/table_installation in corob_source) still not seen; open question whether IT has created/dumped the source DB yet. Next: SHOW DATABASES; and DATA_SOURCE / SOURCE_DB_* values (names only).
- Needs from user: DESCRIBE table_service_calls; DESCRIBE table_pm; (also confirm source DB settings SOURCE_DB_* in .env).

## Deployment of DBs (2026-12-04)
- [stated] On the laptop two DBs exist (app DB + source DB). Test server corobcrm only has corob_service (no source DB), which is why Point Table has no data there. App DB (rules, users, ownership) must be sent to the company; company has its own separate source DB.
- Plan given: export_databases.ps1 on laptop -> app_schema.sql, app_data.sql (rules/settings tables only; excluding pm_data, installation_data, service_call_sessions, login_attempts, audit_log, users), source_schema.sql, source_columns.txt (DESCRIBE of source tables) -> use source_columns.txt to finish SERVICE_MAP/PM_MAP in point_table/storage.py and source_map.py. Users table (password hashes) to be handled separately; company creates own admin.

## Status (2026-12-04)
- FIXED: login token (http.ts corob_token), get_db/require_employee/SQLAlchemy session in _adapters.py -> Machine Ownership works.
- NOT FIXED: Point Table (needs source DB tables + real column maps in storage.py; test server has no source DB). Needs source_columns.txt from laptop.
- [stated] user is OK with Point Table not working for now; paused.
- Startup-loader patch bundle: not confirmed applied.

## Feature: expand-grid button (2026-12-04)
- [stated] wants a button on every grid that expands the grid as a big pop-up.
- Delivered grid/ExpandableGrid.tsx + .css (wrapper, same React instance, Esc/backdrop/X to close) -> copy to frontend/src/components/. Must wrap each table: <ExpandableGrid title="..">..table..</ExpandableGrid>. Next: find all grids (Select-String "<table" in src) and wrap them; check for a shared table component first.

## Question: passwordless DB auth (2026-12-04)
- User wants OS/integrated auth instead of username+password for DB. Answer given: Windows-style integrated auth is SQL Server; MySQL equivalent is auth_socket (unix socket, same machine only). Source DB (corob_source) is on IT's separate server so socket auth won't work there; use read-only least-privilege user + .env chmod 600 / systemd credentials, or TLS client certs. Not yet decided which DB(s) are local vs remote.

## Open
- Calendar year vs fiscal year (FISCAL_YEAR_START_MONTH=4).
- uvicorn --workers 2 repeats the load per worker.
- source_map.py column mappings incomplete.
- Point Table Q3: Effective PM % calculation unanswered.