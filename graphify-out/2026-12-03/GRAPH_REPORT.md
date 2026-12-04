# Graph Report - Corob_CRM  (2026-11-05)

## Corpus Check
- 212 files · ~128,535 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 3, .service 2, .css 2)

## Summary
- 1300 nodes · 3123 edges · 101 communities (84 shown, 17 thin omitted)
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
- test_role_access_control.py
- frontend/package.json
- CurrentUser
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
- validate-findings.cjs
- print_report.py
- companies.py
- template.sh
- installation/cache.py
- outcome.py
- employees.py
- vite.config.ts
- scripts
- echarts-for-react.d.ts
- os
- tsconfig.json
- vercel.json
- db.py
- ticket_report.py
- lucide-react
- print_pdf.py
- get_learned_rules
- filters.py
- @types/react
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
10. `InstallationDashboard()` - 17 edges

## Surprising Connections (you probably didn't know these)
- `upload_combined()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/combined_upload.py → backend/app/core/auth.py
- `get_companies()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/companies.py → backend/app/core/auth.py
- `refresh_source()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/data_admin.py → backend/app/core/auth.py
- `engineer_monthly()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/engineer.py → backend/app/core/auth.py
- `engineer_utilization()` --uses--> `CurrentUser`  [INFERRED]
  backend/app/api/engineer.py → backend/app/core/auth.py

## Import Cycles
- None detected.

## Communities (101 total, 17 thin omitted)

### Community 0 - "combined_upload.py"
Cohesion: 0.11
Nodes (16): _sheet_names(), upload_combined(), describe_sheets(), find_installation_sheet(), load_installation_excel(), _loc(), process_installation_dataframe(), _scan() (+8 more)

### Community 1 - "review.py"
Cohesion: 0.18
Nodes (20): get_connection(), log_label(), clear_overrides(), get_overrides(), set_overrides(), Answer, _check_label(), NewLabel (+12 more)

### Community 2 - "pm.ts"
Cohesion: 0.09
Nodes (43): answerReview(), authHeaders(), changeReviewLabel(), downloadRemarksExcel(), getPmFilterOptions(), getPrintOptions(), getRemarkRows(), getReviewHistory() (+35 more)

### Community 3 - "get_connection"
Cohesion: 0.27
Nodes (16): _clear_lockouts(), cmd_activate(), cmd_add(), cmd_add_company(), cmd_deactivate(), cmd_list(), cmd_list_companies(), cmd_passwd() (+8 more)

### Community 4 - "reports.py"
Cohesion: 0.18
Nodes (7): _build_breakdown(), compute_focus(), generate_pdf(), create_report(), _format_period(), dashboard_focus(), get_authorized_session_df()

### Community 5 - "login.py"
Cohesion: 0.11
Nodes (24): login(), LoginRequest, refresh(), reissue_token(), _account_key(), _clear(), clear_account_failures(), clear_attempts() (+16 more)

### Community 6 - "EngineerPanel.tsx"
Cohesion: 0.14
Nodes (20): EngineerMonthlyResponse, EngineerMonthRow, EngineerSource, EngineerUtilizationResponse, EngineerVisitsResponse, get(), getEngineerMonthly(), getEngineerUtilization() (+12 more)

### Community 7 - "App.tsx"
Cohesion: 0.10
Nodes (29): uploadPmFiles(), uploadCombined(), App(), queryClient, UploadGate(), AuthContext, AuthContextValue, AuthProvider() (+21 more)

### Community 8 - "test_role_access_control.py"
Cohesion: 0.07
Nodes (26): authenticate(), _decode_token(), _issue_token(), require_roles(), CsrfOriginCheckMiddleware, SecurityHeadersMiddleware, active_user(), fake_db() (+18 more)

### Community 9 - "frontend/package.json"
Cohesion: 0.12
Nodes (25): devDependencies, agentation@^3.1.2, eslint@^10.9.0, @eslint/js@^10.0.1, eslint-plugin-react-hooks@^7.1.1, eslint-plugin-react-refresh@^0.5.4, globals@^17.11.0, postcss@^8.5.26 (+17 more)

### Community 10 - "CurrentUser"
Cohesion: 0.13
Nodes (10): me(), create_user(), CurrentUser, get_current_user(), rate_limit(), jwt(), test_outcomes_unchanged_and_cached(), test_rate_limit_is_per_user() (+2 more)

