# Graph Report - Corob_CRM  (2026-12-03)

## Corpus Check
- 234 files · ~143,242 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 3, .css 3, .service 2)

## Summary
- 1523 nodes · 3807 edges · 112 communities (92 shown, 20 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 122 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4d774b67`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- combined_upload.py
- review.py
- pm.ts
- machineOwnership.ts
- pm_images.py
- login.py
- EngineerPanel.tsx
- App.tsx
- test_hardening.py
- frontend/package.json
- auth.py
- FocusMode.tsx
- machine_ownership/router.py
- startup_loader.py
- engineer.py
- InstallationDashboard.tsx
- installation/router.py
- compilerOptions
- validate-coverage-ledger.cjs
- FastAPI
- compilerOptions
- package.json
- installation/cache.py
- point_table/router.py
- dependencies
- pm/cache.py
- dependencies
- Skeleton.tsx
- validate-findings.cjs
- print_report.py
- companies.py
- template.sh
- service.py
- validate-findings.test.cjs
- collectUnitErrors
- vite.config.ts
- scripts
- echarts-for-react.d.ts
- os
- tsconfig.json
- vercel.json
- db.py
- pandas
- InstallationDashboard.tsx
- validate-coverage-ledger.test.cjs
- storage.py
- upload.py
- compute_point_table
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- hitl-loop.template.sh
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- interface
- block-dangerous-git.sh
- CurrentUser
- preflightJsonText
- TTLCache
- test_account_status.py
- test_upload_limits.py
- roleAccess.test.mjs
- point_table/rules.py
- test_blob_store.py
- @types/react-dom

## God Nodes (most connected - your core abstractions)
1. `CurrentUser` - 59 edges
2. `get_connection()` - 51 edges
3. `useAuth()` - 29 edges
4. `upload_combined()` - 25 edges
5. `norm_code()` - 20 edges
6. `apply_outcomes()` - 20 edges
7. `get_learned_rules()` - 20 edges
8. `App()` - 19 edges
9. `PmDashboard()` - 19 edges
10. `lucide-react` - 19 edges

## Surprising Connections (you probably didn't know these)
- `get_pm_data()` --indirect_call--> `_slug()`  [INFERRED]
  backend/app/data/pm_repo.py → backend/app/domains/pm/cache.py
- `_prep_pm()` --indirect_call--> `norm_code()`  [INFERRED]
  backend/app/domains/point_table/analytics.py → backend/app/domains/_common.py
- `_prep_service()` --indirect_call--> `norm_code()`  [INFERRED]
  backend/app/domains/point_table/analytics.py → backend/app/domains/_common.py
- `short_staff_by_engineer()` --indirect_call--> `norm_code()`  [INFERRED]
  backend/app/domains/point_table/analytics.py → backend/app/domains/_common.py
- `save_open_installation()` --indirect_call--> `norm_code()`  [INFERRED]
  backend/app/domains/point_table/storage.py → backend/app/domains/_common.py

## Import Cycles
- None detected.

## Communities (112 total, 20 thin omitted)

### Community 0 - "combined_upload.py"
Cohesion: 0.13
Nodes (14): _sheet_names(), upload_combined(), describe_sheets(), find_installation_sheet(), load_installation_excel(), _loc(), process_installation_dataframe(), _scan() (+6 more)

### Community 1 - "review.py"
Cohesion: 0.06
Nodes (65): check_security(), get_connection(), load_pm_df(), log_label(), apply_outcomes(), count_matches(), export_rows(), label_text() (+57 more)

### Community 2 - "pm.ts"
Cohesion: 0.09
Nodes (45): answerReview(), authHeaders(), changeReviewLabel(), downloadRemarksExcel(), getPmDashboard(), getPmFilterOptions(), getPrintOptions(), getRemarkRows() (+37 more)

### Community 3 - "machineOwnership.ts"
Cohesion: 0.11
Nodes (33): api(), authHeaders(), handle(), upload(), assign(), assignFiltered(), ConflictRow, Engineer (+25 more)

### Community 4 - "pm_images.py"
Cohesion: 0.07
Nodes (24): _cache_get(), _cache_put(), clear_image_cache(), _entry_size(), fetch_ticket_images(), _get_img_pool(), _ident(), _is_configured() (+16 more)

### Community 5 - "login.py"
Cohesion: 0.15
Nodes (21): login(), LoginRequest, refresh(), _account_key(), _clear(), clear_account_failures(), clear_attempts(), _client_ip() (+13 more)

### Community 6 - "EngineerPanel.tsx"
Cohesion: 0.10
Nodes (32): EngineerMonthlyResponse, EngineerMonthRow, EngineerSource, EngineerUtilizationResponse, EngineerVisitsResponse, get(), getEngineerMonthly(), getEngineerUtilization() (+24 more)

### Community 7 - "App.tsx"
Cohesion: 0.08
Nodes (36): react-router-dom@^7.18.3, uploadPmFiles(), uploadCombined(), App(), queryClient, UploadGate(), AuthContext, AuthContextValue (+28 more)

### Community 8 - "test_hardening.py"
Cohesion: 0.11
Nodes (5): CsrfOriginCheckMiddleware, SecurityHeadersMiddleware, BanApiGet, test_audit_writes_and_never_raises(), test_csrf_check_fails_closed_and_still_blocks_foreign_origins()

### Community 9 - "frontend/package.json"
Cohesion: 0.12
Nodes (25): devDependencies, agentation@^3.1.2, eslint@^10.9.0, @eslint/js@^10.0.1, eslint-plugin-react-hooks@^7.1.1, eslint-plugin-react-refresh@^0.5.4, globals@^17.11.0, postcss@^8.5.26 (+17 more)

### Community 10 - "auth.py"
Cohesion: 0.19
Nodes (12): authenticate(), create_user(), _decode_token(), get_current_user(), _issue_token(), reissue_token(), jwt(), test_rate_limit_is_per_user() (+4 more)

### Community 11 - "FocusMode.tsx"
Cohesion: 0.09
Nodes (32): InstallationUploadResult, authHeaders(), CombinedUploadResponse, downloadPdfReport(), EmployeeDashboardResponse, EmployeeRow, EngineerUtilizationRow, FilterOptions (+24 more)

### Community 12 - "machine_ownership/router.py"
Cohesion: 0.18
Nodes (21): actor_name(), assign(), bulk(), conflicts(), filters(), history(), import_file(), resolve() (+13 more)

### Community 13 - "startup_loader.py"
Cohesion: 0.07
Nodes (40): get_source_connection(), get_installation_data(), load_installation_range(), set_installation_data(), get_all_pm_data(), get_pm_data(), load_pm_range(), set_pm_data() (+32 more)

### Community 14 - "engineer.py"
Cohesion: 0.09
Nodes (27): engineer_monthly(), engineer_utilization(), engineer_visits(), _installation_df_or_none(), _load_df(), _pm_df_or_none(), _service_df_or_none(), _clean_code() (+19 more)

### Community 15 - "InstallationDashboard.tsx"
Cohesion: 0.15
Nodes (16): get(), getInstallationDashboard(), getInstallationFilters(), InstallationCount, InstallationDashboardResponse, InstallationDealerRow, InstallationDetailRow, InstallationFilterOptions (+8 more)

### Community 16 - "installation/router.py"
Cohesion: 0.22
Nodes (12): compute_installation_dashboard(), compute_installation_filter_options(), _count_by(), _filter(), _nunique_nonblank(), _prepare(), _split(), delete_installation_data() (+4 more)

### Community 17 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 18 - "validate-coverage-ledger.cjs"
Cohesion: 0.12
Nodes (24): ATTEMPT_FIELDS, ATTEMPT_STATUSES, createErrorList(), escapeUnsafeDiagnosticCharacters(), fs, hasValidUnicodeScalarValues(), hasVisibleProse(), path (+16 more)

### Community 19 - "FastAPI"
Cohesion: 0.13
Nodes (12): refresh_source(), require_excel_mode(), verify_tables(), get_status(), start_startup_load(), stop(), health(), health_db() (+4 more)

### Community 20 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 21 - "package.json"
Cohesion: 0.17
Nodes (12): autoprefixer@^10.5.4, tailwindcss@^4.3.3, @types/react@^19.2.18, devDependencies, autoprefixer@^10.5.4, postcss@^8.5.26, tailwindcss@^4.3.3, @types/react@^19.2.18 (+4 more)

### Community 22 - "installation/cache.py"
Cohesion: 0.17
Nodes (12): get_installation_data(), _get_installation_data_blob(), relink_installation_engineers(), save_installation_data(), _write(), create_session(), delete_session(), end_session() (+4 more)

### Community 23 - "point_table/router.py"
Cohesion: 0.15
Nodes (11): get_db(), require_employee(), write_audit(), Base, OpenInstallationRow, PointManual, filters(), save_manual() (+3 more)

### Community 24 - "dependencies"
Cohesion: 0.25
Nodes (8): dependencies, keycloak-js@^26.2.4, lucide-react@^1.37.0, react@^19.2.8, @supabase/supabase-js@^2.116.0, react, keycloak-js, @supabase/supabase-js

### Community 25 - "pm/cache.py"
Cohesion: 0.42
Nodes (9): get_all_pm_data(), _get_all_pm_data_blob(), get_pm_data(), _get_pm_data_blob(), load_pm_frame(), save_pm_data(), _slug(), load_pm_df() (+1 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (18): @fontsource/poppins@^5.3.0, react-dom@^19.2.8, @tanstack/react-query@^5.102.8, @tanstack/react-table@^8.21.3, dependencies, echarts@^6.1.0, echarts-for-react@^3.0.6, @fontsource/poppins@^5.3.0 (+10 more)

### Community 27 - "Skeleton.tsx"
Cohesion: 0.47
Nodes (7): Skeleton(), SkeletonCard(), SkeletonPaginationBar(), SkeletonPanel(), SkeletonTableRows(), FocusModeSkeleton(), PmDashboardSkeleton()

### Community 28 - "validate-findings.cjs"
Cohesion: 0.11
Nodes (37): canonicalKey(), append(), encode(), codePointLength(), collect(), collectDataLimitErrors(), collectFindingSemanticErrors(), collectSchemaErrors() (+29 more)

### Community 29 - "print_report.py"
Cohesion: 0.25
Nodes (8): rate_limit(), compute_pm_dashboard(), compute_pm_filter_options(), _trend(), resolve_company(), _frame_or_404(), pm_dashboard(), pm_filters()

### Community 30 - "companies.py"
Cohesion: 0.16
Nodes (8): _dedupe_sort(), get_companies(), list_companies(), list_companies(), look_up_domain(), _reset_cache(), test_list_companies_returns_all_pm_companies_in_mysql_mode(), test_startup_sequence_runs_current_year_then_history_in_order()

### Community 31 - "template.sh"
Cohesion: 0.22
Nodes (18): ask(), ask_secret(), banner(), _clear(), _existing(), finish(), note(), open_url() (+10 more)

### Community 32 - "service.py"
Cohesion: 0.23
Nodes (20): norm_code(), MachineOwner, MachineOwnerHistory, OwnershipConflict, apply_reassign_frame(), assign(), _chunks(), conflicts() (+12 more)

### Community 33 - "validate-findings.test.cjs"
Cohesion: 0.11
Nodes (17): LIMITS, assert, confirmed(), errorsFor(), evidence(), fs, needsValidation(), os (+9 more)

### Community 34 - "collectUnitErrors"
Cohesion: 0.27
Nodes (18): canonicalCoverageId(), collectUnitErrors(), encodeCanonicalRef(), hasOwn(), hasValidSemanticFields(), isCanonicalRef(), isObject(), isOwnedArtifactPath() (+10 more)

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
Nodes (8): audit_sql(), _bool(), client(), jwt(), test_admin_has_access(), test_jwt_and_role_required(), test_session_is_bound_to_owner(), fake()

### Community 46 - "db.py"
Cohesion: 0.18
Nodes (6): get_pool(), get_source_pool(), _get_sqlalchemy_components(), __getattr__(), test_mysql_tls_without_ca_refuses_instead_of_going_unverified(), db()

### Community 47 - "pandas"
Cohesion: 0.44
Nodes (5): build_ticket_context(), _dt(), _pairs(), ticket_pdf(), _v()

### Community 48 - "InstallationDashboard.tsx"
Cohesion: 0.15
Nodes (19): downloadPmReport(), fetchTicketPdf(), getCompanies(), PmTrendChart(), PdfViewerModal(), Card(), KpiCard(), KpiTone (+11 more)

### Community 49 - "validate-coverage-ledger.test.cjs"
Cohesion: 0.13
Nodes (12): LIMITS, archivedAttempt(), assert, fs, localCheck(), os, path, sourceCheck() (+4 more)

### Community 50 - "storage.py"
Cohesion: 0.24
Nodes (10): point_table(), get_filters(), get_manual(), get_open_installation(), get_owner_frame(), get_pm_frame(), get_service_frame(), save_open_installation() (+2 more)

### Community 51 - "upload.py"
Cohesion: 0.23
Nodes (5): audit(), process_pm_dataframe(), upload_pm_data(), validate_pm_excel(), ValidationError

### Community 52 - "compute_point_table"
Cohesion: 0.25
Nodes (7): month_bounds(), month_end_date(), compute_point_table(), _lower(), _prep_pm(), _prep_service(), short_staff_by_engineer()

### Community 60 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 61 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 62 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 63 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 64 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 65 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 66 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 67 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 68 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 69 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 70 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 71 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 72 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 73 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 74 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 75 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 76 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 77 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 78 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 79 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 80 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 81 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 82 - "interface"
Cohesion: 0.33
Nodes (5): interface, display_name, short_description, policy, allow_implicit_invocation

### Community 83 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 84 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 85 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 86 - "hitl-loop.template.sh"
Cohesion: 0.83
Nodes (3): capture(), hitl-loop.template.sh script, step()

### Community 87 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 88 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 89 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 90 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 91 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 92 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 93 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 94 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 95 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 96 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 97 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 98 - "interface"
Cohesion: 0.50
Nodes (3): interface, display_name, short_description

### Community 101 - "CurrentUser"
Cohesion: 0.23
Nodes (7): me(), CurrentUser, require_roles(), test_combined_upload_admin_only_guard(), test_current_user_properties(), test_require_roles_guard(), test_ticket_report_guard_permits_admin()

### Community 102 - "preflightJsonText"
Cohesion: 0.40
Nodes (11): JsonStructureError, preflightJsonText(), beginContainer(), beginString(), beginValue(), closeContainer(), countValue(), currentContainer() (+3 more)

### Community 104 - "test_account_status.py"
Cohesion: 0.29
Nodes (6): active_user(), fake_db(), jwt(), test_deactivated_user_is_rejected_on_next_request(), test_refresh_reissues_for_active_user_and_refuses_disabled_or_missing_token(), x()

### Community 105 - "test_upload_limits.py"
Cohesion: 0.42
Nodes (5): read_capped(), test_oversized_file_rejected(), test_zip_bomb_rejected_but_normal_zip_and_non_zip_pass(), upload(), zipped()

### Community 107 - "point_table/rules.py"
Cohesion: 0.46
Nodes (5): band(), count_points(), ratio(), score(), to_fraction()

### Community 108 - "test_blob_store.py"
Cohesion: 0.48
Nodes (3): _boom(), Evil, test_forged_or_tampered_blob_is_never_unpickled()

### Community 109 - "@types/react-dom"
Cohesion: 0.67
Nodes (3): @types/react-dom@^19.2.4, @types/react-dom@^19.2.7, @types/react-dom

## Knowledge Gaps
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lucide-react` connect `InstallationDashboard.tsx` to `pm.ts`, `EngineerPanel.tsx`, `App.tsx`, `frontend/package.json`, `FocusMode.tsx`, `dependencies`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `CurrentUser` (e.g. with `upload_combined()` and `engineer_monthly()`) actually correct?**
  _`CurrentUser` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `combined_upload.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13068181818181818 - nodes in this community are weakly interconnected._
- **Why does `CurrentUser` connect `CurrentUser` to `combined_upload.py`, `review.py`, `login.py`, `test_account_status.py`, `auth.py`, `engineer.py`, `pandas`, `installation/router.py`, `FastAPI`, `upload.py`, `pm/cache.py`, `print_report.py`, `companies.py`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `review.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06230847803881512 - nodes in this community are weakly interconnected._
- **Why does `get_connection()` connect `review.py` to `login.py`, `auth.py`, `startup_loader.py`, `db.py`, `engineer.py`, `installation/router.py`, `upload.py`, `FastAPI`, `installation/cache.py`, `pm/cache.py`, `companies.py`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **Should `pm.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.08784313725490196 - nodes in this community are weakly interconnected._