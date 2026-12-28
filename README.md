# TomodachiPC — *Tomodachi Life: Living the Dream* Static Recompilation

> **Platform:** `Windows 10/11 (x64)` &nbsp;|&nbsp; **Toolchain:** `MSYS2 UCRT64 + Ghidra` &nbsp;|&nbsp; **Graphics:** `NVN → Vulkan` &nbsp;|&nbsp; **Codegen:** `qwen2.5-coder:14b` &nbsp;|&nbsp; **Base:** `LAS Recomp`

If you are reading this and there are no downloadable files, it is being worked on daily, by up to 3 days after repo goes up, downloadable versions of v1.0.0 and up will be usable :)
 
An unofficial, experimental native Windows PC port of *Tomodachi Life: Living the Dream* (`v2_0_0`, Nintendo Switch) built via static recompilation. This repository is a fork of **LAS Recomp**, adapted to lift the game's ARM64 binaries (`rtld`, `main`, `sdk`) into native x86-64 C code without traditional emulation overhead.

> **⚠️ Disclaimer:** This project is for educational and preservation purposes only. It contains **no copyrighted game assets, ROMs, or keys**. You must provide your own legally dumped copy of *Tomodachi Life: Living the Dream* to generate and run the native Windows executable.

---

## 🤖 AI-Assisted Development Note

Large portions of **TomodachiPC**—including Ghidra symbol extraction, `gen.py` lifter adaptations, Zelda runtime stripping, Switch HLE service stubs, and Vulkan translation shims—were heavily generated and iterated on using **`qwen2.5-coder:14b`** running locally. 

While the model accelerated porting architecture and routine subsystem mapping, **expect rough edges, unconventional patterns, and experimental logic** in areas where automated code generation met complex Nintendo Switch SDK calls. Human review, debugging, and pull requests are actively encouraged!

---

## 🗺️ Project Roadmap (~18% Overall — Mid-Phase 2)

*Maintainers: Edit the **Status**, **Target %**, or **Task Breakdown** columns below as milestones are completed. Status legend: `🟢 Done`, `🟡 In Progress`, `🔴 Not Started`.*

| Phase | Milestone | Target % | Status | Task Breakdown & Current Progress |
| :--- | :--- | :--- | :--- | :--- |
| **Phase 1** | **Extraction & Lifter Setup** | ~10% | 🟢 Done | Extracted `exefs`/`romfs`, pulled `main` symbols via Ghidra, registered *Tomodachi Life* `v2_0_0` build ID, verified `gen.py` lifts C code cleanly, and filtered out Zelda-only symbols in `hle_symbols.txt`. |
| **Phase 2** | **Full Code Lift & First Windows `.exe` Compile** | ~25% | 🟡 In Progress *(~50%)* | **Done:** Installed MSYS2 UCRT64 (`tools\setup_windows.ps1`) and ran full `make gen` across `rtld`, `main`, and `sdk`.<br>**Next:** Stripping remaining Zelda-specific runtime files (`hookshot.c`, `triforce.c`, etc.) and linking a bare Windows `.exe`. |
| **Phase 3** | **Booting & IPC/OS Services** | ~45% | 🔴 Not Started | Launching the `.exe` and fixing early crashes in `kernel.c`, `ipc.c`, `fs.c` (mounting `romfs` and save data), and memory/heap setup until the game reaches its main update loop. |
| **Phase 4** | **Graphics (NVN → Vulkan), Audio & Input** | ~80% | 🔴 Not Started | Translating Tegra NVN GPU commands and Maxwell shaders through `runtime/nvn/vulkan/`, wiring up `nn::audio`, `nn::hid` controller/touch controls, and Mii rendering. |
| **Phase 5** | **Bug Hunting, Softlocks & Polish** | ~100% | 🔴 Not Started | Fixing shader glitches, audio crackles, crashes, and performance issues until the game plays smoothly from start to finish. |

---

## ✨ Key Technical Features (In Development)

* **Full Binary Lifting (`gen.py`):** Translates Switch `rtld`, `main`, and `sdk` executables (`v2_0_0`) into native C code using Ghidra symbol mappings and a custom `hle_symbols.txt`.
* **MSYS2 UCRT64 Native Toolchain:** Automated Windows environment setup via `tools\setup_windows.ps1` for clean GCC/Clang native compilation.
* **Custom Switch HLE Runtime:** Replaces upstream Zelda-specific runtime modules with *Tomodachi Life* OS service implementations (`kernel.c`, `ipc.c`, `fs.c`).
* **NVN-to-Vulkan Graphics Pipeline:** Translates Tegra NVN draw calls and Maxwell shaders to native Windows Vulkan via `runtime/nvn/vulkan/`.
* **Mouse & Controller Support:** Maps desktop mouse cursor inputs directly to touch-screen UI interactions alongside standard gamepad support via `nn::hid`.

---

## 🛠️ Building from Source (Windows)

### Prerequisites
* **OS:** Windows 10 / 11 (64-bit)
* **Toolchain:** MSYS2 (`UCRT64` environment) — installed automatically via `tools\setup_windows.ps1`
* **Analysis Tool:** [Ghidra](https://ghidra-sre.org) (for initial symbol extraction)
* **Graphics SDK:** [Vulkan SDK](https://lunarg.com)
* **Game Files:** A legally obtained dump of *Tomodachi Life: Living the Dream* (`v2_0_0`, extracted to `exefs` and `romfs`)

### Setup & Build Steps

1. **Clone the repository:**
   ```powershell
   git clone --recursive https://github.com
   cd TomodachiPC
   ```

2. **Set up the Windows MSYS2 UCRT64 environment:**
   ```powershell
   powershell -ExecutionPolicy Bypass -File tools\setup_windows.ps1
   ```

3. **Place your dumped game files:**
   Copy your extracted `v2_0_0` `exefs` and `romfs` folders into the expected input directory and ensure your `hle_symbols.txt` is in place.

4. **Generate the lifted C code (`rtld`, `main`, `sdk`):**
   Open the **MSYS2 UCRT64** terminal in the project root and run:
   ```bash
   make gen
   ```

5. **Compile the Windows executable *(WIP — Phase 2)*:**
   ```bash
   make
   ```

---

## 🤝 Contributing

Because **TomodachiPC** is actively mid-port and relies heavily on `qwen2.5-coder:14b` output, contributions are especially welcome in the following areas:
* **Phase 2 Cleanup:** Helping purge leftover upstream Zelda runtime dependencies (`hookshot.c`, `triforce.c`, etc.) to achieve a clean `.exe` link.
* **HLE Service Stubs:** Auditing AI-generated C code in `kernel.c`, `ipc.c`, and `fs.c` ahead of Phase 3 boot testing.
* **Ghidra Symbols & NVN Shaders:** Refining `hle_symbols.txt` and Maxwell-to-SPIR-V shader translation in `runtime/nvn/vulkan/`.

---

## 🙏 Acknowledgements

* Upstream **LAS Recomp** contributors for the foundational static recompilation framework and `gen.py` lifter.
* The **Ghidra** team and Switch loader plugin developers for binary symbol extraction.
* The open-source Switch homebrew and reverse-engineering community for documentation on Switch OS services (`nn::*`) and NVN graphics.
* **Qwen (`qwen2.5-coder:14b`)** for tireless local code generation and refactoring.
