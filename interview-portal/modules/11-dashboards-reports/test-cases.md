# 11 Dashboards & Reports: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## Dashboard
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| DSH-001 | Tiles match data | Mixed statuses | Open /dashboard | Tile counts equal list counts for same filter | F | P0 |
| DSH-002 | Live update on check-in | Dashboard open | Gatekeeper checks in a candidate | Tile and list update ≤ 5 s without refresh | F | P0 |
| DSH-003 | SSE reconnect | Drop network 30 s | Restore | Reconnects with backoff; state resyncs | E | P1 |
| DSH-004 | Role-specific content | One user per role | Open home | Scheduler ops view; Gatekeeper arrivals; Cabin Manager board; HM pending decisions; Panel schedule and pending feedback | F | P0 |
| DSH-005 | Drive selector | Several drives | Switch | Data scoped to drive | F | P1 |
| DSH-006 | Waiting candidates | Candidate arrived 12 min ago | View | Listed with wait time | F | P1 |
| DSH-007 | Late panel list | Panelist late | View | Shown with minutes | F | P1 |
| DSH-008 | Upcoming discard deadlines | Interview start in 5 min, candidate absent | View | Listed with countdown | F | P0 |
| DSH-009 | Cabin occupancy | Some in use | View | Percentage and states correct | F | P1 |
| DSH-010 | Empty day | No interviews | Open | Empty state, no errors | E | P2 |
| DSH-011 | Scope enforcement | Scheduler assigned D1 | Request D2 | 403 `FORBIDDEN_SCOPE` | S | P0 |
| DSH-012 | Event ordering/late events | Out-of-order events | Observe | Final state correct | E | P1 |

## Reports (definitions)
| ID | Title | Data | Expected | Type | Pri |
|---|---|---|---|---|---|
| RPT-001 | Discard rate | 100 scheduled (10 cancelled, 8 discarded) | 8 ÷ 90 = 8.9% (cancelled excluded) | F | P0 |
| RPT-002 | No-show rate | 90 scheduled, 5 no-shows | 5.6% | F | P0 |
| RPT-003 | Time-to-hire | Applications with select decisions | Median and p90 from created → final select; excludes rejected | F | P0 |
| RPT-004 | Panel load | Panelists with interviews | Interviews and hours per panelist/day correct | F | P1 |
| RPT-005 | Cabin utilisation | Booked in-use minutes | In-use ÷ available within working hours | F | P1 |
| RPT-006 | Average delay | Started interviews | actual − scheduled; excludes not started | F | P1 |
| RPT-007 | Feedback turnaround | Submitted feedback | submitted − end | F | P1 |
| RPT-008 | Drive funnel | Candidates through stages | Stage counts consistent and monotonic | F | P1 |
| RPT-009 | Late panel report | Late panelists | Count and minutes correct | F | P2 |
| RPT-010 | Reconciliation | Any report | Totals equal drill-down list for same filters | F | P0 |

## Filters and scope
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| RPT-020 | Filters combine | Drive+job+round+date | Correct subset | F | P0 |
| RPT-021 | Range limit | 400-day range | 422 `RANGE_TOO_LARGE` | N | P1 |
| RPT-022 | Default range | No dates | Last 30 days | F | P2 |
| RPT-023 | Timezone day boundaries | Interview 23:30 org tz | Counted on correct day for user tz | E | P1 |
| RPT-024 | HM sees own jobs only | HM of J1 | Report excludes J2 | S | P0 |
| RPT-025 | Panel sees personal stats only | Panel | Cannot open org reports | S | P0 |
| RPT-026 | Admin sees all | Admin | All data | F | P1 |

## Export
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| RPT-030 | CSV export | Export report | File with same rows/filters; correct headers | F | P0 |
| RPT-031 | Large export async | 200k rows | Async job; notified `export.ready`; link expires 24 h | F | P1 |
| RPT-032 | PII masking | Role without `candidate.pii.read` | Export | Contacts masked | S | P0 |
| RPT-033 | Export permission | User with `report.view` only | Export | 403 | S | P0 |
| RPT-034 | Export audited | Export | Audit row with filters | F | P1 |
| RPT-035 | CSV injection | Name starts with `=` | Export | Escaped | S | P1 |
| RPT-036 | Not ready | Poll before done | 409 `EXPORT_NOT_READY` | N | P2 |
| RPT-037 | Signed URL expiry | After 24 h | 403/410 | S | P1 |

## Non-functional
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| DSH-040 | Report performance | 100k interviews | p95 < 3 s | NF | P1 |
| DSH-041 | Dashboard under drive-day load | 500 candidates, 100 viewers | Updates ≤ 5 s, server stable | NF | P1 |
| DSH-042 | Nightly rebuild | Compare read model vs source | Zero drift | E | P1 |
| DSH-043 | Accessibility of charts | Screen reader | Data table alternative available; not colour-only | NF | P1 |
| DSH-044 | Metric definition tooltips | Hover | Definition shown | F | P2 |
