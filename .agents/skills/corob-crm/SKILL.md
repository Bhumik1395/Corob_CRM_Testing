---
name: corob-crm
description: Complete architecture, operational runbook, and development workflow for the Corob CRM & Service Analytics Portal.
---

# Corob CRM & Service Analytics Portal Skill

Use this skill when developing, testing, deploying, or troubleshooting the Corob CRM application.

## Quick Reference Commands

### Start Services
- **Backend**: `uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload` (from `backend/`)
- **Frontend**: `npm run dev` (from `frontend/`)
- **Production Build**: `npm run build` (from `frontend/`)

### Key Diagnostic Endpoints
- App Health: `GET /health`
- Source DB Health: `GET /health/source`
- User & Feature Flags: `GET /api/me`
- Refresh In-Memory Data Cache: `POST /api/admin/source/refresh`

### Environment Switch (`DATA_SOURCE`)
- Set `DATA_SOURCE=mysql` in `backend/.env` for production reads from `corob_source`.
- Set `DATA_SOURCE=excel` and `ENABLE_EXCEL_UPLOAD=true` for local testing with Excel uploads.

For full architectural diagrams, role matrices, security invariants, and runbooks, refer to [.agents/workflows/corob-crm.md](../../workflows/corob-crm.md).

