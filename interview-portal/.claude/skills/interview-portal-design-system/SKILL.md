---
name: interview-portal-design-system
description: Use for ANY UI work in the Interview Portal (new page, component, form, table, dashboard, mobile/gate screen, restyle, or review of UI code). Forces the work to start from design-system/layout.html and use only the project tokens, components, status vocabulary and accessibility rules. Triggers - build a page/screen/view, add a component, style something, create UI for a module, make it responsive, review frontend code.
---

# Interview Portal Design System

All UI in this project follows one system. Do not invent styles.

## Source files (read before writing UI)
- `design-system/layout.html` — reference shell and pattern gallery. **Every page starts from it.** Keep the skip link, sidebar, topbar, toast region and dialog host; replace only the block between `PAGE CONTENT START` and `PAGE CONTENT END`.
- `design-system/tokens.css` — the only place for colours, fonts, spacing, radius, shadow, z-index.
- `design-system/components.css` — the only place for component styles (BEM-style names).
- `design-system/DESIGN-SYSTEM.md` — rules, status vocabulary, page templates, checklist.
- `design-system/LIBRARIES.md` — approved dependencies. See the `interview-portal-library-vetting` skill before adding any.
- The module's `spec.md` (screens, permissions) in `modules/<nn>-<name>/`. `PAGES.md` lists routes and roles.

## Procedure
1. **Identify the page type** (list, detail, form, dashboard, console, public candidate page) and read its template in DESIGN-SYSTEM.md section 7.
2. **Read the module spec** for the screen's fields, actions, permissions, states and error codes. Do not invent behaviour the spec does not state; flag gaps.
3. **Compose from existing components.** If something is missing, add it to `components.css` using tokens, add an example to `layout.html`, then use it. Never add one-off CSS in a page.
4. **Apply the status vocabulary** (DESIGN-SYSTEM.md section 6) for interview, candidate, cabin, feedback and verdict states. Same state, same chip, everywhere.
5. **Wire permissions:** navigation and actions come from the permission list of `GET /me`. Hide what a role can never do; for state-blocked actions show disabled plus the reason in text. The API enforces; the UI never is the control.
6. **Cover all states:** loading (skeleton), empty (icon, sentence, action), error (what failed, what to do, `request_id` for 500), offline (banner, queue count on gate/panel screens), success (toast).
7. **Verify** with the checklist below. Check 360 px and 1280 px.

## Hard rules
- No hex/rgb values, no raw font stacks, no pixel spacing outside `tokens.css`. Use `var(--…)`.
- Turquoise `#11CAE6` is never text colour (2.0:1). Small error text uses `--color-danger-text`. Gradients never sit behind body text.
- Colour is never the only signal: chips carry text plus a dot/ring/square; verdicts carry an icon.
- Fonts: Urbanist for headings, Inter for body (Coditas brand). Do not add other fonts.
- One `<h1>` per page; labelled landmarks; every input has a visible `<label>`; tables have `<caption>` and `scope`.
- Use native `<dialog>`, `<details>`, `<time>`, `Intl` before reaching for a library. Icons: the inline sprite, or `lucide-react` if on React.
- Do not add a UI kit (Material UI, Ant Design, Bootstrap, etc.). Do not add any dependency without vetting.
- Destructive/override actions open a dialog; required reasons are enforced client and server side; the primary button names the action.
- Times shown in the user's timezone via `<time datetime>`; PII masked unless the role has `candidate.pii.read`.
- Touch targets ≥ 44 px on touch viewports; honour `prefers-reduced-motion`.

## Checklist before finishing
- [ ] Based on `layout.html`; only tokens and component classes used
- [ ] Status chips match the vocabulary
- [ ] Loading, empty, error, offline states present
- [ ] Keyboard-only walkthrough and heading/landmark order ok; focus visible
- [ ] 360 px layout has no horizontal scroll (except tables inside `.table-wrap`)
- [ ] Permissions and disabled-with-reason behaviour match the spec
- [ ] No new dependency, or it passed vetting and is logged in `LIBRARIES.md`
- [ ] New pattern (if any) added to `components.css` and `layout.html`

If the task conflicts with these rules (for example a requested library fails vetting), say so, propose the compliant alternative, and ask before deviating.