### Community 11 - "FocusMode.tsx"
Cohesion: 0.10
Nodes (29): InstallationUploadResult, authHeaders(), CombinedUploadResponse, downloadPdfReport(), EmployeeDashboardResponse, EmployeeRow, EngineerUtilizationRow, FilterOptions (+21 more)

### Community 12 - "PmDashboard.tsx"
Cohesion: 0.19
Nodes (15): getEngineerVisits(), fetchTicketPdf(), getCompanies(), getPmDashboard(), PmTrendChart(), EngineerVisits(), PdfViewerModal(), RepeatMachinesTable() (+7 more)

### Community 13 - "source_repo.py"
Cohesion: 0.07
Nodes (26): get_source_connection(), get_installation_data(), _load(), get_service_data(), _load(), SourceTable, company_names_for(), load() (+18 more)

### Community 14 - "engineer.py"
Cohesion: 0.18
Nodes (19): engineer_monthly(), engineer_utilization(), engineer_visits(), _installation_df_or_none(), _load_df(), _pm_df_or_none(), _service_df_or_none(), _clean_code() (+11 more)

### Community 15 - "InstallationDashboard.tsx"
Cohesion: 0.14
Nodes (22): get(), getInstallationDashboard(), getInstallationFilters(), InstallationCount, InstallationDashboardResponse, InstallationDealerRow, InstallationDetailRow, InstallationFilterOptions (+14 more)

### Community 16 - "installation/router.py"
Cohesion: 0.22
Nodes (12): compute_installation_dashboard(), compute_installation_filter_options(), _count_by(), _filter(), _nunique_nonblank(), _prepare(), _split(), delete_installation_data() (+4 more)

### Community 17 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 18 - "validate-coverage-ledger.cjs"
Cohesion: 0.06
Nodes (65): ATTEMPT_FIELDS, ATTEMPT_STATUSES, canonicalCoverageId(), collectUnitErrors(), createErrorList(), encodeCanonicalRef(), escapeUnsafeDiagnosticCharacters(), fs (+57 more)

### Community 19 - "FastAPI"
Cohesion: 0.15
Nodes (10): require_excel_mode(), read_capped(), upload_pm_data(), test_pm_loader_passes_a_slug_to_the_repo(), test_uploads_allowed_in_excel_mode(), test_uploads_blocked_in_mysql_mode(), test_oversized_file_rejected(), test_zip_bomb_rejected_but_normal_zip_and_non_zip_pass() (+2 more)

### Community 20 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 21 - "package.json"
Cohesion: 0.17
Nodes (12): autoprefixer@^10.5.4, tailwindcss@^4.3.3, @types/react-dom@^19.2.4, devDependencies, autoprefixer@^10.5.4, postcss@^8.5.26, tailwindcss@^4.3.3, @types/react-dom@^19.2.7 (+4 more)

### Community 22 - "installation/cache.py"
Cohesion: 0.19
Nodes (9): create_session(), get_session_data(), dumps(), loads(), _mac(), _boom(), Evil, test_forged_or_tampered_blob_is_never_unpickled() (+1 more)

### Community 23 - "palette.ts"
Cohesion: 0.36
Nodes (5): InstallTrendPoint, TrendPoint, COLORS, TOOLTIP, echarts-for-react

### Community 24 - "dependencies"
Cohesion: 0.22
Nodes (9): dependencies, keycloak-js@^26.2.4, lucide-react@^1.37.0, react@^19.2.8, react-router-dom@^7.18.3, @supabase/supabase-js@^2.116.0, react, keycloak-js (+1 more)

### Community 25 - "pandas"
Cohesion: 0.22
Nodes (15): get_all_pm_data(), get_pm_data(), _load(), get_all_pm_data(), _get_all_pm_data_blob(), get_pm_data(), _get_pm_data_blob(), save_pm_data() (+7 more)

### Community 26 - "dependencies"
Cohesion: 0.14
Nodes (18): @fontsource/poppins@^5.3.0, react-dom@^19.2.8, @tanstack/react-query@^5.102.8, @tanstack/react-table@^8.21.3, dependencies, echarts@^6.1.0, echarts-for-react@^3.0.6, @fontsource/poppins@^5.3.0 (+10 more)

