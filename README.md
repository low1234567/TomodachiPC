# TomodachiPC — *Tomodachi Life: Living the Dream* Static Recompilation

[![Platform](https://shields.io)](https://github.com)
[![Lifter](https://shields.io)](https://ghidra-sre.org)
[![AI Assisted](https://shields.io)](https://github.com)
[![Issues](https://shields.io)](https://github.com)

An unofficial, experimental native Windows PC port of *Tomodachi Life: Living the Dream* (Nintendo Switch) built via static recompilation. This repository is a fork of **LAS Recomp**, adapted to lift and translate the game's ARM binaries into native x86-64 C/C++ code without traditional emulation overhead.

> **⚠️ Disclaimer:** This project is for educational and preservation purposes only. It contains **no copyrighted game assets, ROMs, or keys**. You must provide your own legally dumped copy of *Tomodachi Life: Living the Dream* to generate and run the native Windows executable.

---

## 🤖 AI-Assisted Development Note

Large portions of **TomodachiPC**—including Ghidra script automation, decompilation cleanup, Switch HLE service stubs, shader translation shims, and boilerplate refactoring—were heavily generated and iterated on using **`qwen2.5-coder:14b`** running locally. 

While the model accelerated porting architecture and routine subsystem mapping, **expect rough edges, unconventional patterns, and experimental logic** in areas where automated code generation met complex Nintendo Switch SDK calls. Human review, debugging, and pull requests are actively encouraged!

---

## ✨ Current Features

* **Ghidra-Assisted Static Recompilation:** Uses Ghidra headless analysis and custom scripts to lift Switch ARM64 binaries into native x86-64 C/C++.
* **Windows Native Runtime & HLE Shims:** Lightweight Nintendo Switch OS service implementations tailored for *Living the Dream* on Windows.
* **Modern Windows Graphics Backend:** Translates NVN/OpenGL calls to DirectX 12 / Vulkan.
* **High Resolution & Framerate Support:** Unlocks native desktop resolutions and smoother frame pacing beyond original hardware limits.
* **Mouse & Touch Emulation:** Maps Windows mouse cursor inputs directly to the game's touch-screen UI interactions (Mii editing, island dragging, item gifting).

---

## 🗺️ Project Roadmap

*Maintainers: Edit the **Status**, **Priority**, or **Notes** columns below to reflect current progress. Suggested status badges: `🟢 Done`, `🟡 In Progress`, `🟠 Needs Testing`, `🔴 Not Started`.*

| Category | Milestone / Feature | Status | Priority | Notes / AI Audit Status |
| :--- | :--- | :--- | :--- | :--- |
| **Core Recomp** | Ghidra executable lifting & symbol mapping | 🟢 Done | High | Headless Ghidra export pipeline working |
| **Core Recomp** | Win32 memory management & thread scheduling | 🟡 In Progress | High | Reviewing `qwen2.5-coder` mutex/fiber shims |
| **Graphics** | Basic 3D rendering & UI overlays | 🟡 In Progress | High | Minor shader compilation artifacts |
| **Graphics** | Mii face textures & custom Pallet House items | 🟠 Needs Testing | Medium | Verify dynamic texture uploads |
| **Graphics** | Ultrawide (21:9) & arbitrary resolution scaling | 🔴 Not Started | Low | UI anchoring needs adjustment |
| **Audio** | Background music & SFX playback (XAudio2/WASAPI) | 🟡 In Progress | High | Audio buffer underruns under investigation |
| **Audio** | Mii Text-to-Speech (TTS) synthesis | 🔴 Not Started | High | Requires DSP/voice service stubbing |
| **Input** | Keyboard, XInput Gamepad & Mouse-as-Touch | 🟢 Done | High | Basic mouse click/drag working |
| **System / Save** | Save file read/write & island persistence | 🟡 In Progress | High | Testing multi-slot save integrity |
| **System / Save** | Local wireless / Mii QR & file import | 🔴 Not Started | Low | Replace local wireless with Windows file dialog |

---

## 🛠️ Building from Source (Windows)

### Prerequisites
* **OS:** Windows 10 / 11 (64-bit)
* **Compiler:** Visual Studio 2022 (MSVC v143+) or Clang-CL with the **Desktop development with C++** workload
* **Build System:** CMake 3.25+ & Ninja
* **Lifting Tool:** [Ghidra](https://ghidra-sre.org) (11.0+ recommended) + Java 17/21 JDK (for headless lifting scripts)
* **Graphics SDK:** Windows 10/11 SDK (DirectX 12) and/or [Vulkan SDK](https://lunarg.com)
* **Game Files:** A legally obtained dump of *Tomodachi Life: Living the Dream* (`.nsp` or `.xci` extracted to `exefs` and `romfs`)

### Build Steps

1. **Clone the repository:**
   ```powershell
   git clone --recursive https://github.com
   cd TomodachiPC
   ```

2. **Place your dumped game files:**
   Copy your extracted `exefs` and `romfs` folders into the `game_files\` directory.

3. **Lift the executable with Ghidra:**
   Point the lifting script to your Ghidra installation directory to analyze `main` and export the recompiled C/C++ sources:
   ```powershell
   python tools\lift_ghidra.py --ghidra-dir "C:\(\path\to\ghidra\)" --input game_files\exefs --output src\recomp_gen
   ```

4. **Configure and compile the Windows binary:**
   Open a **Developer PowerShell for VS 2022** and run:
   ```powershell
   cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
   cmake --build build
   ```

5. **Launch the game:**
   ```powershell
   .\build\TomodachiPC.exe
   ```

---

## 🤝 Contributing

Because **TomodachiPC** relies heavily on `qwen2.5-coder:14b` output, contributions are especially welcome in the following areas:
* **Code Cleanup:** Refactoring AI-generated C/C++ stubs and Win32 wrappers for readability and memory safety.
* **Ghidra Signatures & Reverse Engineering:** Improving function signatures and identifying unimplemented Switch system calls (`nn::*`) specific to *Living the Dream*.
* **Bug Reports:** Opening an [Issue](https://github.com) with crash dumps (`.dmp`), GPU specs, Windows version, and steps to reproduce.

---

## 🙏 Acknowledgements

* Upstream **LAS Recomp** contributors for the foundational static recompilation framework.
* The **Ghidra** team and Switch loader plugin developers for making binary analysis accessible.
* The open-source Switch homebrew and reverse-engineering community for documentation on Switch OS services and NVN graphics.
* **Qwen (`qwen2.5-coder:14b`)** for tireless late-night code generation.
