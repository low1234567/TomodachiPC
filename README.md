
TomodachiPC

A static recompilation project bringing Tomodachi Life: Living the Dream (Nintendo Switch) natively to Windows PC (x86-64) with a Vulkan graphics backend and SDL3 input/windowing layer.
Disclaimer: This repository contains zero copyrighted Nintendo assets, game binaries, encryption keys, or generated game source code. To build and run TomodachiPC, you must supply your own legally dumped copy of Tomodachi Life: Living the Dream (exefs and romfs).

Project Architecture

TomodachiPC lifts the game's AArch64 NSO binaries (rtld, main, sdk) ahead-of-time into portable C source code, compiles them into a native Windows game library (lasgame.dll), and links them against a custom C/C++ Nintendo Switch OS & NVN graphics runtime (lasrecomp.exe).
• Static Lifter (tools/): Decodes AArch64 instructions via Capstone/Unicorn, lowers ARM64/NEON SIMD operations into C, and splits functions into parallel compilation units (generated/).
• OS & HLE Runtime (runtime/): Emulates Switch Horizon OS primitives (threads, mutexes, events, virtual memory layout at 0x70_0000_0000), IPC services, file system (romfs:/ and save:/), audio (nn::audio), and HID input (nn::hid).
• Graphics Backend (runtime/nvn/vulkan/): Translates Maxwell/NVN GPU commands and Switch shaders into SPIR-V / Vulkan 1.3 pipelines using shaderc and Vulkan Memory Allocator (VMA).

Current Status

• Phase 1 — Binary Extraction & Analysis: NSO decompression (main, sdk, rtld), symbol & subsystem mapping (nn::audio, nn::os, nn::hid, nn::mii, nn::fs, nn::fontll).
• Phase 2 — Lifter & Toolchain Pipeline: Full AArch64-to-C code generation (230,980 main functions + 46,545 sdk functions) and MSYS2 UCRT64 Clang/LLD build pipeline.
• Phase 3 — Runtime Boot & Symbol Resolution: DT_GNU_HASH dynamic symbol resolution (23,034 SDK symbols linked), RomFS mounting, and entry-point execution (nn::init::Start).
• Phase 4 — Service Shims & Boot-to-Title: Stubbing/implementing game-specific services (nn::mii, nn::image, telemetry/network no-ops) and reaching nnMain title screen.
• Phase 5 — Rendering, Audio & Playability: NVN-to-Vulkan shader/pipeline parity, save data persistence, and full gameplay stability.

Prerequisites (Windows x86-64)

1. MSYS2 (UCRT64): Install from msys2.org.
2. Python 3.12 (x64): Install from python.org (required for prebuilt unicorn and capstone wheels).
3. Your Own Dumped Game Files: Extracted exefs/ (containing main, main.npdm, rtld, sdk) and romfs/ folders placed inside extracted/ at the repository root.

Build Instructions


1. Clone the Repository (with LF Line Endings)

• git clone -c core.autocrlf=false https://github.com<YOUR_USERNAME>/TomodachiPC.git C:\dev\TomodachiPC
• cd C:\dev\TomodachiPC

2. Install MSYS2 UCRT64 Toolchain & Dependencies

Open the MSYS2 UCRT64 shell and run:
• pacman -S --needed --noconfirm make zip unzip mingw-w64-ucrt-x86_64-clang mingw-w64-ucrt-x86_64-lld mingw-w64-ucrt-x86_64-sdl3 mingw-w64-ucrt-x86_64-ffmpeg mingw-w64-ucrt-x86_64-vulkan-devel mingw-w64-ucrt-x86_64-shaderc mingw-w64-ucrt-x86_64-spirv-tools mingw-w64-ucrt-x86_64-pkgconf mingw-w64-ucrt-x86_64-curl mingw-w64-ucrt-x86_64-gdb mingw-w64-ucrt-x86_64-vulkan-memory-allocator mingw-w64-ucrt-x86_64-vulkan-validation-layers mingw-w64-ucrt-x86_64-nasm

3. Create the Python Virtual Environment for the Lifter

From the MSYS2 UCRT64 shell (pointing to your Windows Python 3.12 executable):
• /c/Users/<YOUR_USER>/AppData/Local/Programs/Python/Python312/python.exe -m venv tools/venv
• tools/venv/Scripts/python.exe -m pip install lz4 capstone unicorn

4. Place Your Game Files

Place your extracted game directories into extracted/ in the repository root:
• TomodachiPC/extracted/exefs/ containing main, main.npdm, rtld, and sdk
• TomodachiPC/extracted/romfs/ containing the extracted RomFS folders

5. Lift & Compile

• Lift the Switch binaries into C source code under generated/ (one-time): make gen
• Compile the runtime and lifted game library into build/lasrecomp.exe and build/lasgame.dll: make -j4
• (Note: Use -j4 or -j8 on systems with 16–20 GB RAM to avoid memory exhaustion during parallel C compilation.)

Running

Launch the executable from the MSYS2 UCRT64 shell (or with C:\msys64\ucrt64\bin on your Windows PATH):
• ./build/lasrecomp.exe extracted

Repository Hygiene & Legal Notice

Before committing or pushing changes to GitHub, ensure your .gitignore excludes all game dumps, extracted assets, and generated C files:
• extracted/
• generated/
• build/
• *.nsp
• *.xci
• *.nca
• *.nro
• *.nso

Acknowledgments & License

• Built upon the static recompilation runtime, AArch64 lifter, and NVN-to-Vulkan translation architecture pioneered by peiikai/LASRecomp.
• Uses SDL3, Vulkan / VMA / shaderc, Dear ImGui, FFmpeg, Capstone, and Unicorn.
• See LICENSE and THIRD-PARTY-NOTICES.txt for full licensing details.
