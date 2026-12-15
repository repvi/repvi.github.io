# Alejandro Ramirez — Hardware Engineering Portfolio

Professional portfolio for Alejandro Ramirez's hardware engineering and embedded systems work: custom PCB design, STM32/ESP32 firmware, hardware-in-the-loop testing, validation automation, and computer architecture projects.

**Live site:** [https://repvi.github.io](https://repvi.github.io)

## Local Development

This is a static HTML/CSS/JavaScript site with no dependency installation step.

```bash
python3 -m http.server 4173
```

Open `http://127.0.0.1:4173/`.

## Verification

Static integrity checks require only Python's standard library:

```bash
python3 -m unittest discover -s tests -v
```

They check local asset references, anchors, metadata, semantic structure, keyboard-navigation markup, form labels, and external-link isolation.

## Project Structure

```text
repvi.github.io/
├── index.html                    # Main portfolio page
├── style.css                     # Main stylesheet and design tokens
├── responsive.css                # Responsive layout rules
├── script.js                     # Navigation, contact, and interaction behavior
├── tests/                        # Static integrity regression tests
├── projects/                     # Project detail pages
│   ├── raminox.html
│   ├── stm32-oscilloscope.html
│   ├── rtix.html
│   ├── 8bit-cpu.html
│   ├── fpr.html
│   ├── iot-automation.html       # RetePulse detail page
│   ├── espbridge.html            # MicroUSC detail page
│   └── project-page.css          # Shared detail-page styles
└── assets/
    ├── resume/
    │   └── Alejandro_Ramirez_Resume.pdf
    └── images/
        └── projects/             # Project images named by project slug
```

## Project Content

Featured projects currently include:

- Raminox — custom ESP32-S3 handheld hardware/firmware platform
- STM32H755 digital oscilloscope
- RTIX custom ARM Cortex-M RTOS kernel
- 8-Bit CPU in Verilog
- FPR peer networking for ESP32
- RetePulse ESP32 monitoring and OTA prototype
- MicroUSC fixed-width UART control framework

Each project card links to a detail page in `projects/`. Public-source projects link to their repositories; private projects are presented without broken public repository links.

## Images

Project images live in `assets/images/projects/` and are named by project slug, not display order. See `AGENTS.md` for the current image table and conventions.

## Resume

The downloadable resume is `assets/resume/Alejandro_Ramirez_Resume.pdf`. Replace that file when updating the resume; keep the filename stable so existing links continue to work.
