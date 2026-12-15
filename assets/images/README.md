# Image Assets

Project images are named by project slug rather than card position, so reordering projects in `index.html` does not break image references.

## Current assets

- `profile.jpeg` — hero/profile portrait
- `about-embedded.jpg` — about-section hardware image
- `og-image.jpg` — 1200×630 social sharing card
- `favicon-16x16.png`, `favicon-32x32.png`, `apple-touch-icon.png` — browser/mobile icons
- `projects/raminox.jpg` — KiCad 3D render for the Raminox case study
- `projects/raminox-pcb/top-layer.jpg` — Raminox top copper capture
- `projects/raminox-pcb/bottom-layer.jpg` — Raminox bottom copper capture
- `projects/raminox-pcb/layer-overlay.jpg` — Raminox combined copper overlay
- `projects/retepulse.jpg` — RetePulse dashboard image
- `projects/8bit-cpu.jpg` — 8-bit CPU project image

Some projects use inline SVG diagram placeholders where no accurate project photograph is available. Prefer an honest diagram over a misleading stock image.

## Guidelines

- Keep project images under roughly 500 KB when practical.
- Use accurate photos/renders of the actual project; do not use generic stock imagery for engineering evidence.
- When adding a missing project image, name it after the project slug and update only that project's `<img>` reference in `index.html`.
