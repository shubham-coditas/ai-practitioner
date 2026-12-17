---
name: sdd-design-system
description: Use for any project in this monorepo UI work - new screen, component, layout, or styling. Creates and applies the design system (tokens, components, states, accessibility, responsive rules). Triggers - "design the screen", "build the UI", "style", "component", "layout", /design.
---
# Design system
Paths are relative to the project folder. Source of truth: `design-system/DESIGN-SYSTEM.md` (+ `tokens.css`, `components.css`, `layout.html` once created).

## First time (after REQUIREMENTS.md is approved)
1. Ask the user for brand direction, references, and any logo/colours. If none, propose 2 directions and let them pick.
2. Create tokens (colour, type scale, spacing, radius, shadow, motion) with light/dark if required, and verify text contrast >= 4.5:1.
3. Define core components for this product (derive the list from REQUIREMENTS.md and the module specs): inputs, buttons, cards, lists, navigation, feedback (toast, modal), and loading/empty/error states.
4. Record in DESIGN-SYSTEM.md: usage rules, states (default, hover, focus, disabled, loading, error), and do/don't.
5. **Gate: user approves** the design system before screens are built.

## Every screen
- Use only existing tokens and components; need a new one: add it to the design system first.
- Mobile first; breakpoints per design doc; thumb-reachable primary actions.
- Always design empty, loading, error, offline and no-location-permission states.
- WCAG 2.2 AA: keyboard reachable, visible focus, labels, alt text for images, no colour-only meaning, reduced-motion respected.
- Performance: lazy-load images with fixed aspect ratio, skeletons instead of spinners for lists.
- Each screen is documented in the module `design.md` (from `_templates/module/design.md`) and approved at Gate A before it is coded; spec section 8 only lists the states required.
