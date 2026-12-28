# TomodachiPC — *Tomodachi Life: Living the Dream* Static Recompilation

![Platform](https://img.shields.io/badge/Platform-Windows%20x86--64-0078D6?style=flat-square&logo=windows)
![Build](https://img.shields.io/badge/Toolchain-MSYS2%20%2F%20Clang-orange?style=flat-square)
![Status](https://img.shields.io/badge/Stage-First%20NVN%20Frames-yellow?style=flat-square)
![Development](https://img.shields.io/badge/Dev-AI--Assisted-purple?style=flat-square)

An experimental, native Windows PC port of *Tomodachi Life: Living the Dream* (Nintendo Switch) built via static recompilation. Forked from **LAS Recomp**, this project lifts the game's ARM64 binaries directly into native x86-64 C/C++ code without traditional CPU emulation overhead.

> **Disclaimer:** This project is for educational and preservation purposes only. It contains **no copyrighted game assets, ROMs, or keys**. You must supply your own legally dumped copy of *Tomodachi Life: Living the Dream* to generate and run the executable.

---

## Current Status

* **Active Stage:** Compiling the native Windows `.exe` under **MSYS2** and debugging the initial **NVN graphics pipeline** to get the first frames rendering on screen.
* **AI-Assisted Development:** Decompilation analysis, Switch HLE service stubs, and NVN shader/API translation shims are heavily iterated on with AI tooling. Bug reports and PRs are welcome.

---

## Features

* **Static Recompilation Pipeline:** Translates Switch ARM64 machine code ahead of time into native Windows x86-64 C/C++.
* **Switch HLE Shims:** Lightweight OS kernel, filesystem, and service implementations tailored for *Living the Dream*.
* **NVN Graphics Translation:** Maps Nintendo NVN GPU calls to modern desktop graphics APIs (Vulkan / DirectX).
* **Desktop Input Mapping:** Translates mouse cursor clicks and drags directly to Switch touch-screen interactions (Mii editing, island navigation, item gifting).

---

## Project Roadmap

| Milestone | Status | Notes |
| :--- | :--- | :--- |
| **ARM64 Static Lifting** | ✅ Done | Base binary lifted to C/C++ via LAS Recomp fork |
| **MSYS2 Windows Build** | 🔄 In Progress | Resolving linker dependencies & compiling native `.exe` |
| **First NVN Frames** | 🔄 In Progress | Implementing NVN command buffer & swapchain stubs for initial output |
| **Core HLE & Save Data** | ⏳ Planned | Filesystem mounts, Mii database loading, and save persistence |
| **Audio & Input Polish** | ⏳ Planned | Switch audio output backend + full mouse/touch & controller support |
| **High-Res & Unlocked FPS** | ⏳ Planned | Native desktop resolutions and smooth frame pacing |

---

## Prerequisites (Building from Source)

1. **OS:** Windows 10 / 11 (x86-64)
2. **Toolchain:** [MSYS2](https://www.msys2.org/) (UCRT64 / CLANG64 environment with CMake, Ninja, and Clang/GCC)
3. **Graphics:** Vulkan- or DirectX 12-capable GPU with updated drivers
4. **Game Files:** User-provided legal dump of *Tomodachi Life: Living the Dream* (NSP/XCI extracted)

---

## Quick Start (MSYS2)

```bash
# 1. Open the MSYS2 UCRT64 or CLANG64 terminal and clone the repo
git clone https://github.com/low1234567/TomodachiPC.git
cd TomodachiPC

# 2. Configure and build the Windows executable
cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build
```

*(Detailed asset extraction and launch flags will be documented once the first NVN frames are stable.)*
