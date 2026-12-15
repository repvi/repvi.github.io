# Portfolio Site — Project Conventions

## Image Naming Convention

All project images live in `assets/images/projects/` and are named after the
project slug — **not** by position/order. This way, reordering project cards
in `index.html` never breaks image references.

### Expected files

| Project          | Image path                                       | Status      |
| ---------------- | ------------------------------------------------ | ----------- |
| 8-Bit CPU        | `assets/images/projects/8bit-cpu.jpg`            | ✅ present   |
| RTIX RTOS        | `assets/images/projects/rtix.jpg`                | ⚠️ missing (diagram placeholder shown) |
| FPR              | `assets/images/projects/fpr.jpg`                 | ✅ present   |
| Raminox          | `assets/images/projects/raminox.jpg`             | ✅ present   |
| Raminox PCB top  | `assets/images/projects/raminox-pcb/top-layer.jpg` | ✅ present   |
| Raminox PCB bottom | `assets/images/projects/raminox-pcb/bottom-layer.jpg` | ✅ present   |
| Raminox PCB overlay | `assets/images/projects/raminox-pcb/layer-overlay.jpg` | ✅ present   |
| MicroUSC         | `assets/images/projects/microusc.jpg`            | ⚠️ missing (diagram placeholder shown) |
| RetePulse / IoT  | `assets/images/projects/retepulse.jpg`           | ✅ present   |

### Other site images

| Purpose            | Path                                  |
| ------------------ | ------------------------------------- |
| Hero / profile     | `assets/images/profile.jpeg`          |
| About section      | `assets/images/about-embedded.jpg`    |
| OG / social card   | `assets/images/og-image.jpg`          |
| Favicons           | `assets/images/favicon-*.png`         |

### To add a missing image

1. Drop the file into `assets/images/projects/` using the exact name in the
   table above (e.g. `rtix.jpg`).
2. In `index.html`, replace the `<div class="image-placeholder">…</div>`
   block for that project card with:
   ```html
   <img src="./assets/images/projects/<slug>.jpg" alt="<descriptive alt>">
   ```
3. No CSS or JS changes needed — the `.project-image` container handles both
   `<img>` and `.image-placeholder` children.

### To reorder / rename a project

Image filenames are tied to the **project**, not the card position. You can
freely reorder `.project-card` blocks in `index.html` without touching image
paths. If you rename a project, rename its image file to match the new slug
and update the single `<img src>` reference.

## Project Page Files

Each project has a detail page in `projects/`:

| Project      | Detail page                  | GitHub repo                                      |
| ------------ | ---------------------------- | ------------------------------------------------ |
| 8-Bit CPU    | `projects/8bit-cpu.html`     | https://github.com/repvi/8-Bit-CPU               |
| RTIX         | `projects/rtix.html`         | https://github.com/repvi/RTIX                    |
| FPR          | `projects/fpr.html`          | https://github.com/repvi/fpr                     |
| Raminox      | `projects/raminox.html`      | (proprietary)                                    |
| MicroUSC     | `projects/espbridge.html`    | https://github.com/repvi/MicroUSC                |
| RetePulse    | `projects/iot-automation.html` | https://github.com/repvi/RetePulse / RetePulse-Connect |
| STM32 Oscilloscope | `projects/stm32-oscilloscope.html` | https://github.com/repvi/STM32H755ZIx-Oscilloscope |

> Note: `espbridge.html` is the historical filename for the MicroUSC/UART
> protocol page. Renaming it would require updating the link in `index.html`.
