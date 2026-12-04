---
name: corob-crm
description: Complete architecture, operational runbook, and development workflow for the Corob CRM & Service Analytics Portal.
---

# Workflow: Corob CRM & Service Analytics Portal

This workflow defines the operational lifecycle, architecture, user journeys, data pipeline, and development procedures for the Corob CRM & Service Analytics Portal.

---

## 1. System Architecture & Components

```mermaid
flowchart TD
    Client["Browser (React 19 + Vite)"] -->|"HTTPS / REST"| ReverseProxy["Apache / Nginx Reverse Proxy"]
    ReverseProxy -->|"Proxy :8000"| FastAPI["FastAPI Application Server"]
    
    subgraph Backend ["FastAPI Backend (backend/app)"]
        AuthMiddleware["Security & Auth Middleware (JWT + CSRF + Rate Limiter)"]
        Routers["Domain Routers (PM, Installation, Service Calls, Admin)"]
        Analytics["Pandas Analytics Core"]
        DataLayer["app/data/ Repository Layer"]
        TTLCache["TTL In-Memory Cache (300s)"]
    end
    
    FastAPI --> AuthMiddleware
    AuthMiddleware --> Routers
    Routers --> Analytics
    Analytics --> DataLayer
    DataLayer <--> TTLCache
    
    subgraph Databases ["Database Tier"]
        AppDB[("App DB: corob_service\n(Users, Auth, Overrides, Mappings, Audit)")]
        SourceDB[("Source DB: corob_source\n(Read-Only Raw Dump: PM, Installation, Service Calls)")]
    end
    
    DataLayer -->|"SELECT Only (TLS)"| SourceDB
    FastAPI -->|"Read/Write Pool"| AppDB
```

- **Frontend**: Single Page Application built on React 19, TypeScript, Vite, Tailwind CSS, TanStack Query, and ECharts/Lucide.
- **Backend**: FastAPI on Python 3.14 with connection pooling (`DBUtils.PooledDB`), Pandas analytical pipelines, and WeasyPrint PDF generation.
- **App Database (`corob_service`)**: Stores operational state: users, password hashes (`bcrypt`), role permissions, audit trails, login throttling counters, review rules, and engineer mapping tables.
- **Source Database (`corob_source`)**: Dedicated read-only source database containing raw dump tables (`table_pm`, `table_installation`, `table_service_calls`).

---

## 2. User Roles & Access Workflows

```mermaid
stateDiagram-v2
    [*] --> Login
    Login --> RoleCheck: Validate JWT & is_active

    state RoleCheck {
        [*] --> Customer: role = 'customer'
        [*] --> CorobEmployee: role = 'corob_employee'
        [*] --> Admin: role = 'admin'
    }

    state Customer {
        [*] --> CustomerPM: View PM Dashboard (Fixed to assigned company)
        CustomerPM --> ExportPDF: Download Ticket / Machine PDF
        CustomerPM --> ReviewRemarks: Submit Remark Feedback
    }

    state CorobEmployee {
        [*] --> StaffPM: PM Dashboard (All Companies / Filter by Company)
        [*] --> ServiceCalls: Service Calls Dashboard & Utilization
        [*] --> Installation: Installation Analytics & Engineer Visits
        [*] --> EngineerMetrics: View Cross-Domain Quotas
    }

    state Admin {
        [*] --> FullAccess: All Employee Capabilities
        FullAccess --> SourceRefresh: Invalidate Cache (POST /api/admin/source/refresh)
        FullAccess --> ExcelUpload: Backup Excel Upload (When ENABLE_EXCEL_UPLOAD=true)
        FullAccess --> UserManagement: User Provisioning & Roles
    }
```

### 2.1 Customer Journey (`customer`)
1. **Authentication**: Signs in via `/login`. Receives 15-minute JWT stored in-memory, refreshed automatically via `/api/auth/refresh`.
2. **Strict Tenant Isolation**: Bound to `user.company`. The API automatically forces `company = user.company` and blocks requests for `__all__` or other tenants.
3. **PM Dashboard**: Views quarterly breakdown, preventive maintenance ticket status, and technician visits.
4. **Reports**: Exports single-ticket reports or customer summaries via `/api/pm/ticket/pdf` and `/api/pm/print/pdf`.

### 2.2 Corob Employee Journey (`corob_employee`)
1. **Multi-Company Operations**: Can toggle between all client companies (`__all__`) or filter down to specific customers.
2. **Service Calls & Utilization**: Analyzes field call resolution, engineer quota compliance, and customer breakdown.
3. **Installation Analytics**: Tracks machine installations, commissioning dates, and engineer travel splits (Local vs Upcountry).
4. **Engineer Scorecards**: Views individual engineer utilization across PM, Installation, and Service Call streams.

