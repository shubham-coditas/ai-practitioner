# Interview Portal Design System

Files: [tokens.css](tokens.css) (variables and base) · [components.css](components.css) (components) · [layout.html](layout.html) (reference shell and live pattern gallery) · [LIBRARIES.md](LIBRARIES.md) (approved dependencies).
Open `layout.html` in a browser to see every pattern. Every screen in every module starts from it.

Built on the Coditas web brand (violet `#9900E6`, turquoise `#11CAE6`, red `#FF174F`, purple `#5B0FFE`; Urbanist headings, Inter body). Items marked **[Ext]** extend the brand guide for dense app screens and are my proposals.

## 1. Principles
1. **Operational first.** Gatekeepers and Schedulers work under time pressure on drive day. Clarity and speed beat decoration.
2. **State is never colour alone.** Every status shows text plus a shape (dot, hollow dot, square). Verdicts also carry an icon.
3. **Permission-driven.** The UI hides what a role cannot do, but the API is the real control. Never rely on hiding.
4. **Mobile and offline aware.** Gate, panel and candidate screens work at 360 px, with 44 px touch targets, and show offline state.
5. **Tokens only.** No hex values, pixel spacing or font stacks outside `tokens.css`.

## 2. Tokens (summary)
| Group | Tokens |
|---|---|
| Brand | `--coditas-violet/turquoise/red/purple/text/grey-1/2/3` |
| Roles | `--color-primary`, `-primary-hover`, `-primary-subtle`, `--color-bg`, `-surface`, `-border`, `-text`, `-text-muted` |
| Status | `--color-{success,warning,danger,info,neutral,accent}` plus `-bg` and `-text` |
| Type | `--font-heading`, `--font-body`, `--text-xs…4xl` |
| Space | `--space-1…16` (4 px base) |
| Shape | `--radius-sm/md/lg/full`, `--shadow-sm/md/lg` |
| Layout | `--sidebar-width`, `--topbar-height`, `--touch-target` |

