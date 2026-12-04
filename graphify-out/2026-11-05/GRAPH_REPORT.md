# Graph Report - Corob_CRM  (2026-11-05)

## Corpus Check
- 170 files · ~80,697 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 3, .service 2, .css 2)

## Summary
- 1074 nodes · 2915 edges · 60 communities (43 shown, 17 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 81 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4d774b67`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- combined_upload.py
- review.py
- pm.ts
- get_connection
- reports.py
- login.py
- EngineerPanel.tsx
- App.tsx
- db.py
- frontend/package.json
- auth.py
- FocusMode.tsx
- PmDashboard.tsx
- source_repo.py
- engineer.py
- InstallationDashboard.tsx
- installation/router.py
- compilerOptions
- validate-coverage-ledger.cjs
- FastAPI
- compilerOptions
- package.json
- installation/cache.py
- palette.ts
- dependencies
- pandas
- dependencies
- Skeleton.tsx
- validate-findings.test.cjs
- test_account_status.py
- companies.py
- _issue_token
- roleAccess.test.mjs
- validate-findings.cjs
- test_service_calls_auth.py
- vite.config.ts
- scripts
- echarts-for-react.d.ts
- os
- tsconfig.json
- vercel.json
- validate
- test_upload_limits.py
- validateDocument
- TTLCache
- check
- me.py
- @types/react

## God Nodes (most connected - your core abstractions)
1. `CurrentUser` - 59 edges
2. `get_connection()` - 49 edges
3. `useAuth()` - 29 edges
4. `upload_combined()` - 25 edges
5. `PmDashboard()` - 19 edges
6. `lucide-react` - 19 edges
7. `apply_outcomes()` - 18 edges
8. `get_learned_rules()` - 18 edges
9. `compilerOptions` - 18 edges
10. `require_roles()` - 17 edges

## Surprising Connections (you probably didn't know these)
- `upload_combined()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/combined_upload.py → backend/app/core/auth.py
- `refresh_source()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/data_admin.py → backend/app/core/auth.py
- `engineer_monthly()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/engineer.py → backend/app/core/auth.py
- `engineer_utilization()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/engineer.py → backend/app/core/auth.py
- `engineer_visits()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/engineer.py → backend/app/core/auth.py

## Import Cycles
- None detected.

## Communities (60 total, 17 thin omitted)

### Community 0 - "combined_upload.py"
Cohesion: 0.13
Nodes (14): _sheet_names(), upload_combined(), describe_sheets(), find_installation_sheet(), load_installation_excel(), _loc(), process_installation_dataframe(), _scan() (+6 more)

### Community 1 - "review.py"
Cohesion: 0.06
Nodes (65): CurrentUser, rate_limit(), compute_pm_dashboard(), compute_pm_filter_options(), _trend(), get_all_pm_data(), load_pm_df(), load_pm_frame() (+57 more)

### Community 2 - "pm.ts"
Cohesion: 0.09
Nodes (44): answerReview(), authHeaders(), changeReviewLabel(), downloadRemarksExcel(), getPmDashboard(), getPmFilterOptions(), getPrintOptions(), getRemarkRows() (+36 more)

### Community 3 - "get_connection"
Cohesion: 0.17
Nodes (20): get_connection(), delete_session(), end_session(), _clear_lockouts(), cmd_activate(), cmd_add(), cmd_add_company(), cmd_deactivate() (+12 more)

### Community 4 - "reports.py"
Cohesion: 0.09
Nodes (15): build_report_pdf(), _chart(), _fig_to_base64(), render_bar_chart(), render_line_chart(), render_pie_chart(), get_filters(), compute_filter_options() (+7 more)

### Community 5 - "login.py"
Cohesion: 0.10
Nodes (25): login(), LoginRequest, refresh(), get_pool(), get_source_pool(), _account_key(), _clear(), clear_account_failures() (+17 more)

### Community 6 - "EngineerPanel.tsx"
Cohesion: 0.13
Nodes (25): EngineerMonthlyResponse, EngineerMonthRow, EngineerSource, EngineerUtilizationResponse, EngineerVisitsResponse, get(), getEngineerMonthly(), getEngineerUtilization() (+17 more)

### Community 7 - "App.tsx"
Cohesion: 0.09
Nodes (31): uploadPmFiles(), uploadCombined(), App(), queryClient, UploadGate(), AuthContext, AuthContextValue, AuthProvider() (+23 more)

### Community 8 - "db.py"
Cohesion: 0.13
Nodes (4): CsrfOriginCheckMiddleware, SecurityHeadersMiddleware, test_audit_writes_and_never_raises(), test_csrf_check_fails_closed_and_still_blocks_foreign_origins()

### Community 9 - "frontend/package.json"
Cohesion: 0.12
Nodes (25): devDependencies, agentation@^3.1.2, eslint@^10.9.0, @eslint/js@^10.0.1, eslint-plugin-react-hooks@^7.1.1, eslint-plugin-react-refresh@^0.5.4, globals@^17.11.0, postcss@^8.5.26 (+17 more)

### Community 10 - "auth.py"
Cohesion: 0.21
Nodes (12): authenticate(), create_user(), _decode_token(), get_current_user(), _issue_token(), reissue_token(), test_authenticate_admin_user(), test_combined_upload_admin_only_guard() (+4 more)

### Community 11 - "FocusMode.tsx"
Cohesion: 0.11
Nodes (27): InstallationUploadResult, downloadPmReport(), getCompanies(), authHeaders(), CombinedUploadResponse, downloadPdfReport(), EmployeeDashboardResponse, EmployeeRow (+19 more)

### Community 12 - "PmDashboard.tsx"
Cohesion: 0.20
Nodes (10): fetchTicketPdf(), PmTrendChart(), PdfViewerModal(), RepeatMachinesTable(), KpiCard(), KpiTone, TONES, Pagination() (+2 more)

### Community 13 - "source_repo.py"
Cohesion: 0.11
Nodes (20): get_source_connection(), get_all_pm_data(), get_pm_data(), _load(), get_service_data(), _load(), SourceTable, company_names_for() (+12 more)

### Community 14 - "engineer.py"
Cohesion: 0.11
Nodes (25): engineer_monthly(), engineer_utilization(), engineer_visits(), _installation_df_or_none(), _load_df(), _pm_df_or_none(), _service_df_or_none(), _clean_code() (+17 more)

### Community 15 - "InstallationDashboard.tsx"
Cohesion: 0.14
Nodes (22): get(), getInstallationDashboard(), getInstallationFilters(), InstallationCount, InstallationDashboardResponse, InstallationDealerRow, InstallationDetailRow, InstallationFilterOptions (+14 more)

### Community 16 - "installation/router.py"
Cohesion: 0.26
Nodes (10): compute_installation_dashboard(), compute_installation_filter_options(), _count_by(), _filter(), _nunique_nonblank(), _prepare(), _split(), _frame_or_404() (+2 more)

### Community 17 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 18 - "validate-coverage-ledger.cjs"
Cohesion: 0.06
Nodes (65): ATTEMPT_FIELDS, ATTEMPT_STATUSES, canonicalCoverageId(), collectUnitErrors(), createErrorList(), encodeCanonicalRef(), escapeUnsafeDiagnosticCharacters(), fs (+57 more)

### Community 19 - "FastAPI"
Cohesion: 0.10
Nodes (14): refresh_source(), audit(), require_roles(), require_excel_mode(), verify_tables(), delete_installation_data(), installation_delete(), health() (+6 more)

### Community 20 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 21 - "package.json"
Cohesion: 0.17
Nodes (12): autoprefixer@^10.5.4, tailwindcss@^4.3.3, @types/react-dom@^19.2.4, devDependencies, autoprefixer@^10.5.4, postcss@^8.5.26, tailwindcss@^4.3.3, @types/react-dom@^19.2.7 (+4 more)

### Community 22 - "installation/cache.py"
Cohesion: 0.13
Nodes (17): get_installation_data(), _load(), get_installation_data(), _get_installation_data_blob(), relink_installation_engineers(), save_installation_data(), _write(), create_session() (+9 more)

### Community 23 - "palette.ts"
Cohesion: 0.20
Nodes (13): InstallTrendPoint, MonthlyTrendChart(), TrendPoint, RegionVisitTypeChart(), Legend(), useFocusFilter(), formatHours(), COLORS (+5 more)

### Community 24 - "dependencies"
Cohesion: 0.22
Nodes (9): dependencies, keycloak-js@^26.2.4, lucide-react@^1.37.0, react@^19.2.8, react-router-dom@^7.18.3, @supabase/supabase-js@^2.116.0, react, keycloak-js (+1 more)

### Community 25 - "pandas"
Cohesion: 0.19
Nodes (12): _get_all_pm_data_blob(), get_pm_data(), _get_pm_data_blob(), save_pm_data(), _slug(), dedupe_pm_rows(), process_pm_dataframe(), upload_pm_data() (+4 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (18): @fontsource/poppins@^5.3.0, react-dom@^19.2.8, @tanstack/react-query@^5.102.8, @tanstack/react-table@^8.21.3, dependencies, echarts@^6.1.0, echarts-for-react@^3.0.6, @fontsource/poppins@^5.3.0 (+10 more)

### Community 27 - "Skeleton.tsx"
Cohesion: 0.47
Nodes (7): Skeleton(), SkeletonCard(), SkeletonPaginationBar(), SkeletonPanel(), SkeletonTableRows(), FocusModeSkeleton(), PmDashboardSkeleton()

### Community 28 - "validate-findings.test.cjs"
Cohesion: 0.11
Nodes (17): LIMITS, assert, confirmed(), errorsFor(), evidence(), fs, needsValidation(), os (+9 more)

### Community 29 - "test_account_status.py"
Cohesion: 0.33
Nodes (6): active_user(), fake_db(), jwt(), test_deactivated_user_is_rejected_on_next_request(), test_refresh_reissues_for_active_user_and_refuses_disabled_or_missing_token(), x()

### Community 30 - "companies.py"
Cohesion: 0.48
Nodes (3): get_companies(), list_companies(), look_up_domain()

### Community 31 - "_issue_token"
Cohesion: 0.33
Nodes (4): jwt(), test_outcomes_unchanged_and_cached(), test_rate_limit_is_per_user(), x()

### Community 33 - "validate-findings.cjs"
Cohesion: 0.15
Nodes (14): enforceJsonTextLimits(), markArrayItem(), fs, JsonStructureError, loadSchema(), path, readFileWithinLimit(), run() (+6 more)

### Community 34 - "test_service_calls_auth.py"
Cohesion: 0.50
Nodes (6): client(), jwt(), test_admin_has_access(), test_jwt_and_role_required(), test_session_is_bound_to_owner(), fake()

### Community 35 - "vite.config.ts"
Cohesion: 0.29
Nodes (6): @tailwindcss/vite@^4.3.3, vite@^8.2.2, @vitejs/plugin-react@^6.1.0, @tailwindcss/vite, vite, @vitejs/plugin-react

### Community 36 - "scripts"
Cohesion: 0.33
Nodes (6): scripts, build, dev, lint, preview, test

### Community 37 - "echarts-for-react.d.ts"
Cohesion: 0.33
Nodes (3): echarts-for-react, EChartsReactProps, ReactECharts

### Community 38 - "os"
Cohesion: 0.26
Nodes (6): audit_sql(), check_security(), _bool(), fetch_ticket_images(), _ident(), _to_data_uri()

### Community 46 - "validate"
Cohesion: 0.36
Nodes (9): canonicalKey(), append(), encode(), codePointLength(), deepEqual(), findDiscriminator(), hasOwn(), typeOf() (+1 more)

### Community 47 - "test_upload_limits.py"
Cohesion: 0.42
Nodes (5): read_capped(), test_oversized_file_rejected(), test_zip_bomb_rejected_but_normal_zip_and_non_zip_pass(), upload(), zipped()

### Community 48 - "validateDocument"
Cohesion: 0.36
Nodes (8): collectFindingSemanticErrors(), collectSchemaErrors(), collectUnchecked(), createErrorList(), hasValidUnicodeScalarValues(), hasVisibleProse(), isSafeRelativeSourcePath(), validateDocument()

### Community 50 - "check"
Cohesion: 0.47
Nodes (6): collect(), collectDataLimitErrors(), check(), escapeUnsafeDiagnosticCharacters(), propertyPath(), safeQuote()

### Community 52 - "@types/react"
Cohesion: 0.67
Nodes (3): @types/react@^19.2.18, @types/react@^19.2.18, @types/react

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CurrentUser` connect `review.py` to `combined_upload.py`, `reports.py`, `login.py`, `auth.py`, `engineer.py`, `installation/router.py`, `FastAPI`, `me.py`, `pandas`, `test_account_status.py`, `companies.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `CurrentUser` (e.g. with `upload_combined()` and `get_companies()`) actually correct?**
  _`CurrentUser` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Should `combined_upload.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13068181818181818 - nodes in this community are weakly interconnected._
- **Why does `get_connection()` connect `get_connection` to `review.py`, `login.py`, `auth.py`, `source_repo.py`, `engineer.py`, `FastAPI`, `installation/cache.py`, `pandas`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `review.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05841584158415842 - nodes in this community are weakly interconnected._
- **Why does `lucide-react` connect `App.tsx` to `pm.ts`, `frontend/package.json`, `FocusMode.tsx`, `PmDashboard.tsx`, `InstallationDashboard.tsx`, `palette.ts`, `dependencies`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Should `pm.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.08928571428571429 - nodes in this community are weakly interconnected._