### 2.3 Administrator Journey (`admin`)
1. **System Governance**: Full oversight across all customer and internal domains.
2. **Data Source Administration**:
   - Manages live data transitions from MySQL source database.
   - Clears memory cache after IT database refreshes via `POST /api/admin/source/refresh`.
3. **Backup Excel Ingestion**:
   - Upload features are strictly isolated to `admin` accounts.
   - When running in fallback mode (`DATA_SOURCE=excel`), allows combined multipart workbook uploads (`POST /api/upload/combined`).

---

## 3. Data Pipeline & Operating Modes

```mermaid
flowchart LR
    subgraph MySQLMode ["Primary Mode: DATA_SOURCE=mysql"]
        SDB[("Source DB\ncorob_source")] -->|"source_repo.py\n(Aliased SQL)"| Process["process_*_dataframe\n(Shared Pipeline)"]
        Process --> CleanDF["Standardized\nDataFrame"]
        CleanDF --> TTLC["In-Memory\nTTL Cache (300s)"]
        TTLC --> RoutersAPI["FastAPI API Endpoints"]
    end

    subgraph ExcelMode ["Backup Mode: DATA_SOURCE=excel"]
        Upload["Admin Upload\n(/api/upload/combined)"] --> Validate["Schema Contract\nValidation"]
        Validate --> ProcessExcel["process_*_dataframe\n(Shared Pipeline)"]
        ProcessExcel --> MySQLBlob["HMAC Blob Store\n(MySQL pm_data)"]
        MySQLBlob --> RoutersAPI
    end
```

### Mode Comparison
| Feature | `DATA_SOURCE=mysql` (Active / Default) | `DATA_SOURCE=excel` (Rollback / Backup) |
|---|---|---|
| **Data Ingestion** | Automated read from MySQL `corob_source` | Manual admin file upload via `/api/upload/combined` |
| **Caching** | Thread-safe TTL cache (300s default) | HMAC signed binary blobs in app database |
| **Upload Endpoints** | Disabled (returns `409 Conflict`) | Enabled for `admin` role if `ENABLE_EXCEL_UPLOAD=true` |
| **Frontend UI** | Upload tab hidden automatically | Upload tab visible exclusively to admins |

---

## 4. Development & Setup Workflow

### 4.1 Backend Setup
```bash
# 1. Navigate to backend directory
cd backend

# 2. Configure environment
copy .env.example .env
# Fill in App DB credentials, Source DB credentials, and JWT_SECRET

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run database migrations
mysql -u corob -p corob_service < sql/schema.sql
mysql -u corob -p corob_service < sql/005_audit_log.sql
mysql -u corob -p corob_service < sql/006_add_admin_role.sql

# 5. Start development server
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 4.2 Frontend Setup
```bash
# 1. Navigate to frontend directory
cd frontend

# 2. Install dependencies
npm install

# 3. Run unit tests
npm test

# 4. Start local Vite development server
npm run dev

# 5. Build production bundle
npm run build
```

---

## 5. Operations & Production Runbook

### 5.1 Source Dump Refresh (IT → Application)
When a fresh database dump is imported into `corob_source`:
1. IT imports the updated `.sql.gz` dump on the physical host.
2. Invalidate the backend in-memory cache immediately so new rows reflect:
   ```bash
   curl -X POST https://<domain>/api/admin/source/refresh \
     -H "Authorization: Bearer <ADMIN_JWT_TOKEN>"
   ```
3. Verify connection and latency:
   ```bash
   curl https://<domain>/health/source
   ```

### 5.2 System Services Maintenance
Backend runs under systemd with automated daily cleanup:
- `systemctl status corob-backend.service`: Main FastAPI application daemon.
- `systemctl status corob-purge.timer`: Scheduled timer invoking `scripts/purge_expired.py` nightly.

### 5.3 Health & Diagnostic Endpoints
- `GET /health`: Core application and App DB ping.
- `GET /health/source`: Source DB pool ping, SSL validation, and latency check.
- `GET /api/me`: Returns identity, assigned company, roles, and active feature flags (`features.excel_upload`, `features.data_source`).

---

## 6. Security Invariants

1. **Proxy Trust**: Proxy headers (`X-Real-IP`, `X-Forwarded-For`) are only accepted when the direct peer IP falls within `TRUSTED_PROXY_CIDRS` (defaults to `127.0.0.1,::1`).
2. **SSRF Lockdown**: PDF template generation with WeasyPrint strictly enforces `allowed_protocols={"data"}`.
3. **Session Revocation**: `get_current_user` performs a live check on `is_active` in MySQL on every request.
4. **CSRF Protection**: All state-changing methods (`POST`, `PUT`, `DELETE`, `PATCH`) must originate from `ALLOWED_ORIGIN`.