**Contrast rules (measured on white).** Violet 6.0:1 and grey-1 5.1:1 are safe for text. **Turquoise (2.0:1) is for fills and icons only, never text.** Red (3.8:1) is for large text and UI shapes; use `--color-danger-text` (#C9103F, 5.8:1) for small error text. Status text colours are pre-checked against their tinted backgrounds.

**Gradients** (`--gradient-brand`) are for hero banners, primary CTAs and empty-state accents only, never behind body text.

## 3. Typography **[Ext]**
The brand scale (H1 72 px) is for marketing. App scale: page title `--text-3xl` (28, Urbanist 700), section `--text-2xl` (24), card title `--text-lg/xl`, body `--text-md` (16), tables and controls `--text-sm` (14), captions `--text-xs` (12). Big numbers `--text-4xl` Urbanist 800. Below 768 px headings step down one size. Times and IDs use `.mono`.

## 4. Layout
- Shell: persistent 260 px dark sidebar (≥1024 px), drawer below. Sticky 64 px topbar (search, role-aware notifications bell, user menu). Content max 1440 px with 24 px padding.
- One `<h1>` per page, set in the page header with subtitle and right-aligned actions. Breadcrumbs above it.
- Landing page per role as defined in module 15. Navigation items are driven by the permission list from `GET /me` (`data-perm` in the reference shell).
- Grids: `grid--stats` (KPI tiles), `grid--2`, `form-grid` (auto-fit 240 px columns). No fixed pixel widths on content.

## 5. Components (all in components.css, shown in layout.html)
Buttons (`primary`, `secondary`, `ghost`, `danger`, `cta`, `icon`, loading via `aria-busy`), form fields (label, hint, inline error, required marker), card, stat tile, table with toolbar and pagination, chips, alert, toast, native `<dialog>`, menu, tabs, avatar, breadcrumbs, empty state, skeleton, offline banner, check-in verdict, cabin tile.

**Never build:** custom modal, toast, tooltip or icon systems when these exist. If a component is missing, add it to `components.css` and `layout.html` first, then use it.

## 6. Status vocabulary (one place, reuse everywhere)
**Interview**
| Status | Chip | Label |
|---|---|---|
| scheduled | `chip--ring chip--info` | Scheduled |
| candidate_checked_in | `chip--success` | Checked in |
| in_progress | `chip--accent` | In progress |
| completed | `chip--neutral` | Completed |
| feedback_pending | `chip--ring chip--warning` | Feedback pending |
| feedback_done | `chip--info` | Feedback done |
| decided | `chip--success chip--square` | Decided |
| cancelled / rescheduled | `chip--neutral chip--square` | Cancelled / Rescheduled |
| discarded_late / no_show | `chip--danger chip--square` | Discarded (late) / No-show |
| panel_unavailable | `chip--warning chip--square` | Panel unavailable |

**Candidate pipeline:** applied (neutral ring), scheduled (info ring), checked_in (success), in_interview (accent), completed (neutral), selected (success square), rejected (danger square), on_hold (warning), discarded/no_show (danger square).
**Cabin:** free (success), occupied (accent), overrunning (warning, with +minutes), upcoming (info ring), blocked/maintenance (danger square). Tile top border uses the same colour.
**Check-in verdict (`.verdict`):** OK/Early (success, check icon), Late (warning, clock, shows minutes), Blocked (danger, alert, "Discarded: contact the Scheduler"). Large text, readable at arm's length.
**Feedback:** pending (warning ring), draft (neutral ring), submitted (success), waived (neutral square).
**AI content:** always a visible "AI-generated" chip (`chip--accent`) and "Edited by X" when edited.

## 7. Page templates
- **List:** page header → filter toolbar → table (sortable headers, row actions right, pagination) → empty state. Filters live in the URL.
- **Detail:** page header with status chip and primary action → tabs → cards. Timeline as an ordered list.
- **Form:** card, `form-grid`, actions bottom right (primary last). Validate on submit, show inline errors, focus the first invalid field, set `aria-invalid`.
- **Dashboard:** alerts first, KPI tiles, then lists; live data shows "Updated hh:mm · Live".
- **Console (Gate, panel interview control):** one primary task per screen, large verdict, big tap targets, offline banner and queue count always visible.
- **Public (candidate link pages):** no sidebar, single column, brand logo top, mobile first.

## 8. Behaviour rules
- **Destructive or overriding actions** (cancel, discard override, deactivate, waive) use a dialog with a required reason when the spec demands it. The primary button names the action ("Reopen interview"), not "OK".
- **Loading:** skeletons for page data, `aria-busy` on buttons. **Empty:** icon, one-line explanation, one action. **Error:** say what failed and what to do; show `request_id` for 500s.
- **Time:** show in the user's timezone with abbreviation for cross-timezone views; relative time ("in 11 min") only alongside the absolute time. Use `<time datetime>`.
- **Numbers:** tabular figures for tables where possible; percentages with one decimal.
- **Permissions:** an action the user may never do is hidden; an action blocked by state is disabled with the reason in text (`aria-describedby`).
- **Toasts** confirm success and are not the only record of an error. Errors that need action stay inline.
- **Voice:** plain, short, active ("Interview rescheduled. Panel notified."). No jargon, no exclamation marks.
- **PII:** masked values show `••••` plus last 4 digits; unmasking needs permission and is audited.

## 9. Accessibility (WCAG 2.1 AA, required)
Skip link, landmarks (`header`, `nav`, `main`, `aside`), logical heading order, visible `:focus-visible` ring, full keyboard operation, dialogs trap focus (native `<dialog>`), `aria-live` for toasts and banners, labels on every control, table `caption` and `scope`, no information by colour alone, touch targets ≥ 44 px on touch viewports, `prefers-reduced-motion` honoured, content reflows at 360 px and 200% zoom.

## 10. Responsive
Breakpoints: 640, 768, 1024, 1280. Below 1024 the sidebar becomes a drawer. Tables scroll horizontally inside `.table-wrap`; on phones, high-use lists (arrivals, my schedule) switch to stacked cards.

## 11. Definition of done for any UI change
- [ ] Started from `layout.html`; only `tokens.css` variables and `components.css` classes used (no inline colours, no new fonts).
- [ ] Every status uses the vocabulary in section 6.
- [ ] Loading, empty, error and offline states exist.
- [ ] Keyboard-only and screen-reader pass; 360 px and 1280 px screenshots checked.
- [ ] Permission-driven visibility and disabled-with-reason behaviour matches the module spec.
- [ ] Any new dependency passed the vetting in [LIBRARIES.md](LIBRARIES.md).
- [ ] New pattern added to `components.css` and `layout.html`.