### Community 27 - "Skeleton.tsx"
Cohesion: 0.38
Nodes (8): Skeleton(), SkeletonCard(), SkeletonPaginationBar(), SkeletonPanel(), SkeletonTableRows(), AuthInitSkeleton(), FocusModeSkeleton(), PmDashboardSkeleton()

### Community 28 - "validate-findings.cjs"
Cohesion: 0.05
Nodes (56): canonicalKey(), append(), encode(), codePointLength(), collect(), collectDataLimitErrors(), collectFindingSemanticErrors(), collectSchemaErrors() (+48 more)

### Community 29 - "print_report.py"
Cohesion: 0.19
Nodes (14): compute_pm_dashboard(), compute_pm_filter_options(), _trend(), load_pm_frame(), resolve_company(), _frame_or_404(), pm_dashboard(), pm_filters() (+6 more)

### Community 30 - "companies.py"
Cohesion: 0.48
Nodes (3): get_companies(), list_companies(), look_up_domain()

### Community 31 - "template.sh"
Cohesion: 0.22
Nodes (18): ask(), ask_secret(), banner(), _clear(), _existing(), finish(), note(), open_url() (+10 more)

### Community 32 - "installation/cache.py"
Cohesion: 0.22
Nodes (10): prepare_installation(), get_installation_data(), _get_installation_data_blob(), relink_installation_engineers(), save_installation_data(), _write(), dashboard_utilization(), _pm_and_installation() (+2 more)

### Community 33 - "outcome.py"
Cohesion: 0.29
Nodes (12): count_matches(), export_rows(), label_text(), _label_text(), list_remarks(), _match_learned(), next_question(), _remark_mask() (+4 more)

### Community 34 - "employees.py"
Cohesion: 0.16
Nodes (4): compute_employees(), dashboard_employees(), delete_session(), end_session()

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

### Community 46 - "db.py"
Cohesion: 0.19
Nodes (6): refresh_source(), audit(), get_pool(), get_source_pool(), _load(), load_supervisor_mapping()

### Community 47 - "ticket_report.py"
Cohesion: 0.21
Nodes (5): build_ticket_context(), _dt(), _pairs(), _v(), main()

### Community 48 - "lucide-react"
Cohesion: 0.30
Nodes (8): downloadPmReport(), Card(), Select(), monthName(), monthLabel(), PmPrintPage(), EngineerUtilization(), lucide-react

### Community 49 - "print_pdf.py"
Cohesion: 0.36
Nodes (6): build_report_pdf(), _chart(), _fig_to_base64(), render_bar_chart(), render_line_chart(), render_pie_chart()

### Community 50 - "get_learned_rules"
Cohesion: 0.42
Nodes (8): load_pm_df(), review_export(), review_history(), review_next(), review_remarks(), review_rows(), _text(), get_learned_rules()

### Community 52 - "@types/react"
Cohesion: 0.67
Nodes (3): @types/react@^19.2.18, @types/react@^19.2.18, @types/react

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

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `review.py` to `installation/cache.py`, `employees.py`, `get_connection`, `login.py`, `test_role_access_control.py`, `CurrentUser`, `source_repo.py`, `db.py`, `ticket_report.py`, `installation/router.py`, `get_learned_rules`, `installation/cache.py`, `pandas`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `CurrentUser` (e.g. with `upload_combined()` and `get_companies()`) actually correct?**
  _`CurrentUser` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Should `combined_upload.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11463414634146342 - nodes in this community are weakly interconnected._
- **Why does `CurrentUser` connect `CurrentUser` to `combined_upload.py`, `review.py`, `reports.py`, `login.py`, `test_role_access_control.py`, `db.py`, `engineer.py`, `installation/router.py`, `ticket_report.py`, `get_learned_rules`, `FastAPI`, `installation/cache.py`, `pandas`, `print_report.py`, `companies.py`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Should `pm.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.09042553191489362 - nodes in this community are weakly interconnected._
- **Why does `lucide-react` connect `lucide-react` to `pm.ts`, `App.tsx`, `frontend/package.json`, `FocusMode.tsx`, `PmDashboard.tsx`, `InstallationDashboard.tsx`, `dependencies`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `login.py` be split into smaller, more focused modules?**
  _Cohesion score 0.112375533428165 - nodes in this community are weakly interconnected._