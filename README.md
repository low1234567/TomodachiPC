# TomodachiPC

<div align="center">

**A standalone, console-grade desktop launcher & PC recompilation hub for *Tomodachi Life: Living the Dream***

Built on top of **[Switch2Recomp](https://github.com "Switch2Recomp on GitHub")** and engineered with a **PlayStation 5 Home Menu** spatial layout fused with **Apple iOS 26 Liquid Glass** optical translucency.

![Platform](https://badgen.net)
![Python](https://badgen.net)
![UI Style](https://badgen.net)
![License](https://badgen.net)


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

**TomodachiPC** replaces the default command-line/minimal launcher workflow with a full-screen, hardware-accelerated desktop dashboard tailored specifically for running *Tomodachi Life: Living the Dream* natively on Windows x64 via **Switch2Recomp**.

Instead of relying on heavy Electron bundles or external Python GUI toolkits (`tkinter`, `PyQt`), TomodachiPC uses a **zero-dependency Python standard-library micro-server** paired with a **single-file HTML5/CSS3/Canvas frontend** rendered inside a frameless Chromium `--app` window. This keeps idle RAM usage minimal—leaving maximum unified/dedicated memory available for the recompiled game itself, especially on handheld PCs (such as the **Lenovo Legion Go**, **ROG Ally**, and **Steam Deck** running Windows).

---

## Key Features

### Visual & UI Design
- **PlayStation 5 Spatial Dashboard:** Features the iconic top-left horizontal squircle strip (`118×118px` inactive cards smoothly expanding to `144×144px` on focus), inline active card labeling, lower-left Hero Stage card, and lower-right circular utility dock.
- **Apple iOS 26 Liquid Glass Material:** Multi-layered smoked translucency (`backdrop-filter: blur(28px) saturate(185%)`), top curved specular reflection gradients, inner chromatic rim highlights, and dynamic elevation drop shadows.
- **Cosmic Island Atmosphere:** Animated midnight-blue and warm island-sunset light waves layered beneath a 60 FPS HTML5 `<canvas>` particle engine rendering drifting golden and cyan bokeh motes.
- **Synthesized Web Audio Chimes:** Built-in Web Audio API sound generator providing subtle glassy navigation ticks and harmonic launch chords (toggleable in Settings).

### Functional Integration
- **Frameless Native App Window:** Automatically detects Microsoft Edge (`msedge.exe`) or Google Chrome (`chrome.exe`) and launches in `--app` borderless maximized mode—no browser tabs, URL bar, or bookmarks.
- **5-Card Dedicated Quick Strip:**
  1. **Tomodachi Life: Living the Dream** — Launches the compiled `TomodachiLife.exe` directly in its native working directory (or falls back to `SwitchRecomp.exe` if unbuilt).
  2. **Select Data Folder** — Invokes a topmost native Windows `FolderBrowserDialog` to locate and validate your legally dumped `exefs` & `romfs` directory.
  3. **Compile / Rebuild** — Launches `SwitchRecomp.exe` directly from the hub to compile or update the Windows executable.
  4. **Game & Save Folder** — Opens `TomodachiLife_data` / build output in Windows Explorer for quick access to saves, logs, and mods.
  5. **Settings** — Opens an interactive Liquid Glass modal to adjust glass blur intensity (`14px` Crystal Clear, `28px` Standard, `42px` Ultra Frosted), toggle floating particles, switch color tints, and enable/disable UI chimes.
- **Handheld & Couch Ready:** Full support for mouse, keyboard (`←`, `→`, `Enter`, `Esc`), and XInput/DirectInput controllers via the **HTML5 Gamepad API**.

---

## Architecture & How It Works

```text
┌─────────────────────────┐      HTTP / JSON       ┌───────────────────────────────┐
│   ps5_launcher.html     │ ◄────────────────────► │        hub_server.py          │
│ (Edge / Chrome --app)   │   localhost:<dynamic>  │ (Python ThreadingHTTPServer)  │
└─────────────────────────┘                        └───────────────┬───────────────┘
                                                                   │
                                   ┌───────────────────────────────┼───────────────────────┐
                                   ▼                               ▼                       ▼
                      ┌─────────────────────────┐     ┌─────────────────────────┐   ┌─────────────┐
                      │  TomodachiLife.exe      │     │   SwitchRecomp.exe      │   │ PowerShell  │
                      │ (Compiled x64 Runtime)  │     │ (Recompilation Engine)  │   │ Folder Pick │
                      └─────────────────────────┘     └─────────────────────────┘   └─────────────┘
```

1. **`Launch_Tomodachi_Hub.bat`** sets the runtime `PATH` (supporting both standard Windows Python and MSYS2 UCRT64 `python3.exe`) and starts `hub_server.py` silently in the background.
2. **`hub_server.py`** binds `ThreadingHTTPServer(("localhost", 0), Handler)` to port `0` so Windows automatically assigns an available ephemeral port with zero port-collision errors.
3. The server scans the directory for `TomodachiLife.exe`, loads `tomodachi_config.json`, and spawns Edge/Chrome in `--app` mode pointed at `http://localhost:<port>/ps5_launcher.html`.
4. All UI actions communicate asynchronously via `/api?cmd=...` endpoints and persist settings back to `tomodachi_config.json`.

---

## Project Structure

```text
TomodachiPC/
├── Launch_Tomodachi_Hub.bat   # One-click silent desktop launcher
├── hub_server.py              # Zero-dependency Python HTTP server & OS bridge
├── ps5_launcher.html          # Standalone PS5 + iOS Liquid Glass frontend
├── tomodachi_config.json      # Auto-generated persistent paths & UI settings
├── SwitchRecomp.exe           # Recompilation backend & runtime
├── TomodachiLife.exe          # Compiled game executable (generated after build)
├── TomodachiLife.ini          # Runtime configuration for the recompiled game
├── TomodachiLife_data/        # Extracted assets, saves & mod files
└── README.md                  # Documentation
```

---

## System Requirements

- **Operating System:** Windows 10 (1903+) or Windows 11 (64-bit)
- **Python Runtime:** Python 3.8 or newer (standard library only; compatible with official Python.org builds or MSYS2 UCRT64 `python3.exe`)
- **WebView Runtime:** Microsoft Edge (pre-installed on Windows 10/11) or Google Chrome
- **Hardware:** DirectX 11/12 or Vulkan-capable GPU (for hardware-accelerated CSS `backdrop-filter` and Switch2Recomp rendering)
- **Game Data:** Your own legally obtained dump of *Tomodachi Life: Living the Dream* (`exefs` and `romfs`)

---

## Installation & Quick Start

1. **Download or Clone** the repository into your `Switch2Recomp` directory:
   ```powershell
   git clone https://github.com
   ```
2. **Copy the Launcher Files** (`Launch_Tomodachi_Hub.bat`, `hub_server.py`, and `ps5_launcher.html`) into the same root folder as `SwitchRecomp.exe` (if not already placed there).
3. **Launch the Hub:**
   - Double-click **`Launch_Tomodachi_Hub.bat`**.
   - *(Optional)* Right-click `Launch_Tomodachi_Hub.bat` -> **Send to** -> **Desktop (create shortcut)** for one-click access.
4. **First-Time Setup:**
   - If `TomodachiLife.exe` is not yet compiled, select **Select Data Folder** from the top squircle strip and choose your game dump directory.
   - Select **Compile / Rebuild** to run `SwitchRecomp.exe` and generate `TomodachiLife.exe`.
5. **Play:**
   - Select the **Tomodachi Life: Living the Dream** squircle and click **Play** (or press **Enter** / **A** on your controller).

---

## Controls & Navigation

| Input Method | Control | Action |
| :--- | :--- | :--- |
| **Mouse** | Single Click | Focus squircle card / Toggle setting |
| **Mouse** | Double Click | Immediately execute focused card action |
| **Keyboard** | `←` / `→` (Arrow Keys) | Navigate horizontally across the PS5 strip |
| **Keyboard** | `Enter` | Execute primary Hero CTA (`Play` / `Build`) |
| **Keyboard** | `Esc` | Close active Settings modal |
| **Gamepad** | D-Pad Left/Right or Left Stick | Navigate across the PS5 strip |
| **Gamepad** | `A` (Xbox) / `Cross` (PS) | Confirm / Launch selected card |
| **Gamepad** | `B` (Xbox) / `Circle` (PS) | Close Settings modal |

---

## Configuration (`tomodachi_config.json`)

`hub_server.py` automatically creates and updates `tomodachi_config.json` in the root folder:

```json
{
  "title": "Tomodachi Life: Living the Dream",
  "data_path": "C:\\Path\\To\\Your\\GameDump",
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
| blur | number | CSS Liquid Glass blur radius in pixels (14, 28, or 42) |
| particles | boolean | Enables or disables the <canvas> bokeh particle background |
| sound | boolean | Enables or disables Web Audio API UI navigation chimes |
| tint | string | Active glass color theme ("island", "cobalt", or "mint") |

Local HTTP API Reference

hub_server.py exposes lightweight local JSON endpoints on http://localhost:<dynamic_port>/api:

Endpoint	Method	Description
/api?cmd=status	GET	Returns tomodachi_config.json state plus "ready": true/false
/api?cmd=pick_folder	GET	Opens a topmost Windows folder picker and saves data_path
/api?cmd=build	GET	Spawns SwitchRecomp.exe to compile/rebuild the executable
/api?cmd=play	GET	Launches TomodachiLife.exe (falls back to SwitchRecomp.exe)
/api?cmd=open_dir	GET	Opens TomodachiLife_data or root directory in Windows Explorer
/api?cmd=settings&...	GET	Persists blur, particles, sound, and tint preferences
/api?cmd=quit	GET	Gracefully terminates the Python background server


Troubleshooting

• Window flashes and closes immediately:
	• Verify Python is accessible either in your system PATH or at C:\msys64\ucrt64\bin\python3.exe.
	• Run python3.exe hub_server.py directly in PowerShell to inspect any console output.
• Browser opens with tabs instead of a frameless window:
	• Ensure Microsoft Edge or Google Chrome is installed in its default Program Files path so --app mode can be invoked.
• Game executable doesn't launch when clicking Play:
	• Confirm TomodachiLife.exe exists in the root directory (or update "exe_path" in tomodachi_config.json to point to its exact location).

Development Roadmap


v1.0 — Core Foundation (Current)

• Zero-dependency Python ThreadingHTTPServer with dynamic ephemeral port binding
• PS5 top-left squircle navigation strip & lower-left Hero Stage layout
• Apple iOS 26 Liquid Glass multi-layered specular CSS styling
• Native Windows FolderBrowserDialog integration without tkinter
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

• Switch2Recomp: Static recompilation toolchain and Windows x64 runtime powering the native execution layer.
• UI & Design Language: Spatial dashboard layout inspired by Sony PlayStation 5; translucent glass refraction and specular lighting inspired by Apple iOS 26 Liquid Glass.
• Nintendo: Original creators and copyright holders of Tomodachi Life: Living the Dream.

License

The TomodachiPC launcher files (Launch_Tomodachi_Hub.bat, hub_server.py, and ps5_launcher.html) are licensed under the MIT License:
```text
MIT License
Copyright (c) 2027 TomodachiPC Contributors
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
(Upstream Switch2Recomp binaries and source files remain governed by their respective upstream licenses.)

Disclaimer

TomodachiPC is an independent, fan-made desktop launcher and frontend wrapper. It contains no copyrighted game code, ROMs, firmware, decryption keys, or proprietary Nintendo/Sony assets. Users must supply their own legally obtained copy of the game dumped from hardware they own.
