# TomodachiPC

<div align="center">

**A standalone, console-grade desktop launcher & PC recompilation hub for *Tomodachi Life: Living the Dream***

Powered by **[Switch2RECOMP](https://github.com "Switch2RECOMP on GitHub")** and styled after the **PlayStation 5 Home Menu** fused with **Apple iOS 26 Liquid Glass** optical translucency.

`Windows 10 / 11 x64` &bull; `Python 3.8+ (Stdlib Only)` &bull; `PS5 + iOS 26 Liquid Glass` &bull; `MIT License`

</div>

---

## Table of Contents

1. [Overview](#overview)
2. [Key Features](#key-features)
3. [Architecture & How It Works](#architecture--how-it-works)
4. [Project Structure](#project-structure)
5. [System Requirements](#system-requirements)
6. [Installation & Quick Start](#installation--quick-start)
7. [Controls & Navigation](#controls--navigation)
8. [Configuration (`tomodachi_config.json`)](#configuration-tomodachiconfigjson)
9. [Local HTTP API Reference](#local-http-api-reference)
10. [Troubleshooting](#troubleshooting)
11. [Development Roadmap](#development-roadmap)
12. [Credits](#credits)
13. [License](#license)
14. [Disclaimer](#disclaimer)

---

## Overview

**TomodachiPC** provides a full-screen, hardware-accelerated desktop dashboard tailored specifically for compiling and playing *Tomodachi Life: Living the Dream* natively on Windows x64 via **[Switch2RECOMP](https://github.com "Switch2RECOMP on GitHub")**.

Instead of relying on heavy Electron wrappers or external Python GUI toolkits (`tkinter`, `PyQt`), TomodachiPC uses a **zero-dependency Python standard-library micro-server** paired with a **single-file HTML5/CSS3/Canvas frontend** rendered inside a frameless Chromium `--app` window. This keeps idle RAM usage minimal—leaving maximum unified/dedicated memory available for the recompiled game itself, especially on handheld PCs (such as the **Lenovo Legion Go**, **ROG Ally**, and **Steam Deck** running Windows).

---

## Key Features

### Visual & UI Design
- **PlayStation 5 Spatial Dashboard:** Features the iconic top-left horizontal squircle strip (`118×118px` inactive cards smoothly expanding to `144×144px` on focus), inline active card labeling, lower-left Hero Stage card, and lower-right circular utility dock.
- **Apple iOS 26 Liquid Glass Material:** Multi-layered smoked translucency (`backdrop-filter: blur(28px) saturate(185%)`), top curved specular reflection gradients, inner chromatic rim highlights, and dynamic elevation drop shadows.
- **Cosmic Island Atmosphere:** Animated midnight-blue and warm island-sunset light waves layered beneath a 60 FPS HTML5 `<canvas>` particle engine rendering drifting golden and cyan bokeh motes.
- **Synthesized Web Audio Chimes:** Built-in Web Audio API sound generator providing subtle glassy navigation ticks and harmonic launch chords (toggleable in Settings).

### Functional Integration
- **One-Click Switch2RECOMP Auto-Downloader:** Automatically detects if `SwitchRecomp.exe` is missing on first launch and provides a built-in **Download Switch2Recomp** button that fetches and extracts the latest official Windows x64 release straight into your launcher folder.
- **Frameless Native App Window:** Automatically detects Microsoft Edge (`msedge.exe`) or Google Chrome (`chrome.exe`) and launches in `--app` borderless maximized mode—no browser tabs, URL bar, or bookmarks.
- **5-Card Dedicated Quick Strip:**
  1. **Tomodachi Life: Living the Dream** — Launches the compiled `TomodachiLife.exe` directly in its native working directory (or prompts to download/compile if not built yet).
  2. **Select Data Folder** — Invokes a topmost native Windows `FolderBrowserDialog` to locate and validate your legally dumped `exefs` & `romfs` directory.
  3. **Compile / Rebuild** — Launches `SwitchRecomp.exe` directly from the hub (or downloads it automatically if missing).
  4. **Game & Save Folder** — Opens `TomodachiLife_data` / build output in Windows Explorer for quick access to saves, logs, and mods.
  5. **Settings** — Opens an interactive Liquid Glass modal to adjust glass blur intensity (`14px`, `28px`, `42px`), toggle floating particles, switch color tints, enable/disable UI chimes, or update `Switch2RECOMP`.
- **Handheld & Couch Ready:** Full support for mouse, keyboard (`←`, `→`, `Enter`, `Esc`), and XInput/DirectInput controllers via the **HTML5 Gamepad API**.

---

## Architecture & How It Works

```text
┌─────────────────────────┐      HTTP / JSON       ┌───────────────────────────────┐
│   ps5_launcher.html     │ ◄────────────────────► │        hub_server.py          │
│ (Edge / Chrome --app)   │   localhost:<dynamic>  │ (Python ThreadingHTTPServer)  │
└─────────────────────────┘                        └───────────────┬───────────────┘
                                                                   │
                        ┌──────────────────────────────────────────┼────────────────────────┐
                        ▼                                          ▼                        ▼
           ┌─────────────────────────┐                ┌─────────────────────────┐  ┌──────────────────┐
           │  TomodachiLife.exe      │                │   SwitchRecomp.exe      │  │ GitHub Releases  │
           │ (Compiled x64 Runtime)  │                │ (Recompilation Engine)  │  │ Auto-Downloader  │
           └─────────────────────────┘                └─────────────────────────┘  └──────────────────┘
```

1. **`Launch_Tomodachi_Hub.bat`** detects your Python 3 installation (supporting standard Windows `python` / `py` as well as MSYS2 UCRT64 `python3.exe`) and starts `hub_server.py` silently in the background.
2. **`hub_server.py`** auto-creates `tomodachi_config.json` on first run, binds `ThreadingHTTPServer(("localhost", 0), Handler)` to port `0` so Windows chooses an open port automatically, and spawns Edge/Chrome in frameless `--app` mode.
3. All UI actions communicate asynchronously via `/api?cmd=...` endpoints and persist settings back to `tomodachi_config.json`.

---

## Project Structure

```text
TomodachiPC/
├── Launch_Tomodachi_Hub.bat   # One-click silent desktop launcher
├── hub_server.py              # Zero-dependency Python HTTP server & OS bridge
├── ps5_launcher.html          # Standalone PS5 + iOS Liquid Glass frontend
├── .gitignore                 # Excludes compiled binaries, saves & local config
├── LICENSE                    # MIT License
└── README.md                  # Documentation
```

*(Note: `tomodachi_config.json`, `SwitchRecomp.exe`, `TomodachiLife.exe`, and `TomodachiLife_data/` are generated automatically in the folder on first run and compilation.)*

---

## System Requirements

- **Operating System:** Windows 10 (1903+) or Windows 11 (64-bit)
- **Python Runtime:** Python 3.8 or newer (standard library only; works with official Python.org builds or MSYS2 UCRT64 `python3.exe`)
- **WebView Runtime:** Microsoft Edge (pre-installed on Windows 10/11) or Google Chrome
- **Hardware:** DirectX 11/12 or Vulkan-capable GPU (for hardware-accelerated CSS `backdrop-filter` and Switch2RECOMP rendering)
- **Game Data:** Your own legally obtained dump of *Tomodachi Life: Living the Dream* (`exefs` and `romfs`)

---

## Installation & Quick Start

1. **Download TomodachiPC:**
   - Click **Code** -> **Download ZIP** on this repository and extract it anywhere (e.g., `C:\Games\TomodachiPC`), or clone it:
     ```powershell
     git clone https://github.com
     ```
2. **Launch the Hub:**
   - Double-click **`Launch_Tomodachi_Hub.bat`**.
   - *(Optional)* Right-click `Launch_Tomodachi_Hub.bat` -> **Send to** -> **Desktop (create shortcut)** for one-click access.
3. **Install Switch2RECOMP (One-Click):**
   - On first launch, click **Download Switch2Recomp** on the Hero Card—TomodachiPC will automatically download and extract the latest official Windows x64 release into your folder.
4. **Select Dump & Compile:**
   - Select **Select Data Folder** from the top squircle strip and choose your `exefs` & `romfs` game dump folder.
   - Select **Compile / Rebuild** to build `TomodachiLife.exe`.
5. **Play:**
   - Select the **Tomodachi Life: Living the Dream** squircle and click **Play** (or press **Enter** / **A** on your controller).

---

## Controls & Navigation

| Input Method | Control | Action |
| :--- | :--- | :--- |
| **Mouse** | Single Click | Focus squircle card / Toggle setting |
| **Mouse** | Double Click | Immediately execute focused card action |
| **Keyboard** | `←` / `→` (Arrow Keys) | Navigate horizontally across the PS5 strip |
| **Keyboard** | `Enter` | Execute primary Hero CTA (`Play` / `Download` / `Build`) |
| **Keyboard** | `Esc` | Close active Settings modal |
| **Gamepad** | D-Pad Left/Right or Left Stick | Navigate across the PS5 strip |
| **Gamepad** | `A` (Xbox) / `Cross` (PS) | Confirm / Launch selected card |
| **Gamepad** | `B` (Xbox) / `Circle` (PS) | Close Settings modal |

---

## Configuration (`tomodachi_config.json`)

`hub_server.py` automatically creates and updates `tomodachi_config.json` on first run:

```json
{
  "title": "Tomodachi Life: Living the Dream",
  "data_path": "",
  "exe_path": "TomodachiLife.exe",
  "blur": 28,
  "particles": true,
  "sound": true,
  "tint": "island"
}
```

| Key | Type | Description |
| :--- | :--- | :--- |
| `title` | `string` | Display title shown in the Hero Card and inline squircle label |
| `data_path` | `string` | Saved path to your `exefs` & `romfs` game dump directory |
| `exe_path` | `string` | Relative or absolute path to the compiled Windows executable |
| `blur` | `number` | CSS Liquid Glass blur radius in pixels (`14`, `28`, or `42`) |
| `particles` | `boolean` | Enables or disables the `<canvas>` bokeh particle background |
| sound | boolean | Enables or disables Web Audio API UI navigation chimes |
| tint | string | Active glass color theme ("island", "cobalt", or "mint") |

Local HTTP API Reference

hub_server.py exposes lightweight local JSON endpoints on http://localhost:<dynamic_port>/api:

Endpoint	Method	Description
/api?cmd=status	GET	Returns tomodachi_config.json state plus ready and recomp_installed flags
/api?cmd=download_recomp	GET	Downloads and extracts the latest Windows x64 Switch2RECOMP release
/api?cmd=pick_folder	GET	Opens a topmost Windows folder picker and saves data_path
/api?cmd=build	GET	Spawns SwitchRecomp.exe to compile/rebuild the executable
/api?cmd=play	GET	Launches TomodachiLife.exe (falls back to SwitchRecomp.exe)
/api?cmd=open_dir	GET	Opens TomodachiLife_data or root directory in Windows Explorer
/api?cmd=settings&...	GET	Persists blur, particles, sound, and tint preferences
/api?cmd=quit	GET	Gracefully terminates the Python background server


Troubleshooting

• Window flashes and closes immediately:
	• Verify Python 3 is installed (python --version in PowerShell) or available at C:\msys64\ucrt64\bin\python3.exe.
	• Run python hub_server.py directly in PowerShell to inspect any console output.
• Browser opens with tabs instead of a frameless window:
	• Ensure Microsoft Edge or Google Chrome is installed so --app mode can be invoked.
• Auto-downloader opens GitHub in the browser instead of downloading automatically:
	• If GitHub's API rate-limits your IP temporarily, download Switch2Recomp-*-windows-x64.zip from the opened Releases page and extract its contents into your TomodachiPC folder.

Development Roadmap


v1.0 — Core Foundation (Current)

• Zero-dependency Python ThreadingHTTPServer with dynamic ephemeral port binding
• Auto-creation of tomodachi_config.json on clean first-time launches
• Built-in one-click Download Switch2Recomp GitHub release installer
• PS5 top-left squircle navigation strip & lower-left Hero Stage layout
• Apple iOS 26 Liquid Glass multi-layered specular CSS styling
• Mouse, Keyboard, and HTML5 Gamepad API navigation

v1.1 — Visual & Media Polish (Planned)

• Custom Cover Art & Icon Extractor: Automatically load custom .png/.jpg banner art and Mii/island icons onto the Hero Card and active squircle.
• Optical SVG Edge Refraction: Add an inline SVG feDisplacementMap chromatic dispersion shader to bend background particles along glass card edges.
• Dynamic Background Music: Optional toggleable island-themed ambient background track with automatic fade-out when launching the game.

v1.2 — Save & Mod Management (Planned)

• One-Click Save Backup & Restore: Archive TomodachiLife_data save slots into timestamped .zip backups directly from the Utility Dock.
• Mod & Patch Toggle Manager: Enable/disable romfs mod folders cleanly before launching TomodachiLife.exe.
• Graphics & Resolution Preset Editor: In-launcher UI sliders to edit TomodachiLife.ini settings (resolution scale, VSync, FPS cap, window mode) without manually editing .ini files.

v2.0 — Native Integration (Future)

• Live Compilation Progress Bar: Stream SwitchRecomp build logs directly into a Liquid Glass progress overlay inside the launcher.
• Playtime & Achievement Tracker: Track total hours played and last-launched timestamps in tomodachi_config.json.

Credits

• Switch2RECOMP: Static recompilation toolchain and Windows x64 runtime powering the native execution layer.
• UI & Design Language: Spatial dashboard layout inspired by Sony PlayStation 5; translucent glass refraction and specular lighting inspired by Apple iOS 26 Liquid Glass.
• Nintendo: Original creators and copyright holders of Tomodachi Life: Living the Dream.

License

The TomodachiPC launcher files (Launch_Tomodachi_Hub.bat, hub_server.py, and ps5_launcher.html) are licensed under the MIT License — see the LICENSE file for details.
(Upstream Switch2RECOMP binaries and source files downloaded via the hub remain governed by their respective upstream licenses.)

Disclaimer

TomodachiPC is an independent, fan-made desktop launcher and frontend wrapper. It contains no copyrighted game code, ROMs, firmware, decryption keys, or proprietary Nintendo/Sony assets. Users must supply their own legally obtained copy of the game dumped from hardware they own.
