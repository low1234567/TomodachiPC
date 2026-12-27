# Tomodachi Life: Living the Dream — Static Recompilation (LAS Fork)

An unofficial, experimental native PC port of *Tomodachi Life: Living the Dream* (Nintendo Switch) built via static recompilation. This repository is a fork of **LAS Recomp**, adapted to translate the game's ARM binaries into native x86-64/ARM64 C/C++ code without traditional emulation overhead.

> **⚠️ Disclaimer:** This project is for educational and preservation purposes only. It contains **no copyrighted game assets, ROMs, or keys**. You must provide your own legally dumped copy of *Tomodachi Life: Living the Dream* to generate and run the native executable.

---

## 🤖 AI-Assisted Development Note

Large portions of this fork—including decompilation analysis, Switch HLE service stubs, shader translation shims, and boilerplate refactoring—were heavily generated and iterated on using **`qwen2.5-coder:14b`** running locally. 

While the model accelerated porting architecture and routine subsystem mapping, **expect rough edges, unconventional patterns, and experimental logic** in areas where automated code generation met complex Nintendo Switch SDK calls. Human review, debugging, and pull requests are actively encouraged!

---

## ✨ Current Features

* **Static Recompilation Pipeline:** Converts Switch ARM64 machine code directly into native C/C++ ahead of time.
* **Custom Runtime & HLE Shims:** Lightweight Nintendo Switch OS service implementations tailored for *Living the Dream*.
* **Modern Graphics Backend:** Translates NVN/OpenGL calls to modern desktop APIs (Vulkan / Metal / DirectX).
* **High Resolution & Framerate Support:** Unlocks native desktop resolutions and smoother frame pacing beyond original hardware limits.
* **Mouse & Touch Emulation:** Maps desktop mouse cursor inputs directly to the game's touch-screen UI interactions (Mii editing, island dragging, item gifting).

---

## 🗺️ Project Roadmap

*Maintainers: Edit the **Status**, **Priority**, or **Notes** columns below to reflect current progress. Suggested status badges: `🟢 Done`, `🟡 In Progress`, `🟠 Needs Testing`, `🔴 Not Started`.*

| Category | Milestone / Feature | Status | Priority | Notes / AI Audit Status |
| :--- | :--- | :--- | :--- | :--- |
| **Core Recomp** | Executable lifting & symbol mapping | 🟢 Done | High | Base ARM64-to-C translation functional |
| **Core Recomp** | Memory management & thread scheduling | 🟡 In Progress | High | Reviewing `qwen2.5-coder` mutex shims |
| **Graphics** | Basic 3D rendering & UI overlays | 🟡 In Progress | High | Minor shader compilation artifacts |
| **Graphics** | Mii face textures & custom Pallet House items | 🟠 Needs Testing | Medium | Verify dynamic texture uploads |
| **Graphics** | Ultrawide (21:9) & arbitrary resolution scaling | 🔴 Not Started | Low | UI anchoring needs adjustment |
| **Audio** | Background music & SFX playback | 🟡 In Progress | High | Audio buffer underruns under investigation |
| **Audio** | Mii Text-to-Speech (TTS) synthesis | 🔴 Not Started | High | Requires DSP/voice service stubbing |
| **Input** | Keyboard, Gamepad & Mouse-as-Touch | 🟢 Done | High | Basic mouse click/drag working |
| **System / Save** | Save file read/write & island persistence | 🟡 In Progress | High | Testing multi-slot save integrity |
| **System / Save** | Local wireless / Mii QR & file import | 🔴 Not Started | Low | Replace local wireless with file sharing |

---

## 🛠️ Building from Source

### Prerequisites
* **Compiler:** Clang 17+ or GCC 13+ (MSVC on Windows)
* **Build System:** CMake 3.25+ & Ninja
* **Graphics SDK:** Vulkan SDK (Linux/Windows) or Xcode Command Line Tools (macOS)
* **Game Files:** A legally obtained dump of *Tomodachi Life: Living the Dream* (`.nsp` or `.xci` extracted to `exefs` and `romfs`)

### Build Steps

1. **Clone the repository:**
   ```bash
   git clone --recursive https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Place your dumped game files:**
   Copy your extracted `exefs` and `romfs` folders into the `game_files/` directory.

3. **Run the static recompiler:**
   ```bash
   python3 tools/recompile.py --input game_files/exefs --output src/recomp_gen
   ```

4. **Configure and compile the native binary:**
   ```bash
   cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
   cmake --build build -j\$(nproc)
   ```

5. **Launch the game:**
   ```bash
   ./build/TomodachiLTDRecomp
   ```

---

## 🤝 Contributing

Because this repository relies heavily on `qwen2.5-coder:14b` output, contributions are especially welcome in the following areas:
* **Code Cleanup:** Refactoring AI-generated C/C++ stubs for readability and memory safety.
* **Reverse Engineering:** Identifying unimplemented Switch system calls (`nn::*`) specific to *Living the Dream*.
* **Bug Reports:** Opening issues with crash logs, GPU specs, and steps to reproduce.

---

## 🙏 Acknowledgements

* Upstream **LAS Recomp** contributors for the foundational static recompilation framework.
* The open-source Switch homebrew and reverse-engineering community for documentation on Switch OS services and NVN graphics.
* **Qwen (`qwen2.5-coder:14b`)** for tireless late-night code generation.
