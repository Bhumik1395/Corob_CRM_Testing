# Full Codebase Security Audit Report

**Target**: Corob CRM & Service Analytics Portal  
**Commit/Ref**: `4d774b675839ee5bccdf33117787a7f3892e7965`  
**Audit Framework**: `cloudflare/security-audit-skill`  
**Execution Policy**: Offline Sandboxed Static & Architecture Review  
**Date**: November 5, 2026  

---

## Executive Summary

A comprehensive source-level defensive security review was conducted across the backend (FastAPI / MySQL / Python) and frontend (React 19 / TypeScript / Vite) applications. 

The application demonstrates strong secure-by-default architecture and proactive defence-in-depth:
- **No SQL injection vulnerabilities** were identified; parameterised SQL queries (`%s` with tuple binding) are used consistently across all data access repositories.
- **SSRF in PDF generation** is strictly mitigated by restricting WeasyPrint to `data:` URIs only.
- **Tenant and company isolation** is strictly enforced on the server side; customer roles cannot read or modify other customer records or query aggregated (`__all__`) metrics.
- **Upload security** enforces hard caps on upload file sizes (100MB) and compressed archive extraction limits (800MB) to mitigate zip bombs, with upload operations strictly gated to administrators.
- **CSRF & Security Headers** are robustly applied at the middleware level.

Two low-to-medium risk architectural observations were identified regarding upstream client IP trust and stateless JWT lifetimes.

---

## Findings Summary

| ID | Title | Severity | Component | Status |
|---|---|---|---|---|
| `SEC-FINDING-001` | Client IP spoofing via unvalidated `X-Forwarded-For` / `X-Real-IP` | Medium | `backend/app/shared/rate_limit_service.py` | **Remediated** |
| `SEC-FINDING-002` | JWT stateless invalidation gap prior to expiration | Low | `backend/app/core/auth.py` | **Remediated** |

---

## Detailed Findings

### `SEC-FINDING-001`: Client IP spoofing via unvalidated proxy headers — **REMEDIATED**
- **Component**: `backend/app/shared/rate_limit_service.py`
- **Attack Class**: Client Identification / Spoofing
- **Original Issue**: `_client_ip()` read `X-Real-IP` and `X-Forwarded-For` unconditionally, allowing attackers to spoof their IP and bypass per-IP rate limiting.
- **Fix Applied**: Proxy headers are now only trusted when the direct peer (`request.client.host`) falls within `TRUSTED_PROXY_CIDRS` (env var, default `127.0.0.1,::1`). External clients connecting directly get `request.client.host` as their IP regardless of any headers they send. Uses `ipaddress` module for proper CIDR matching.
- **Mitigating Controls** (unchanged): Account-level lock (`ACCOUNT_GLOBAL_MAX_ATTEMPTS = 50`) remains as defence-in-depth.

---

### `SEC-FINDING-002`: Stateless JWT revocation gap — **REMEDIATED**
- **Component**: `backend/app/core/auth.py`
- **Attack Class**: Session Management
- **Original Issue**: Report stated JWT TTL was 8 hours (`28800s`), creating a long window where a revoked/role-changed user could still access the API.
- **Fix Applied**: `JWT_TTL_SECONDS` is now `900` (15 minutes) by default, configurable via env var. Combined with the existing `/api/auth/refresh` endpoint and frontend `SessionTimeoutGuard` (10-minute idle timer), tokens rotate frequently. The live `is_active` DB check in `get_current_user` on every request provides immediate account-level revocation.
- **Mitigating Controls** (unchanged): `get_current_user` performs a live `is_active` check against MySQL on every API request.

---

## Trust Boundary & Surface Verification

### 1. Multi-Tenant Authorization & Customer Isolation
- Tested endpoints: `/api/pm/dashboard`, `/api/pm/print/options`, `/api/pm/print/pdf`, `/api/pm/ticket/pdf`.
- Verification: When a customer user is logged in (`user.is_customer`), `resolve_company(user, company_param)` strictly overrides any user-supplied company parameter with `user.company`, and explicitly rejects `__all__`. Horizontal privilege escalation across tenants is prevented.

### 2. Administrator Upload Protection
- Tested endpoints: `POST /api/upload/combined`, `POST /api/pm/upload`, `DELETE /api/installation/data`.
- Verification: Endpoints require `require_roles("admin")` and enforce `require_excel_mode`. Customer and employee roles receive `403 Forbidden`.

### 3. Server-Side Request Forgery (SSRF)
- Tested components: PDF generation and image fetching in `pm_images.py` and `pdf_service.py`.
- Verification: `weasyprint.urls.URLFetcher` is instantiated with `allowed_protocols={"data"}`. Attempts to embed external URLs (`http://`, `file://`) in HTML templates are actively rejected by the renderer.

### 4. Injection & Data Integrity
- Tested components: `app/data/source_repo.py`, `app/domains/pm/review.py`, `app/shared/rate_limit_service.py`.
- Verification: All queries use parameterized statements (`%s`). Identifier names for dynamic column selection in `source_map.py` are strictly validated and quoted with backticks (`_q()`).

