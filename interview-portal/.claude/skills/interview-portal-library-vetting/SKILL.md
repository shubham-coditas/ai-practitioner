---
name: interview-portal-library-vetting
description: Use BEFORE adding, upgrading or replacing any third-party dependency (npm, pip, or other) in the Interview Portal, and whenever choosing a library for a feature (charts, QR, calendar, forms, tables, PDF, queue, auth, etc.). Enforces popularity, maintenance, license, compatibility and security checks using live data, and records the decision. Triggers - install a package, "which library", add dependency, npm install, pip install, evaluate a library.
---

# Library Vetting

Policy and the approved list live in `design-system/LIBRARIES.md`. Read it first. Never rely on memory for stars, versions or maintenance status; query live data.

## Procedure
1. **Do we need a library?** Check the platform first (HTML/CSS, native `<dialog>`, `Intl`, `fetch`, `URL`, `crypto`) and the approved list. If an approved library already covers it, use that.
2. **Find candidates.** Search for the most widely used options (web search for "<need> library <framework> <year>", npm/PyPI search). Shortlist 2–3.
3. **Measure each candidate with live data** (replace placeholders):
   ```
   gh api repos/<owner>/<repo> --jq '[.full_name,.stargazers_count,.pushed_at,.archived,.license.spdx_id]'
   npm view <pkg> version time.modified license peerDependencies dependencies
   curl -s https://api.npmjs.org/downloads/point/last-week/<pkg>
   ```
   Also check: TypeScript types included, peer dependency range covers our React/Vite/Node versions, open security advisories, number of maintainers, bundle size impact (tree-shaking).
4. **Apply the bar (all must pass):**
   - ≥ 5,000 GitHub stars and ≥ 500,000 weekly downloads
   - latest release ≤ 12 months old, not archived, active commits
   - license MIT / Apache-2.0 / ISC / BSD only
   - compatible with our stack versions (no forced overrides)
   - `npm audit` clean of high/critical after install in a scratch check; no unexplained postinstall scripts
   - a real need the platform or approved libs cannot meet
   Only exception: mature, feature-complete package with ≥ 10M weekly downloads and no open security issues (document the reason).
5. **Choose or reject.** If none pass, do not lower the bar: build the small piece in-house, or stop and ask the user. Never pick a niche, low-star or abandoned package "just for this one thing".
6. **Record it.** Add a row to the approved list or rejected list in `design-system/LIBRARIES.md` and append to the decision log with date and evidence.
7. **Install minimally.** Exact version, no extra plugins, no UI kits that bring their own theme (Material UI, Ant Design, Bootstrap) because they fight the design tokens.
8. **Report** to the user: the library, the numbers you measured, alternatives rejected and why.

## Never
- Add a package from an AI suggestion without running step 3.
- Add copy-pasted CDN scripts to pages (self-host through the build) except the brand fonts and logo already in `layout.html`.
- Use packages with GPL/AGPL/unknown licences, or forks/typosquats (check the exact package name and publisher).
- Add two libraries for the same job (one date library, one chart library, one form library, one validation library).
- Upgrade across a major version without reading the changelog and running the test suite.

## Quick decision table
| Situation | Action |
|---|---|
| Modal, toast, tooltip, icons needed | Use design-system components or native elements |
| Table, form, validation, query, router | Use the approved TanStack/RHF/Zod/React Router set |
| QR scan / generate | `html5-qrcode` / `qrcode` (see exception) |
| Anything not on the list | Run the procedure and log the result |
