# Atlas Systems AT-32 — Complete Hardware, OS & Development Manual

> **Canonical Source of Truth** for the **Atlas Systems AT-32 Virtual Workstation**, **Aegis BIOS (`Aegis 1.1.0`)**, **Logos K36 CPU (`36 MHz`)**, **Prisma VDP** (`12 MiB` dedicated VRAM, 2D Compositor, 256 OAM Sprite Slots & Hardware 3D Rasterizer), **Euclid Spatial Coprocessor Rev 2.0 (`24 MHz`)**, **Syrinx APU**, **Zephyr-NET**, **Olympus OS**, **`.sapp` / `.slib` / `.scx` / `.simg` / `.svid`** container formats, and the **Lua 5.4.6 Application & Game SDK**.
>
> Every specification, constant, memory address, API signature, default value, and code example in this manual is verified directly against the Rust & ROM implementation (`crates/at32-*`).

---

## Table of Contents

1. [System Overview & Architecture](#1-system-overview--architecture)
   - [1.1 Unified Olympus OS Runtime Architecture](#11-unified-olympus-os-runtime-architecture)
   - [1.2 Host Binary CLI & Runtime Configuration (`at32`)](#12-host-binary-cli--runtime-configuration-at32)
   - [1.3 Host Controls, Hotkeys & Recovery Keys](#13-host-controls-hotkeys--recovery-keys)
   - [1.4 Host System Requirements](#14-host-system-requirements)
   - [1.5 Aegis Firmware, 4-Stage POST, BIOS Setup & Kernel Panic (RSOD)](#15-aegis-firmware-4-stage-post-bios-setup--kernel-panic-rsod)
2. [Hardware Specification](#2-hardware-specification)
   - [2.1 Master Clock, Unified Virtual Time & Execution Budget Architecture](#21-master-clock-unified-virtual-time--execution-budget-architecture)
   - [2.2 Physical Memory Map, Bus Rules & MMIO Registers](#22-physical-memory-map-bus-rules--mmio-registers)
   - [2.3 Euclid Spatial Streaming Coprocessor (SCP) & Generational Entity Table](#23-euclid-spatial-streaming-coprocessor-scp--generational-entity-table)
   - [2.4 Prisma VDP (2D Compositor, Palette/LUT, Fonts, Tiles & 3D Rasterizer)](#24-prisma-vdp-2d-compositor-palettelut-fonts-tiles--3d-rasterizer)
   - [2.5 Syrinx Audio Processing Unit (APU)](#25-syrinx-audio-processing-unit-apu)
   - [2.6 Input & Peripheral Controller](#26-input--peripheral-controller)
   - [2.7 Binary Container & Media Formats (`at32-package` 2.0, `.sapp`, `.slib`, `.simg`, `.svid`)](#27-binary-container--media-formats-at32-package-20-sapp-slib-simg-svid)
3. [Olympus Operating System](#3-olympus-operating-system)
   - [3.1 Kernel Services, Capabilities & Quotas (`at32-services`)](#31-kernel-services-capabilities--quotas-at32-services)
   - [3.2 Virtual Filesystem (`at32-fs`), Provisioning & Recovery Architecture](#32-virtual-filesystem-at32-fs-provisioning--recovery-architecture)
   - [3.3 Virtual Terminal (`at32-term`) & Shell (`rom://bin/sh.lua`)](#33-virtual-terminal-at32-term--shell-rombinshlua)
   - [3.4 Asynchronous Networking (`Zephyr-NET`) & Host Git Bridge](#34-asynchronous-networking-zephyr-net--host-git-bridge)
   - [3.5 Process Lifecycle & IPC (`at32-app`)](#35-process-lifecycle--ipc-at32-app)
   - [3.6 Olympus Desktop, Configuration & Application Suite](#36-olympus-desktop-configuration--application-suite)
4. [Lua 5.4.6 API Reference](#4-lua-546-api-reference)
   - [4.1 Sandbox, Lifecycle Callbacks & Global Namespaces](#41-sandbox-lifecycle-callbacks--global-namespaces)
   - [4.2 `vdp` (`gfx`) — Graphics, Palette, 2D, Video & 3D Rasterizer](#42-vdp-gfx--graphics-palette-2d-video--3d-rasterizer)
   - [4.3 `input` — Gamepad, Pointer & Modifiers](#43-input--gamepad-pointer--modifiers)
   - [4.4 `audio` — Synth, Sequencer & PCM](#44-audio--synth-sequencer--pcm)
   - [4.5 `fs` — Virtual Filesystem](#45-fs--virtual-filesystem)
   - [4.6 `sys` — System, Memory, Packaging & Clipboard](#46-sys--system-memory-packaging--clipboard)
   - [4.7 `term`, `proc`, `ipc`, `net`, `git`, `mail`](#47-term-proc-ipc-net-git-mail)
   - [4.8 `world` (`map`), `entity` (`scp`), `memory`, `media`, `dbg`](#48-world-map-entity-scp-memory-media-dbg)
   - [4.9 Embedded ROM Libraries (`std.slib` & `ui.slib`)](#49-embedded-rom-libraries-stdslib--uislib)
5. [Development Guide & Verified Implementation Examples](#5-development-guide--verified-implementation-examples)
   - [5.1 Example: 2D Game App Loop with Interpolated Motion & Audio (`.sapp`)](#51-example-2d-game-app-loop-with-interpolated-motion--audio-sapp)
   - [5.2 Example: True 3D Textured Scene with Hardware Z-Buffer & Depth Fog (Olympus OS)](#52-example-true-3d-textured-scene-with-hardware-z-buffer--depth-fog-olympus-os)
   - [5.3 Example: Olympus Desktop App (`.sapp`) with `ui.create_window`](#53-example-olympus-desktop-app-sapp-with-uicreate_window)
   - [5.4 Example: Async HTTP Request with Cooperative `task` Coroutine](#54-example-async-http-request-with-cooperative-task-coroutine)
   - [5.5 Example: VFS Persistent Save / Load (`fs.*` & `user://`)](#55-example-vfs-persistent-save--load-fs--user)
   - [5.6 Example: Isolated Background Process & IPC Messaging (`proc.*` / `ipc.*`)](#56-example-isolated-background-process--ipc-messaging-proc--ipc)
   - [5.7 Building, Packaging & Testing (Windows MSVC & `scpkg` Toolchain)](#57-building-packaging--testing-windows-msvc--scpkg-toolchain)
   - [5.8 Example: Atomic Multi-File Saves & Swaps (`fs.commit_batch` & `fs.swap`)](#58-example-atomic-multi-file-saves--swaps-fscommit_batch--fsswap)
   - [5.9 Example: Zero-Idle Background Services & Fair-Share Tasks (`service.*` & `task.*`)](#59-example-zero-idle-background-services--fair-share-tasks-service--task)
   - [5.10 Guide: Bare-Shell Game Mode & Direct-from-Shell UI Apps](#510-guide-bare-shell-game-mode--direct-from-shell-ui-apps)
   - [5.11 Guide: Intent Routing, Capabilities & Crash Capsules (`ui.intents`, `ui.perms`, `crash.*`)](#511-guide-intent-routing-capabilities--crash-capsules-uiintents-uiperms-crash)
   - [5.12 Guide: Publishing to Emporium & Ed25519 Release Signing](#512-guide-publishing-to-emporium--ed25519-release-signing)
   - [5.13 Guide: Syrinx APU Sound Design, OS/UI Chimes & `audio_kit.slib`](#513-guide-syrinx-apu-sound-design-osui-chimes--audio_kitslib)
   - [5.14 Demo: Procedural Terrain & Chime Showcase (`noise.slib`, `random.slib`, `audio_kit.slib`)](#514-demo-procedural-terrain--chime-showcase-noiseslib-randomslib-audio_kitslib)
   - [5.15 Demo: Atomic Save, Compression & Crypto Verification (`data.slib`, `zro.slib`, `crypto.slib`)](#515-demo-atomic-save-compression--crypto-verification-dataslib-zroslib-cryptoslib)
   - [5.16 Demo: Syrinx APU Chime Soundboard (`ui.slib`, `audio_kit.slib`)](#516-demo-syrinx-apu-chime-soundboard-uislib-audio_kitslib)
   - [5.17 Demo: Shell & Terminal Interaction (`term` ANSI CSI, `sh`, `fs`)](#517-demo-shell--terminal-interaction-term-ansi-csi-sh-fs)
6. [Appendix: Recent Olympus OS Subsystems & APIs](#appendix-recent-olympus-os-subsystems--apis)
   - [A.1–A.9 OS Data, Intents, Perms, Services, Fair-Share, Crash, Atomic VFS, Ed25519, Bare-Shell Game Mode](#a1-materialized-os-data-sys)
   - [A.10 Pegasus Mail (`pegasus.sapp`) & Native `mail.*` Bridge](#a10-pegasus-mail-pegasussapp--native-mail-bridge)
   - [A.11 Edge-Dockable Stacked Toolbars (`ui_kit.toolbar` & `Dock`)](#a11-edge-dockable-stacked-toolbars-ui_kittoolbar--dock)
   - [A.12 Cooperative OS Services, System Hotkeys & Multi-Line Selection](#a12-cooperative-os-services-system-hotkeys--multi-line-selection)
   - [A.13 Olympus UI Framework v2 (Milestones 1–8)](#a13-olympus-ui-framework-v2-milestones-18)
   - [A.14 Standalone Builds & Host API v1.0.0 (`at32-deploy`, `host.*`, `storage.*`, `config.*`)](#a14-standalone-builds--host-api-v100-at32-deploy-host-storage-config)

---

## 1. System Overview & Architecture

The **Atlas Systems AT-32** is a fixed-specification 32-bit virtual workstation implemented across 16 Rust workspace crates (`at32-core`, `at32-vdp`, `at32-apu`, `at32-input`, `at32-fs`, `at32-services`, `at32-app`, `at32-term`, `at32-net`, `at32-package`, `at32-host-tools`, `at32-lua-sys`, `at32-scx`, `at32-scx-compiler`, `at32-scx-runtime`, `at32-script`) executing guest software inside a metered, sandboxed **Lua 5.4.6** virtual machine (paired with ahead-of-time `.scx` Wasm acceleration for eligible numeric routines). The compiled `at32` host executable embeds **Aegis BIOS** (`Aegis 1.1.0`), the Lua 5.4.6 runtime, all hardware emulators, and all `rom://` firmware/OS provisioning assets, while optional host bridges (`git.*`, FFmpeg-backed `media.*` codecs) are coordinated through `at32-host-tools` (`HostToolsManager`).

```
+-----------------------------------------------------------------------------------+
|                        ATLAS SYSTEMS AT-32 WORKSTATION                            |
+-----------------------------------------------------------------------------------+
|  Logos K36 CPU (36 MHz) / Lua 5.4.6 VM  <--->  Euclid Spatial Coprocessor (24 MHz)|
|  60 Hz Simulation / 60+ Hz Presentation        64 Chunks | 1024 Entities (256 AI) |
+-----------------------------------------------------------------------------------+
|  32 MiB SysRAM Bus  |  12 MiB Dedicated Prisma VRAM |  Syrinx APU (22,050 Hz)     |
| (512K Krn/31.5M App)|  Plane 1-3 + 16-bit Z-Buffers |  8 PSG Voices + Stereo PCM  |
+-----------------------------------------------------------------------------------+
|  Host Scanout: 720x432 RGBA32 (CPU/GL3.3) | Zephyr-NET | VFS (rom/sys/user/ram)  |
+-----------------------------------------------------------------------------------+
```

### 1.1 Unified Olympus OS Runtime Architecture

AT-32 boots through **Aegis BIOS** directly into **Olympus OS** (`ConsoleState::OperatingSystem` via `start_operating_system()`), starting in the lightweight **shell-first environment** (`sys://bin/sh.lua`) or optional desktop (`sys://bin/desktop.lua`). All software — terminal tools, desktop applications, and full games (`is_game = true`) — executes as `.sapp` packages (or `.lua` scripts) inside the unified Olympus OS process model:

| Feature / Subsystem | Shell / System OS VM | Game / Application Child Process (`.sapp` / `.lua`) |
| :--- | :--- | :--- |
| **Boot Loader / Spawner** | `start_operating_system()` | `launch_child_process()` / shell `run [--bg] <target>` |
| **Lua Heap Ceiling** | `30 MiB` (`OS_HEAP_LIMIT`) | Per-manifest / per-launch `memory_limit` (default `2 MiB`, up to `8 MiB`) |
| **Entry Execution** | `std.slib`, `ui.slib`, then `sh.lua` or `desktop.lua` | Package `manifest.entry` (preferring `.luab` + `.scx` dispatch) |
| **Main Callbacks** | `sh.tick()` + `at32_tick` / `at32_render` | `at32_tick(dt, tick)` (`60 Hz`), `at32_render(alpha)` (`60 Hz+`) |
| **`vdp`, `input`, `audio`, `memory`, `entity`, `sys`** | Bound | Bound (subject to `AppLaunchRequest` capabilities) |
| **`world` / `map` (Per-App Euclid SCP Chunks)** | Optional | Bound to per-app `ChunkStreamingCoprocessor` (auto-loads `manifest.tiles` / `.tile`) |
| **`fs`, `net`, `term`, `proc`, `ipc`, `git`, `media`, `dbg`** | **Bound** (`rom://`, `ram://`, `user://`, `sys://`) | Bound according to granted process capabilities (`user://` persistent storage) |
| **Sprite Sheet & Tile Bank Auto-Load** | On demand | Auto-loads `manifest.sprites`/default `.sprt` & `manifest.tiles`/default `.tile` |
| **Foreground Shell Mode** | Shell prompt & input active | `run <target>` yields Plane 1–3 presentation & keyboard/gamepad to child until exit/`Ctrl+C` |
| **Fault Behavior** | Logged to boot log; RSOD only on kernel panic | Isolated child VM transitions to `Crashed` (or restarts if `restart_on_crash = true`) and restores shell |

### 1.2 Host Binary CLI & Runtime Configuration (`at32`)

```powershell
at32 [app.sapp | script.lua] [OPTIONS]
```

By default, Aegis BIOS boots into Olympus Shell (`sys://bin/sh.lua`) or the configured BIOS `BootPriority` (`ShellFirst` default, or `DesktopFirst`). If a positional `<path>` (`.sapp` or `.lua`) is provided, Olympus OS mounts it into `ram://boot_app.<ext>` and launches it directly as the initial foreground process.

| CLI Flag | Default | Description |
| :--- | :--- | :--- |
| `<path>` | Shell-first | Positional `.sapp` package or `.lua` script to launch on boot (any argument not starting with `--`). |
| `--cpu` | **Active** | Use CPU `VdpCompositor` + OpenGL ES 2.0 `SoftwareBlitter` (`GL_NEAREST`). |
| `--gpu` | Off | Use OpenGL 3.3 Core `GpuVdpCompositor`, `ScpChunkGpuMirror`, and `GpuTileRenderer` (automatically falls back to CPU on GL failure). |
| `--no-vsync` | VSync On | Sets `SwapInterval::DontWait`; paces frames via `target_fps` (`60`). |
| `--bench [secs]` / `--benchmark [secs]` | Off | Runs for `secs` (default `60`), prints JSON `VmHealthSnapshot` to stdout, and exits. |
| `--monitor` / `--system-monitor` | Off | Enables the Host System Monitor overlay at startup. |
| `--no-monitor` | Active | Keeps the Host System Monitor overlay hidden at startup. |
| `--headless` | Off | Runs `Bios::execute_post` with `headless_audio = true`, prints report, and exits without opening a window. |
| `--volume <0.0..1.0>` | `1.0` | Sets clamped host master audio volume. |
| `--mute` | Unmuted | Disables host audio output (`audio_config.enabled = false`). |
| `--port <u16>` | Auto | Loopback Zephyr-NET POST check on `127.0.0.1:<port>` (also sets `SANCTUM_NET_PORT`). |
| `--online [host[:port]]` | Off | Online Zephyr-NET TCP POST check (defaults to `SANCTUM_SERVER_ENDPOINT` or `sanctum.schahn.duckdns.org:3000`; default port `3000`). |
| `--require-online` | Off | Makes `--online` mandatory; halts POST with `ERR_NO_LINK` if unreachable. |
| `--standalone` | Auto-detect | Forces standalone app mode (loads bundled `standalone.toml` + `.sapp` directly with Host API v1.0.0; see [A.14](#a14-standalone-builds--host-api-v100-at32-deploy-host-storage-config)). |

- **Window & Viewport:** Default window is `1440 × 864` (`2×` of `720 × 432`), minimum `720 × 432`. On first focus, `HostRunner` switches to borderless fullscreen on the active monitor. Aspect ratio `5:3` (`720 × 432`) is preserved via centered letterbox/pillarbox scaling. Unfocused windows throttle to `~30 Hz`; occluded windows skip rendering while continuing `~30 Hz` simulation stepping.
- **Screenshots:** Saved as pixel-accurate `720 × 432` 8-bit RGBA PNG (`at32_<unix_secs>_<millis>.png`) to `$AT32_SCREENSHOTS_DIR` if set, otherwise `<cwd>/user/screenshots/`.
- **Auto Server Supervisor:** If neither `--online` nor `--port` is specified and `server/server.js` or `../../server/server.js` exists, `at32` spawns `ServerSupervisor` and points loopback POST checks at it.

### 1.3 Host Controls, Hotkeys & Recovery Keys

| Shortcut / Input | Scope | Action |
| :--- | :--- | :--- |
| `[F1]` | Global | Toggle Host Shortcuts Guide overlay (`300` frames / `5 s` at 60 FPS; works in both CPU and `--gpu` modes). |
| `[F3]` | Global | Toggle Host System Monitor telemetry overlay (tick/frame times, cycles, heap, audio, backend, Euclid SCP stats). |
| `[F9]` | Global | Capture pixel-accurate `720 × 432` PNG screenshot to `user://screenshots/` (plays `"spark"` chime at `1200 Hz`). |
| `[F11]` / `[Alt+Enter]` | Global | Toggle Borderless Fullscreen. When OS terminal is hidden, `[F11]` also forwards `'f11'` to `ui.handle_key`. |
| `[Ctrl+Alt+R]` | Global | Trigger VM Soft Reboot (returns to Aegis POST Stage 0). |
| `L1 + R1 + Select + Start` | Gamepad | Trigger VM Soft Reboot chord. |
| `[Tab]` / `[I]` / `[C]` / `Select` | During POST / Splash / Delay | Enter **Aegis BIOS Setup** (`ConsoleState::BiosSetup`). |
| `[Tab]` / `[I]` / `[C]` / `Select` | On POST Halt / RSOD Panic | Enter **Aegis BIOS Setup**. |
| `[Enter]` / `[Esc]` / `Start` | On POST Halt / RSOD Panic | Trigger VM Soft Reboot. |
| `[Ctrl+C]` | OS Terminal Visible | Clears line editor, prints `^C`, calls `engine.interrupt()` and `sh.interrupt()` (kills user tasks and pending HTTP/git jobs). |

### 1.4 Host System Requirements

| Component | Minimum (Olympus OS Shell & Games) | Recommended (Full Olympus Workstation: 3D, Apollo, Media) |
| :--- | :--- | :--- |
| **OS** | Windows 10/11 (64-bit), Linux (X11/Wayland + ALSA + libudev), or macOS 12+ | Windows 11, modern Linux (Mesa 22+ / NVIDIA / AMD), or macOS 13+ |
| **CPU** | Dual-core 64-bit x86_64 or ARM64, `>= 2.0 GHz` (single-thread 60 Hz / `16.67 ms` step) | Quad-core+ x86_64 or ARM64, `>= 3.0 GHz` boost (software 3D + `ffmpeg` transcoding) |
| **Host RAM** | **256 MiB free** (512 MiB system) — core RSS `~80–160 MiB` (`32 MiB` SysRAM + `12 MiB` VRAM + `~30 MiB` OS Lua heap) | **512 MiB+ free** (1 GiB+ system) — accommodates `user://` workspace apps & `ffmpeg` (`30–120 MiB`) |
| **GPU / OpenGL** | **OpenGL 3.0** / ES 3.0 for CPU mode (`~1.2 MiB` VRAM); **OpenGL 3.3 Core** for `--gpu` (`~4.5 MiB` VRAM, 0× MSAA) | OpenGL 3.3+ / 4.x hardware GPU (`~32 MiB` VRAM headroom) |
| **Audio** | Optional (falls back to headless sink); `cpal` DAC supporting `F32`, `I16`, `I32`, or `U16` | Stereo WASAPI / ALSA / CoreAudio DAC (44.1 / 48 kHz) |
| **Disk Space** | **50 MB free** (`at32` executable + provisioned `sys://` and `user://` directories) | **500 MB+ free** (managed tools directory when installed, `user://` workspace, Git repos, media cache) |
| **Optional Host Tools** | None required (native `.simg`/`.svid`/`.lpsq` need no external tools) | `ffmpeg` + `ffprobe` (`media.*`), `git` (`git.*`) — resolved via `at32-host-tools` (`AT32_FFMPEG_BIN` / `AT32_GIT_BIN`, managed dir, `<exe_dir>/tools/`, or `PATH`) |

### 1.5 Aegis Firmware, 4-Stage POST, BIOS Setup & Kernel Panic (RSOD)

- **Boot Entry & 4-Stage Progressive POST:** `HostRuntime` enters `PostChecking` at Stage `0` (advancing substeps every `4` ticks unless `quick_boot = true`):
  - **Stage 0 — 32 MiB SysRAM (16 substeps):** Verifies `BiosConfig::lua_heap_ceiling <= 8 MiB` (`LUA_HEAP_MAX_CEILING`, default `4 MiB`) and `lua_heap_ceiling + 24 MiB <= 32 MiB`, then pattern-tests 16 × `2 MiB` banks (`0xAA`, `0x55`, address hash, zero-clear). *(Olympus OS allocates its `30 MiB` workstation Lua heap post-boot inside `start_operating_system()`.)*
  - **Stage 1 — Prisma VDP Dedicated VRAM (8 substeps):** Probes Planes 1/2/3 (`12 MiB` dedicated VRAM), verifies resident tile bank, builds `PaletteRemapLut`, verifies `720 × 432 × 4` presentation buffer.
  - **Stage 2 — Syrinx APU (3+ substeps):** Skipped (`STANDBY`) in `--headless`; otherwise waits up to `180` ticks for boot chime decay and runs `apu.self_test()`.
  - **Stage 3 — Zephyr-NET Interface (2 substeps):** Checks `None` / `Loopback(port)` (`150 ms` TCP timeout) / `Online` (`1500 ms` timeout; halts with `ERR_NO_LINK` if `--require-online`).
  - **PostDelay:** Waits `post_delay_seconds × 60` ticks (default `5 s` = `300` ticks; `0` if `quick_boot`), then boots according to `BootPriority`: `ShellFirst` (default; `sys://bin/sh.lua`), or `DesktopFirst` (`sys://bin/desktop.lua`), automatically provisioning `sys://` from `rom://factory/` on first boot and halting into Recovery/BIOS options if `sys://` fails integrity verification.
- **Aegis BIOS Setup (`user/.bios_setup.json`):** 4 tabs (`DpadLeft`/`DpadRight`, confirm with `ActionA`/`Start`): `SystemSpecs`, `BootOptions` (`boot_priority`, `post_delay_seconds` `0/1/2/3/5`, `quick_boot`), `AudioSettings` (`master_volume_pct` `100/75/50/25/0`), and `ExitAndBoot` (Boot Shell `sys://`, Boot Desktop `sys://`, Boot Recovery Environment `rom://recovery/`, Repair OS, Restore Factory Image with confirmation, Firmware Diagnostics, Reboot).
- **Kernel Panic (RSOD) Fault Codes (`firmware/panic.rs`):**
  - `ERR_LUA_TRAP` (`LuaException`)
  - `ERR_CYCLE_WATCHDOG` (`InstructionBudgetExhausted`)
  - `ERR_HEAP_EXHAUSTED` (`MemoryCeilingExhausted` — formats active VM heap ceiling dynamically in MiB)
  - `ERR_SUBSYSTEM_FAULT` (`NativeSubsystemFailure`)
  - `ERR_KERNEL_PANIC` (`HostPanic`)
  - **Triggers:** Unhandled root Olympus OS tick/render faults automatically transition the runtime into `ConsoleState::Panic { fault }`. Administrators can also trigger a controlled RSOD via `sys.panic([reason])` (`Capability::SystemAdmin`) or the shell command `panic [reason]`.

---

## 2. Hardware Specification

### 2.1 Master Clock, Unified Virtual Time & Execution Budget Architecture

AT-32 defines a host-independent **virtual execution economy** across three primary virtual execution domains:

| Component | Virtual Clock | Ratio to CPU | 60 Hz Accrual | 15 Hz Accrual | Default Carryover Cap | Boot Init Budget |
| :--- | ---: | :---: | ---: | ---: | ---: | ---: |
| **Logos K36 CPU** | `36,000,000 Hz` (`36 MHz`) | `1` | `600,000` | `2,400,000` | `4,800,000` (`2×` 15 Hz) | `2,400,000` |
| **Prisma VDP** | `24,000,000 Hz` (`24 MHz`) | `2/3` | `400,000` | `1,600,000` | `1,600,000` (`1×` 15 Hz) | `1,600,000` |
| **Euclid Spatial Coprocessor (SCP)** | `24,000,000 Hz` (`24 MHz`) | `2/3` | `400,000` | `1,600,000` | `1,600,000` (`1×` 15 Hz) | `1,600,000` |
| **Render CPU (`60 Hz` cadence)** | `36,000,000 Hz` (`36 MHz`) | `1` | `600,000` | — | `600,000` (`1×` 60 Hz) | `600,000` |
| **Render VDP (`60 Hz` cadence)** | `24,000,000 Hz` (`24 MHz`) | `2/3` | `400,000` | — | `400,000` (`1×` 60 Hz) | `400,000` |
| **Render SCP (`60 Hz` cadence)** | `24,000,000 Hz` (`24 MHz`) | `2/3` | `400,000` | — | `400,000` (`1×` 60 Hz) | `400,000` |

#### Core Constants & Scheduler Parameters

| Constant | Module | Exact Value | Notes |
| :--- | :--- | :--- | :--- |
| `VIRTUAL_TIME_TICKS_PER_SEC` | `hw::clock`, `metering` | `9,000,000,000` | Unified ninth-nanosecond virtual timebase (`9` ticks/ns; `250` ticks/CPU cycle) |
| `MASTER_CLOCK_HZ` | `hw::clock`, `metering` | `36,000,000 Hz` | Authoritative Logos K36 CPU virtual clock |
| `VDP_CLOCK_HZ` / `SCP_CLOCK_HZ` | `hw::clock`, `metering` | `24,000,000` / `24,000,000 Hz` | Prisma VDP (`2/3`) and Euclid SCP (`2/3`) clocks |
| `DEFAULT_GUEST_TICK_HZ` / `SIMULATION_HZ` | `hw::clock` | `60 Hz` | Default guest simulation callback cadence (`at32_tick`) |
| `VIRTUAL_RENDER_HZ` | `at32-script::metering` | `60 Hz` | Fixed virtual render cadence (`VIRTUAL_RENDER_STEP_TICKS = 150,000,000`) |
| `SIM_STEP` / `WATCHDOG_HARD_CLAMP` | `hw::clock` | `16,667 µs` | Host tick deadline (`1/60 s`) |
| `WATCHDOG_SOFT_WARN` | `hw::clock` | `14 ms` | Host tick latency soft warning threshold |
| `HOOK_INSTRUCTION_STEP` | `at32-script::metering` | `100` instructions | Default Rust `LUA_MASKCOUNT` hook cadence (benchmarked vs `500` and `50`) |
| Max catch-up ticks / frame | `hw::clock` | `5` ticks | Spiral-of-death accumulator clamp (`sim_step * 5`) |

#### Unified Virtual Time & Fractional Remainder Preservation
- All processor budgets derive from one authoritative virtual time delta expressed in ninth-nanoseconds (`VIRTUAL_TIME_TICKS_PER_SEC = 9,000,000,000`). Every AT-32 clock and cadence (`1 ns`, `15/30/60/120/144 Hz`, `15/24/36 MHz`) divides this base cleanly.
- Each [`DomainBudget`](../crates/at32-script/src/metering.rs) (and [`VirtualClock`](../crates/at32-core/src/hw/clock.rs)) accrues via exact 128-bit integer arithmetic (`num = elapsed_ticks * clock_hz + fractional_rem`; `whole = num / 9_000_000_000`; `fractional_rem = num % 9_000_000_000`).
- Preserving `fractional_rem` guarantees zero rounding drift: identical elapsed virtual time produces identical theoretical CPU, VDP, SCP, and Render accrual regardless of how the host scheduler subdivides intervals (`1 Hz`, `15 Hz`, `30 Hz`, `60 Hz`, `120 Hz`, `144 Hz`, or `1000 Hz`).

#### Lua VM Bytecode Execution & Rust Instruction Metering
- **Important architectural distinction:** Guest Lua source code is compiled internally into **Lua 5.4 VM bytecode** and interpreted by the embedded Lua C runtime. AT-32's Rust count hook (`at32_cycle_hook`, installed via `lua_sethook(..., LUA_MASKCOUNT, step)`) meters interpreted Lua VM instructions in **virtual accounting units** (1 unit per interpreted VM instruction, checked in batches) — it provides deterministic virtual resource accounting, **not** cycle-accurate physical emulation of a 36 MHz silicon CPU.
- **Hook granularity & adaptive partial-batch clamping:** Default `HOOK_INSTRUCTION_STEP` is `100` instructions (chosen via comparative benchmarking of `500` vs `100` vs `50` instructions as the optimal trade-off between 5× tighter exhaustion detection and low ARM/SBC hook overhead). When remaining CPU budget falls below `hook_step`, the hook automatically narrows the thread's `LUA_MASKCOUNT` step to `remaining.min(hook_step)` so Lua cannot execute an extra full batch past exhaustion. On exhaustion, the hook arms at `count = 1` so `pcall` cannot bypass exhaustion until new budget accrues. Coroutines inherit per-thread hook counts accurately via `lua_gethookcount`, and attached debuggers (`LUA_MASKLINE`) are preserved.
- All CPU-side charges (Lua VM instructions and native CPU API costs) flow through one centralized accounting interface (`VmState::charge_cpu` / `charge_native_cycles`).

#### Independent 60 Hz Render Budget Domain
- Rendering (`at32_render(alpha)`) runs against three dedicated render budgets (`render_cpu`, `render_vdp`, `render_scp`) that accrue from clamped virtual time at a fixed **60 Hz virtual render cadence** — never from raw host presentation call counts.
- `HostRunner` invokes `LuaVm::render_on_cadence(alpha)`:
  - **High-refresh hosts (`120 Hz`, `144 Hz`):** May present repeated/re-composited frames smoothly between 60 Hz virtual slots (`render_on_cadence` returns `Ok(false)`), recorded in host telemetry as `repeated_presentation_frames`, without minting additional guest render resources.
  - **Low-refresh hosts (`30 Hz`):** Render carryover caps are `2×` one 60 Hz slice (`1,200,000` CPU / `800,000` VDP / `500,000` SCP), so `30 Hz` hosts accrue the exact same per-second render allowance as `60/120/144 Hz` hosts while still bounding stalls/skipped frames.
  - **Strict Simulation Isolation:** Entering `render()` switches `VmState::in_render = true` (zero loss of simulation telemetry) and isolates CPU, VDP, **and** SCP render consumption from simulation budgets.

#### Carryover, Lifecycle States & Process Isolation
- **Bounded Carryover:** Simulation caps (`4.8M` CPU / `1.6M` VDP / `1.0M` SCP) accommodate both 60 Hz and 15 Hz scheduler slices and boot initialization with zero accidental clamping loss, while preventing unlimited idle accumulation.
- **VM Lifecycle States (`VmLifecycleState`):**
  - `Active`: Accrues simulation and render budgets normally.
  - `Paused` / `Suspended` / `Inactive`: Retains existing bounded budget and accrues `0` cycles; resuming grants no bonus burst.
  - `Terminated`: Zeroes all budgets, disables accrual, and releases VM/accounting state on process teardown.
- **Process-Level Isolation (`host/process.rs`):** Every spawned child VM receives explicit proportional caps (`cpu_cap = 2 * cycle_quota`, `vdp_cap = 2/3 * cpu_cap`, `scp_cap = 2/3 * cpu_cap`) and fair round-robin budget division without floor inflation (`sum(child_accruals) <= total_budget`). Terminated processes release their VM state; restarted processes initialize under standard boot rules.

#### Budget Exhaustion Semantics
- **CPU (`Logos K36`):** Exhaustion in `at32_cycle_hook` or `charge_native_cycles` raises a Lua runtime error (`AT-32 Virtual Cycle Budget Exhausted` / `AT-32 Virtual Render Cycle Budget Exhausted`).
- **Prisma VDP (`24 MHz`) & Euclid SCP (`24 MHz`):** Operations perform **preflight cost checks** before mutating VRAM planes, textures, VFS exports, entities, or map chunks. Insufficient budget raises a Lua runtime error (`Prisma VDP 24 MHz ... Cycle Budget Exhausted` / `SCP 24 MHz ... Cycle Budget Exhausted`) while leaving graphics/world state unmodified.
- **Fault Handling:** In Olympus OS, shell/desktop errors are logged (fatal kernel panics enter RSOD `ERR_CYCLE_WATCHDOG`), and isolated child VMs transition to `Crashed` (or restart if `restart_on_crash` is enabled).

#### Standardized Native Operation Accounting Policy

Native costs are deterministic functions of work performed (bytes, pixels, vertices, entities, entries) — never host wall-clock duration. CPU-side command setup and co-processor work are billed separately without double-counting. Waiting on asynchronous host I/O or network requests (`net.poll` while `"pending"`, `net.udp_recv` when empty, `ipc.recv` when empty) charges **0 native cycles** (treated as asynchronous suspension); CPU cycles are charged only for request preparation, serialization, and response handling.

| Domain | Native API Function(s) | Deterministic Accounting Formula |
| :--- | :--- | :--- |
| **CPU (`36 MHz`)** | Lua VM bytecode execution | `1` unit per VM instruction (`HOOK_INSTRUCTION_STEP = 100`, adaptive partial-batch clamping) |
| **CPU** | `memory.read_u8/16/32`, `write_u8/16/32`, `get_info` | `2` |
| **CPU** | `memory.allocate` / `memory.free` | `12` / `8` |
| **CPU** | `memory.read_block`, `write_block`, `copy` | `4 + len / 4` |
| **CPU** | `fs.read` / `fs.write` / `fs.append` | `16 + bytes / 16` |
| **CPU** | `fs.list` / `fs.copy` (recursive) | `12 + entries * 4` / `24 + entries * 8 + total_bytes / 16` |
| **CPU** | `fs.delete`, `mkdir`, `rmdir`, `move`, `stat`, `mounts` / `fs.exists` | `12` (`stat`/`mounts`: `8`, `move`: `16`) / `4` |
| **CPU** | `net.resolve`, `http_get`, `http_post`, `udp_send`, `transcode` | Request prep: `16..64 + payload_bytes / 16`; `net.poll`: **`0` while pending**, `16 + body / 16` on completion; `udp_recv`: **`0` if empty**, `8 + len / 16` on packet |
| **CPU** | `audio.play_sfx`, `play_note` / `play_music` / `push_pcm` | `8` / `24 + bytes / 32` / `8 + samples / 16` |
| **CPU** | `term.write`, `term.print` / `term.clear` | `4 + len / 8` / `16` |
| **CPU** | `proc.list` / `proc.spawn` / `ipc.send` / `ipc.recv` | `8 + count * 4` / `32` / `8 + len / 16` / **`0` if empty**, `8 + len / 16` on message |
| **CPU** | `sys.gc` / `unpack_slib`, `package_read` / `pack_sapp`, `package_extract` / `sapp_info`, `package_info`, `package_verify` / `disassemble_luab`, `decompile_luab` | `64` / `32 + bytes / 16` / `64 + bytes / 8` / `24 + bytes / 32` / `32 + bytes / 32` |
| **VDP (`24 MHz`)** | `vdp.to_shadow`, `to_highlight`, `to_base`, `tone`, `set/get_plane1_pixel` | `2` (`vdp.get_palette_rgb`: `4`, `vdp.free_texture`: `4`) |
| **VDP** | `vdp.fill_rect`, `fill_rect_dither`, `clear_rect`, `clear_plane1` | `8 + (w * h) / 4` (`clear_plane1`: `16 + WORLD_PIXELS / 4`) |
| **VDP** | `vdp.draw_rect` / `vdp.draw_panel` | `8 + 2 * (w + h)` / `12 + (w * h) / 4` |
| **VDP** | `vdp.draw_glyph` / `vdp.draw_text` | `8 + (64 * min(scale, 8)^2) / 4` / `8 + chars * max(8, (64 * scale^2) / 8)` |
| **VDP** | `vdp.draw_sprite` | `16 + max(1, (w * h * min(scale, 16)^2) / 4)` |
| **VDP** | `vdp.draw_image`, `draw_thumbnail`, `draw_image_rect` / `draw_cursor` | `16 + (drawn_w * drawn_h) / 4` / `16 + (w * h) / 8` |
| **VDP** | `vdp.clear_zbuffer` / `vdp.load_texture` | `16 + z_pixels / 8` / `16` CPU + `32 + pixels / 2` VDP |
| **VDP** | `vdp.draw_tri` / `draw_tri_tex` / `draw_quad_tex` / `draw_line_z` | `24 + area / 4` / `32 + area / 2` / `48 + area / 2` / `12 + len / 2` |
| **VDP** | `vdp.project_verts` | `8 + 2 * vertex_count` |
| **VDP** | `vdp.convert_image` / `vdp.save_image` | `32 + pixels / 2 + (dither ? pixels / 4 : 0)` VDP + `16 + bytes / 16` CPU |
| **VDP** | `vdp.draw_video_frame` / `media.render` *(on frame blit)* | `32 + (vw * vh) / 4` / `24 + (dw * dh) / 4` |
| **SCP (`24 MHz`)** | `entity.spawn` / `despawn` / `set_pos` / `get_pos` / `is_valid`, `get_kind`, `count` | `16` / `12` / `8` / `4` / `2` |
| **SCP** | `entity.find_in_radius` / `entity.find_in_rect` | `16 + search_span / 16 + results * 2` |
| **SCP** | `map.set_focus` / `set_tile` / `get_tile`, `is_solid`, `get_height`, `is_resident`, `get_stage` / `get_resident_count` | `16 + (2*r + 1)^2 * 4` / `8` / `4` / `2` |
| **Unmetered (Justified)** | `input.*`, `sys.uptime`/`tick`/`cycles_remaining`/`cycle_info`, `vdp.set_camera`/`plane_opacity`, `audio.set_volume`, `term.get_size`/`is_visible`, `dbg.*` | `0` native cycles — O(1) state/register reads, control toggles, or host diagnostics (Lua VM call instruction metering still applies) |

#### Separated Virtual Accounting vs. Host Performance Telemetry
- `SystemMonitor::snapshot()` produces [`VmHealthSnapshot`](../crates/at32-core/src/host/monitor/metrics.rs) with two strictly separated sections:
  - **`virtual_budget` (`VirtualBudgetTelemetry`):** Per-domain (`cpu`, `vdp`, `scp`, `render_cpu`, `render_vdp`, `render_scp`) `clock_hz`, `available`, `accrued`, `total_accrued`, `consumed`, `total_consumed`, `remaining`, `carryover`, `cap`, `clamped`, `peak_consumed`, `avg_consumed`, `exhaustion_count`, `exhausted`, plus `virtual_time_ms` and `hook_instruction_step`. Identical workloads report identical values across fast and slow hosts.
  - **`host_performance` (`HostPerformanceMetrics`):** Physical host delivery metrics — `wall_tick_duration_ms`, `avg_tick_duration_ms`, `max_tick_duration_ms`, `scheduler_overruns`, `render_deadline_misses`, `repeated_presentation_frames`, `actual_presentation_fps`, and `async_wait_ms`. Host performance limitations are reported here without altering virtual clocks or guest resource budgets.


### 2.2 Physical Memory Map, Bus Rules & MMIO Registers

#### Top-Level 32-Bit Physical Address Space (`hw/bus/map.rs`)

| Address Range | Partition | Capacity | Access / Privilege |
| :--- | :--- | :--- | :--- |
| `0x0000_0000 .. 0x0007_FFFF` | Kernel / BIOS Reserved SysRAM | `512 KiB` | `KERNEL_RW` (`PrivilegeLevel::Kernel`) |
| `0x0008_0000 .. 0x01FF_FFFF` | Application Working SysRAM | `31.5 MiB` (`32 MiB` total) | `APPLICATION_RW` (`PrivilegeLevel::Application`) |
| `0x0200_0000 .. 0x02BF_FFFF` | Dedicated Prisma VDP VRAM Window | `12 MiB` | `APPLICATION_RW` |
| `0x0300_0000 .. 0x03FF_FFFF` | Hardware MMIO Registers | `16 MiB` | `APPLICATION_RW` (per-register R/W) |
| `0xFF00_0000 .. 0xFFFF_FFFF` | Aegis Firmware / BIOS ROM Window | `16 MiB` | `KERNEL_RO` (reads `0xFF`) |

Unmapped gaps (`0x02C0_0000..0x02FF_FFFF` and `0x0400_0000..0xFEFF_FFFF`) fault with `MemoryFault::UnmappedAddress`.

#### VRAM Bus Sub-Regions (`0x0200_0000 .. 0x02BF_FFFF`)
- `0x0200_0000` (`34,560 B`): `VRAM_PLANE1_FRONT` | `0x0200_8700` (`34,560 B`): `VRAM_PLANE1_BACK` (ends `0x0201_0DFF`)
- `0x0202_0000` (`311,040 B`): `VRAM_PLANE2_INDICES` | `0x0206_BF40` (`38,880 B`): `VRAM_PLANE2_MASK` (ends `0x0207_571F`)
- `0x0208_0000` (`311,040 B`): `VRAM_PLANE3_INDICES` | `0x020C_BF40` (`38,880 B`): `VRAM_PLANE3_MASK` (ends `0x020D_571F`)
- `0x020E_0000` (`1,048,576 B` = `1 MiB`): `VRAM_TILE_BANK` (ends `0x021D_FFFF`; bus dispatch addresses `tile_id = off / 256, pixel = off % 256`)

#### Hardware MMIO Registers (`0x0300_0000`, `256 B` per subsystem)

| Subsystem Base | Offset | Register | Size / Access | Semantics |
| :--- | :--- | :--- | :--- | :--- |
| **SYS** `0x0300_0000` | `0x00` / `0x04` / `0x08` / `0x0C` | `CYCLE_COUNT` / `CYCLE_BUDGET` / `TICK_COUNT` / `SIM_HZ` | `u32` R | Telemetry (note: MMIO compat budget/Hz report `2_400_000` / `15`) |
| **SYS** `0x0300_0000` | `0x10` | `REG_SYS_RESET` | `u32` W | Writing `0xDEAD_DEAD` requests soft reset |
| **VDP** `0x0300_0100` | `0x00`..`0x02`, `0x03` | `PLANE{1,2,3}_OPACITY` (`0..15`), `ACTIVE_PLANE` (`1..3`) | `u8` RW | Presentation plane controls |
| **VDP** `0x0300_0100` | `0x04` / `0x08`, `0x0C` / `0x0E` | `CAM_X` / `CAM_Y` (`i32` RW), `SHAKE_X` / `SHAKE_Y` (`i16` R) | RW / R | Camera & active shake offsets |
| **VDP** `0x0300_0100` | `0x10` / `0x12` | `STATUS` (bit 0 VBlank), `SCANLINE` (`0..431` active, `432..524` blank) | `u16` R | Bus dispatch reports `1` / `432` |
| **APU** `0x0300_0200` | `0x00`..`0x02`, `0x04` | `MASTER` / `SFX` / `MUSIC` volume (`0..100` RW), `ACTIVE_VOICES` (R bitmask) | `u8` | Audio mixer registers |
| **INPUT** `0x0300_0300` | `0x00` / `0x02`, `0x04` / `0x06`, `0x08` | `P0_BUTTONS` / `P1_BUTTONS` (`u16` R), `PTR_X` / `PTR_Y` (`i16` R), `PTR_DOWN` (`u8` R) | R | `PTR_DOWN`: bit 0 L, bit 1 R, bit 2 M |
| **SCP** `0x0300_0400` | `0x00` / `0x04` / `0x08` | `ACTIVE_ENTITIES` / `MAX_ENTITIES` (`512`) / `RESIDENT_CHUNKS` | `u32` R | Co-processor counters |

#### Bus Rules, Partition Allocators, Domain Managers & Lua Heap Ceilings
- **Endianness & Alignment:** Little-endian. `Byte` (1 B) unaligned; `HalfWord` (2 B) requires `addr & 1 == 0`; `Word` (4 B) requires `addr & 3 == 0`. Fault check order: `MisalignedAccess` → `UnmappedAddress` → `ReadOnlyViolation` → `PrivilegeViolation`.
- **SysRAM Partitioned Allocators (`hw/bus/ram.rs`):** Both partitions share the single `32 MiB` guest SysRAM backing array (strictly separate from Prisma VDP's dedicated `12 MiB` VRAM) under independent allocation authorities:
  - **Kernel Partition (`512 KiB`, `0x0000_0000 .. 0x0007_FFFF`):** Managed by `KernelRamAllocator` with 9 attributed categories (`kernel_core`, `process_management`, `scheduler`, `ipc`, `system_services`, `filesystem`, `hardware_state`, `reserved`, `other`), optional guard words, free-block coalescing, high-water peak tracking, and `PrivilegeLevel::Kernel`-only enforcement. Host-side Rust `Vec`/`HashMap` heap allocations are never counted as guest Kernel RAM.
  - **Application Partition (`31.5 MiB`, `0x0008_0000 .. 0x01FF_FFFF`):** Managed by `SystemRam` with 4-byte alignment, coalescing free blocks, `((gen << 16) | slot)` generational handles (preventing stale handles and double-free reuse across wrap-around), per-process ownership & quota enforcement (`create_owned_memory_bridge`), and automatic reclamation (`free_by_owner`) on process exit, termination, or crash.
- **Subsystem Domain Managers (`VramManager`, `RomManager`):**
  - **Dedicated VRAM (`12 MiB`):** Pre-registers Plane 1 (`69,120 B`), Plane 2 (`349,920 B`), Plane 3 (`349,920 B`), and Resident Tile Bank (`1 MiB`) as overlap-protected fixed regions (`1,817,536 B` total) plus a dynamic coalescing allocator above `0x021E_0000`, keeping host backing bytes distinct from logical guest VRAM occupancy.
  - **ROM (`16 MiB` Aegis Firmware / BIOS Window):** Immutable mapping telemetry (`image_bytes`, `mapped_bytes`, `resident_bytes`, `unmapped_bytes`, `sections`) plus live `rom_access_violations` tracking on read-only/privilege faults.
- **Memory Pressure Thresholds:** Kernel `>= 70%` Warning / `>= 85%` Critical; Application SYSRAM `>= 85%` Warning / `>= 95%` Critical. Crossing a threshold raises telemetry alerts in Argus without automatically terminating applications.
- **Lua Heap Ceilings & GC (Host-Backed, Distinct from Guest SYSRAM):** Enforced per VM by custom C allocator (`at32_lua_alloc`, triggering `LUA_ERRMEM` on breach) with Lua 5.4 Generational GC (`minormul = 15`, `majormul = 25`):
  - **BIOS Baseline Heap:** `4 MiB` (`DEFAULT_LUA_HEAP_LIMIT = 4,194,304 B`; validated during POST Stage 0 up to `8 MiB`)
  - **Olympus OS Workstation VM:** `30 MiB` (`OS_HEAP_LIMIT = 31,457,280 B`; allocated post-boot inside `start_operating_system()`)
  - **Isolated Child VM (`launch_child_process` / `proc.spawn`):** default `2 MiB` (configurable via manifest/request `memory_limit`, minimum `256 KiB`)

### 2.3 Euclid Spatial Streaming Coprocessor (SCP) & Generational Entity Table

- **Chunk Cache:** Up to `64` resident chunks (`MAX_RESIDENT_CHUNKS = 64`), each `16 × 16` tiles (`256` tiles; `TILE_SIZE = 12 px`, `CHUNK_PIXELS = 192 px`). Default `stream_radius = 2` (clamped `1..=3` in `world.set_focus`, streaming `3×3` to `7×7` chunks).
- **`MapChunk` Binary Layout (`1,544 bytes`, SoA):**
  - `cx: i32`, `cy: i32`
  - `ground: [u16; 256]` (layer `0`)
  - `overlay: [u16; 256]` (layer `1`)
  - `collision: [u8; 256]` (bit `0x01` = solid; unloaded chunks report `is_solid() == true`)
  - `height: [u8; 256]` (unloaded chunks report `0`)
- **6-Stage Lifecycle (`ChunkStage`):** `"unloaded"`, `"queued"`, `"loading"`, `"ready"`, `"resident"`, `"evicting"`. Background worker thread `"at32-streaming-coprocessor"` loads queued chunks asynchronously; staging commits occur deterministically at `commit_tick_boundary(tick)`.
- **Deterministic Eviction Policy (when resident count `>= 64`):**
  1. Furthest Chebyshev distance `max(|cx - fcx|, |cy - fcy|)` from focus chunk
  2. Smallest `last_accessed_tick` (LRU)
  3. Smallest `insertion_seq` (FIFO)
  4. Lexicographically smallest `(cx, cy)`
- **Generational Entity Table:**
  - Capacity: `1,024` total entity slots (`MAX_ENTITIES = 1024`), `256` AI slots (`MAX_AI_ENTITIES = 256`).
  - Handle encoding: `{ id: u16, gen: u16 }` packed into 32 bits as `packed = (id << 16) | gen`. Generation starts at `1` and increments on despawn (skipping `0`). Stale handles fail `is_valid()` and return `nil`/`false`.
  - Record fields: `kind: u16`, `is_ai: bool`, `persistent: bool`, `x: f32`, `y: f32`, `vx: f32`, `vy: f32`, `health: i16`, `max_health: i16`, `chunk_coord: (i32, i32)`.
  - Chunk eviction despawns non-persistent entities in the evicted chunk while preserving `persistent == true` entities.
  - Spatial queries (`find_in_radius`, `find_in_rect`) use per-chunk spatial buckets when the query spans `<= 25` chunks, falling back to a 1,024-slot scan for larger regions.
- **Euclid SCP Rev 2.0 Hardware Standard (`24 MHz` — MMIO `0x0300_0400..0x0300_04FF`):**
  - **Clean Hardware Boundary:** **Prisma VDP (`vdp.*`)** owns all visual pixel buffers, the 256 persistent OAM sprite slots (`vdp.sprite.*`, up to `128×128`), and the 2,048-slot tile bank + 2 tilemap layers (`vdp.tile.*`). **Euclid SCP (`scp.*`)** owns spatial math, resampling, transforms, scanline warps, queries, and vector/math ALUs. Cycle charges are split accurately between VDP (pixel writes/VRAM) and SCP (spatial math/transforms).
  - **Anti-Moiré S144 Linear-RGB Resampler:** Precomputed 144-entry sRGB→linear LUT + 32 KiB RGB555→S144 reverse LUT. Exact box/area downscaling eliminates dither moiré on `.simg` thumbnails, `.svid` video frames, and `media.render` (default `"auto"`; optional `"smooth"` / `"crisp"`).
  - **Region Blit-Scroll & Resampled Copy:** `scp.set_scaler_mode(mode, [redither])`, `scp.get_scaler_mode()`, `scp.blit_scroll(plane, x, y, w, h, dx, dy, [fill_pal])`, `scp.blit_rect(src_p, sx, sy, sw, sh, dst_p, dx, dy, [dw], [dh], [opts])`.
  - **Transform & 432-Line HDMA Scanline Unit:** `scp.transform.{image, plane}` (2D affine & 3×3 homography) and `scp.scanline.{set, set_range, enable, apply, clear}` (`REG_SCP_SCANLINE_CTRL = 0x20`).
  - **Spatial, Vector & OS Assist ALUs:** `scp.math.{transform_points2d, transform_verts3d, project_verts, frustum_cull_spheres, mat4_mul, quat_slerp, vec_batch_dot}`, `scp.query.{hit_test_rects, occlude_rects, ray_vs_aabb, ray_vs_tri}`, and `scp.draw.{polyline, fill_poly, flood_fill}`. Live op telemetry is exposed via `REG_SCP_ALU_OPS_LAST` (`0x24`).
  - **Rev 2.0 MMIO Registers:** `0x00` `ACTIVE_ENTITIES`, `0x04` `MAX_ENTITIES` (`1024`), `0x08` `RESIDENT_CHUNKS`, `0x0C` `REVISION` (`0x0002_0000`), `0x10` `ACTIVE_SPRITES`, `0x14` `MAX_SPRITES` (`256`), `0x18` `MAX_TILES` (`2048`), `0x1C` `SCALER_MODE` (R/W), `0x20` `SCANLINE_CTRL` (R/W), `0x24` `ALU_OPS_LAST` (R).

### 2.4 Prisma VDP (2D Compositor, Palette/LUT, Fonts, Tiles & 3D Rasterizer)

All VRAM planes store **8-bit S144 palette indices (`0..143`)**. Index `0` is an opaque Slate color — transparency on Planes 2 and 3 is carried exclusively by a dedicated **1-bit LSB-first opacity mask** (`1 = opaque`, `0 = transparent`).

#### VRAM Surfaces & Z-Buffers

| Surface | Dimensions | Format & Buffering | Exact Size |
| :--- | :--- | :--- | :--- |
| **Plane 1** (`WorldPlane`) | `240 × 144` (3× upscaled) | 8-bit S144, unmasked, Double-Buffered (`front` + `back`), init `40` | `69,120 B` (`67.5 KiB`) |
| **Plane 2** (`DetailPlane`) | `720 × 432` | 8-bit S144 (`311,040 B`) + 1-bit mask (`38,880 B`), Double-Buffered (`front` + `back`) | `699,840 B` (`~683.4 KiB` total; `349,920 B` / buf) |
| **Plane 3** (`InterfacePlane`) | `720 × 432` | 8-bit S144 + 1-bit mask, Immediate single-buffered (`buffer` sampled directly) | `349,920 B` (`~341.7 KiB`) |
| **Plane 1 Z-Buffer** | `240 × 144` | `u16` monotonic depth (cleared to `0xFFFF` / `65535`) | `69,120 B` (`67.5 KiB`) |
| **Plane 2 Z-Buffer** | `720 × 432` | `u16` monotonic depth (cleared to `0xFFFF` / `65535`) | `622,080 B` (`607.5 KiB`) |
| **Resident Tile Bank** | Up to `2,048` tiles (`12×12` def or `16×16`) | 6-bit S48 (`0..47`) + 1-bit mask (`tile 0` = empty void) | Up to `~324 KiB` (`12×12`) or `~576 KiB` (`16×16`); `1 MiB` bus window |
| **S144 Palette & Remap LUTs** | `144` RGB + `23,328` LUT entries | `S144_PALETTE` (`432 B`) + `PaletteRemapLut` (`7,776 B`) + `ExtendedPaletteRemapLut` (`23,328 B`) | `31,536 B` (`~30.8 KiB`) |
| **3D Resident Textures** | Dynamic 1-based slots | S144 indices + optional 1-bit mask | Dynamic heap/VRAM headroom (within `12 MiB` VRAM architecture) |
| **Host Scanout Buffer** | `720 × 432` | RGBA32 (`alpha = 255`) | `1,244,160 B` (`~1.19 MiB`) |

#### S48 / S144 Palette & Remapping LUT
- **Three Tone Tiers (`144` colors total):**
  - `0..47` **Base Tier** (`TONE_BASE = 0`) — authorable S48 baseline.
  - `48..95` **Shadow Tier** (`TONE_SHADOW = 1`) — cool atmospheric shadow shift (`(idx % 48) + 48`).
  - `96..143` **Highlight Tier** (`TONE_HIGHLIGHT = 2`) — warm radiance shift (`(idx % 48) + 96`).
- **Base S48 Groups (`0..47`):**
  - `0..3` Slate (`#171A24`..`#606B70`) | `4..7` Stone (`#302B2A`..`#81735E`) | `8..11` Earth (`#382E2A`..`#9A7956`) | `12..15` Moss (`#293B32`..`#82916A`)
  - `16..19` Crimson (`#682D3B`..`#F18476`) | `20..23` Amber (`#78412F`..`#F4B65E`) | `24..27` Verdant (`#315B3C`..`#A0D783`) | `28..31` Azure (`#245D68`..`#9ADBD0`)
  - `32..35` Arcane (`#303B68`..`#C0C8EB`) | `36..39` Rose (`#783B56`..`#F1B6C7`)
  - `40..47` Neutrals: `40` `COLOR_VOID_BLACK` (`#0D0E12`), `41` Deep Charcoal (`#252831`), `42` Gunmetal (`#3A3E46`), `43` Stone Gray (`#62666D`), `44` Silver Gray (`#92969A`), `45` Pale Slate (`#C1C3BE`), `46` Warm Parchment (`#E5DFC9`), `47` White (`#FFF8E8`).
- **Special Indices:** `40` (`COLOR_VOID_BLACK`) is the default Plane 1 clear/fade backdrop. `88` (`Shadow Void Black`, `#050609`) is the universal pitch-black LUT Band `0` target and image letterbox fill. `143` (`Highlight White`, `#FFFFFF`) is pure white.
- **`ExtendedPaletteRemapLut` (`144 × 9 × 6 × 3 = 23,328 bytes`):**
  - **9 Brightness Bands (`0..8`):** `[0.0, 0.20, 0.38, 0.56, 0.75, 1.00, 1.25, 1.50, 1.80]`. Band `0` always resolves to `88`; Band `5` with Neutral tint / strength `0` is identity.
  - **6 Tint Categories (`0..5`):** `Neutral`, `Warm`, `Red`, `Green`, `Cool`, `Arcane`.
  - **3 Tint Strengths (`0..2`):** `None (0.0)`, `Subtle (0.5)`, `Strong (1.0)`.
  - Nearest S144 match uses weighted RGB distance `2·Δr² + 4·Δg² + 3·Δb²`.

#### World-Anchored 4×4 Bayer Dithering & Built-In Fonts
- **4×4 Bayer Matrix (`BAYER_4X4_INT`):** `[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]`.
  - Opacity `0..15`: `0` = invisible, `15` = solid, `1..14` covers pixel when `opacity > BAYER_4X4_INT[y % 4][x % 4]`.
  - World-anchored queries use Euclidean modulo (`rem_euclid(4)`) so dither patterns never swim during camera movement.
- **Built-In VDP Fonts (`font.rs`):** Two `8 × 8` 1-bit bitmap fonts (`1,024 B` each, 128 glyphs covering printable ASCII `32..126` plus custom icons at `1..8`, `11..15`):
  - `FontStyle::Bios` (`"bios"`, default) — classic 8×8 bitmap font.
  - `FontStyle::Ui` (`"ui"`, `"sans"`, `"crisp"`) — crisp 1 px sans-serif overrides for digits, letters, and punctuation.
  - *Implementation notes:* `vdp.draw_text` currently clamps `pal_idx` to S48 base indices `0..47` (values `>= 48` fall back to `47`); use `vdp.draw_glyph` for S144 indices `0..143`.

#### 5-Layer Compositor Pipeline & Presentation Effects
Each presented frame runs `VdpMemory::swap_all()` (copying `Plane 1 back → front` and `Plane 2 back → front`; Plane 3 is immediate) followed by:
1. **Screen Shake:** Adds deterministic 33.3 ms LCG shake offset (decaying linearly) to camera coordinates.
2. **Plane 1 Lighting (`240 × 144`):** Applies world-anchored Bayer illumination dither (`spread = 0.15`) and resolves through `ExtendedPaletteRemapLut`.
3. **3× Upscale & Layer Stack (`720 × 432`):**
   - **Plane 1** (3× integer nearest) with `plane_opacity[0]` (uncovered pixels fall back to `40`).
   - **Plane 2** (`front`, where mask = 1) with `plane_opacity[1]`.
   - **Plane 3** (`buffer`, where mask = 1) with `plane_opacity[2]`.
4. **Transitions / Wipes:** `HorizontalWipe`, `VerticalWipe`, or `MaskedDissolve` (16×16 procedural mask), filling masked regions with `global_fade_color` (progresses from fully masked at `t = 0` to fully revealed at `t = 1`).
5. **Global Fade:** `global_fade_level` (`0..15`) dithers `global_fade_color` (`0..47`, default `40`) over the full frame, then maps indices through `S144_PALETTE` to RGBA32.
- **Easing Curves:** `"linear"` (`t`), `"ease_in"` / `"easein"` (`t²`), `"ease_out"` / `"easeout"` (`t(2 - t)`), `"smooth"` (`t²(3 - 2t)`).

#### Hardware 3D Rasterizer (`at32-vdp::raster3d`)
- **Depth Encoding:** Camera-space `z` (clamped `>= 0.01`) encodes monotonically to `u16` via:
  $$\text{depth}_{16}(z) = \left\lfloor \frac{\max(z, 0.01)}{\max(z, 0.01) + 16.0} \times 65534 \right\rfloor \in [0, 65534]$$
  Z-buffers clear to `0xFFFF` (`65535`); depth test passes strictly when `z16 < zbuf[idx]`.
- **Winding & Back-Face Culling (`cull_ccw`):** Uses screen-space edge function `(cx - ax)(by - ay) - (cy - ay)(bx - ax)` (`+x` right, `+y` down). Degenerate triangles (`|area| < 1e-4`) are skipped. When `cull_ccw = true`, triangles with `area < 0` (screen-space **CW**) are culled and triangles with `area > 0` (screen-space **CCW**, matching front-facing right-handed Y-up geometry projected with `sy = half_h - cy * focal / cz`) are kept.
- **Perspective & UVs:** `draw_tri_tex` / `draw_quad_tex` interpolate `1/z`, `u/z`, `v/z` at pixel centers `(px + 0.5, py + 0.5)`. UV `(0, 0)` is top-left, `(1, 1)` is bottom-right. 1-bit texture mask bits of `0` discard the pixel without updating the Z-buffer.
- **Depth Fog:** When `z_end > z_start` and `z > z_start`, computes `t = clamp((z - z_start)/(z_end - z_start), 0, 1)` and attenuates `shade_band` by `round(t * band)` down toward Band `0` (`88`, pitch black).
- **`project_verts` Transform:** Takes a 1-based 16-element **row-major** `mat4` (affine top 3 rows `m[1..12]` applied; row 4 ignored) and flat `{x, y, z, ...}` array; projects `cz >= near_z` to `sx = half_w + cx * (focal / cz)`, `sy = half_h - cy * (focal / cz)` (vertices with `cz < near_z` emit `sx = 0, sy = 0, cz`).
- **Plane 1 vs Plane 2 3D Rendering Mechanics:**
  - **Plane 1 (`240×144`, unmasked):** Renders into `plane1_world.back` using `z_plane1` (`240×144`), then swaps `back → front` on scanout (`3×` upscaled and subject to Plane 1 ambient lighting). Default `vdp.project_verts` parameters (`half_w = 120, half_h = 72, focal = 160`) target Plane 1.
  - **Plane 2 (`720×432`, 1-bit masked):** Renders into `plane2_detail.back` using `z_plane2` (`720×432`), then swaps `back → front` on scanout. Every Z-passing pixel (including `draw_tri`, `draw_tri_tex`, `draw_quad_tex`, and `draw_line_z`) sets both `indices[y * 720 + x]` and the 1-bit LSB-first opacity mask (`mask[pi >> 3] |= 1 << (pi & 7)`). Calling `vdp.clear_rect(0, 0, 720, 432, 2)` clears Plane 2's mask to `0` (transparent) so Plane 1 shows through behind 3D geometry. When projecting for Plane 2, pass `half_w = 360, half_h = 216` (and e.g. `focal = 480`) to `vdp.project_verts`.
  - **Plane 3 (`720×432`, UI):** Has **no** Z-buffer — if `plane` is omitted while `vdp.get_target_plane()` is `3` (the default), 3D calls route to **Plane 2** (`back`). Always pass `plane = 1` or `2` explicitly when mixing 3D and UI.
  - **Opacity on 3D primitives:** Keep `opacity = 15` for solid 3D geometry (the 3D surface plotter compares `BayerDither::sample_offset` `[-0.5, +0.4375]` against `opacity / 15.0`, so `opacity >= 8` renders 100% solid and `opacity == 0` still plots 50% of pixels).

### 2.5 Syrinx Audio Processing Unit (APU)

- **Sample Rate & Format:** `22,050 Hz` (`SAMPLE_RATE = 22050.0`, `NYQUIST_FREQ = 11,025 Hz`), internal stereo `f32` mixed to interleaved 16-bit signed stereo (`i16`). Host output bridges via a cache-line-padded lock-free `4,096`-frame SPSC ring buffer (`~186 ms`, target latency `551` frames / `~25 ms`) with batched consumer atomics and an adaptive linear resampler (`±0.05%` drift compensation) supporting `F32`, `I16`, `I32`, and `U16` DACs.
- **8 Identical Dual-Oscillator PSG Voices (`NUM_VOICES = 8`):**
  - **Voices `0..5` (6 channels):** Music / Sequencer (`music_volume`, paused by `audio.pause_music()`).
  - **Voices `6..7` (2 channels):** SFX (`sfx_volume`) with priority-aware voice stealing (`priority: 0..255`; prefers idle voice `6` then `7`, steals lower priority or alternates round-robin on tie; rejects if lower priority than both active voices).
  - **6 Waveforms (`WaveType`):** `Sine`, `Triangle`, `Sawtooth`, `Square` (duty `0.1..0.9`, default `0.5`), `Noise` (16-bit Galois LFSR, seed `0xACE1`, tap `0xB400`), `MetallicNoise` (15-bit LFSR feedback `bit0 ^ bit6`).
  - **Per-Patch Synthesis Features (`Patch`):** Optional dual-oscillator `wave_type_2` + `mix`, `AdsrEnvelope` (`attack`, `decay`, `sustain_level`, `release`, min `1 ms`), `PitchSweep`, `LfoSettings` (vibrato + tremolo), `RingMod`, `saturation` (`tanh` overdrive `> 1.0`), and `bit_depth` quantization (`< 16`).
- **Stereo Echo & Master Limiter:** `ECHO_BUFFER_SIZE = 11,025` stereo frames (`0.5 s`; default delay `5,512` frames `~0.25 s`, feedback `0.25`). Master bus applies soft-knee `tanh` limiting above `|sample| > 0.85`.
- **Dedicated PCM Streaming Ring Buffer (Separate from the 8 PSG Voices):**
  - Capacity: `PCM_RING_BUFFER_SIZE = 16,384` stereo frames (`~743 ms` at `22,050 Hz` / `~1.48 s` at `11,025 Hz`), mixed additively after echo and scaled by `pcm_volume`.
  - Accepts `11,025 Hz` stereo (`f32`, unsigned `u8` with `128` silence, or signed `i16 LE` — 2:1 linearly upsampled) and native `22,050 Hz` stereo (`i16 LE`).
- **5 Built-In Standard SFX Patches (`audio.play_sfx`):**
  - `"hit"` (Melee Strike), `"crit"` (Critical Cleave), `"player_hurt"` (Player Hurt), `"spark"` (Arcane Spark), `"potion"` (Potion Chime).
- **`.lpsq` Sequencer Binary Format (`at32-apu/src/lpsq/`):**
  - **Header (`32 B`, LE):** magic `b"LPSQ"`, `version = 0x0100`, `ticks_per_second` (def `60`), `voice_count` (def `6`), `preset_count` (`<= 64`), `event_count` (`<= 65,536`), `loop_start_tick`, `loop_end_tick`, `total_ticks`, 8 B reserved.
  - **Presets (`17 + name_len B`):** id, name (`<= 16 B`), primary/secondary wave, mix, duty, ADSR (ms / 0..100), saturation, bit depth, vibrato.
  - **Events (`delta_ticks: u16`, `tag: u8`, payload):** `0x01` `NoteOn`, `0x02` `NoteOff`, `0x03` `SetVolume`, `0x04` `SetPan`, `0x06` `SetTempo`, `0xFD` `LoopMarker`, `0xFF` `EndOfTrack`.

### 2.6 Input & Peripheral Controller

- **4 Virtual Gamepads (`MAX_PLAYERS = 4`, indices `0..3`):** Latched at `60 Hz` with **SOCD neutral cancellation** (`UP+DOWN` cancels both; `LEFT+RIGHT` cancels both) and **sub-frame pulse latching** (brief taps shorter than `16.67 ms` are preserved in `latched_press_mask` / `latched_release_mask`).

| Virtual Button | Bitmask | Index | Lua Tokens (case-insensitive) | Host Keyboard (P0) | Gamepad (`gilrs`) |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `DpadUp` | `0x0001` | `0` | `"UP"`, `"DPAD_UP"` | `ArrowUp`, `W` | `DPadUp`, `LeftStickY > 0.5` |
| `DpadDown` | `0x0002` | `1` | `"DOWN"`, `"DPAD_DOWN"` | `ArrowDown`, `S` | `DPadDown`, `LeftStickY < -0.5` |
| `DpadLeft` | `0x0004` | `2` | `"LEFT"`, `"DPAD_LEFT"` | `ArrowLeft`, `A` | `DPadLeft`, `LeftStickX < -0.5` |
| `DpadRight` | `0x0008` | `3` | `"RIGHT"`, `"DPAD_RIGHT"` | `ArrowRight`, `D` | `DPadRight`, `LeftStickX > 0.5` |
| `ActionA` | `0x0010` | `4` | `"A"`, `"ACTION_A"` | `Space` (+ Left Mouse) | `South` |
| `ActionB` | `0x0020` | `5` | `"B"`, `"ACTION_B"` | `Left/Right Shift` (+ Right Mouse) | `East` |
| `ActionX` | `0x0040` | `6` | `"X"`, `"ACTION_X"` | `1` | `West` |
| `ActionY` | `0x0080` | `7` | `"Y"`, `"ACTION_Y"` | `2` | `North` |
| `ButtonL1` | `0x0100` | `8` | `"L1"`, `"LB"`, `"BUTTON_L1"` | `3` | `LeftTrigger`, `LeftTrigger2` |
| `ButtonR1` | `0x0200` | `9` | `"R1"`, `"RB"`, `"BUTTON_R1"` | `4` | `RightTrigger`, `RightTrigger2` |
| `Start` | `0x0400` | `10` | `"START"` | `Enter`, `NumpadEnter`, `Escape` | `Start` |
| `Select` | `0x0800` | `11` | `"SELECT"` | `Tab`, `I`, `C` | `Select`, `Mode` |

- **Pointer & Modifiers:** Clamped screen coordinates `0..719 × 0..431` (`world = camera + screen / 3`), 3 mouse buttons (`0`/`"LEFT"`/`"L"`/`"PRIMARY"`, `1`/`"RIGHT"`/`"R"`/`"SECONDARY"`, `2`/`"MIDDLE"`/`"M"`), accumulated wheel `(dx, dy)` cleared each tick, and **3 keyboard modifiers** (`ctrl`, `shift`, `alt` — `super` is not tracked).

### 2.7 Binary Container & Media Formats (`at32-package` 2.0, `.sapp`, `.slib`, `.simg`, `.svid`)

#### Unified `.sapp` / `.slib` Container (`at32-package`, Format `2.0`)
One shared container engine (`Package` / `PackageBuilder`) backs both package kinds up to **`32 MiB`** total (`MAX_SECTION_COUNT = 4,096`, `MAX_SECTION_DECOMPRESSED_SIZE = 16 MiB`):
- **Header (`64 B` at `0x00`):** `magic` (`b"SAPP"` -> Application/Game, `b"SLIB"` -> Library), `format_version` (`0x0200`), `header_size = 64`, `directory_offset: u64`, `auth_offset: u64`, `auth_reserved_size = 1024`, `package_flags: u32` (upper 16 bits reserved for required reader features; unknown bits rejected), `32 B` reserved carrying `ext_meta_offset: u64` and `ext_meta_size: u64` for `SM20`. `.sapp` and `.slib` are dispatched strictly by container `PackageKind` — a `Library` cannot launch as an application.
- **Manifest (`296 B` at `0x40`) + `SM20` Extended Metadata (`2.0`):** Fixed-width summary header (`game_id`, `title`, `author`, `version`, `entry_point`, `section_count`, `flags`) paired with the `SM20` binary metadata block encoding `kind`, `id`, `entry`, `icon`, `is_game`, `sprites`, `tiles`, `build_profile` (`debug`/`release`/`hybrid`), `script_format` (`source`/`bytecode`/`hybrid`), `platform` (`AT-32`), `lua_version` (`5.4.6`), `bytecode_abi` (`0x5400`), `requested_permissions`, `memory_limit`, `storage_quota`, `cycle_quota`, host/SLIB `dependencies`, library `exports`, and optional `SCX0` trailing extension metadata (`scx_abi: u32`, `scx_modules: Vec<String>`).
  - **Capability Policy Boundary:** `requested_permissions` embedded in a package are strictly advisory; Olympus OS never lets a package self-grant capabilities. Actual runtime privileges come exclusively from the OS-granted `AppLaunchRequest`.
- **Canonical Paths & Section Directory (`66 + path_len B` per entry):** Paths are normalized ASCII-sorted, must begin with `/`, contain no `..`, `.`, `//`, NUL bytes, or duplicates. Entries store FourCC `section_type`, `flags: u16`, `compression: u16` (`0 = None`, `1 = Zstd` level 3; bomb guard rejects `decompressed_size > stored_size * 250` when `stored_size > 1024`), `file_offset`, `stored_size`, `decompressed_size` (must equal `stored_size` when uncompressed), `section_hash` (SHA-256 of stored bytes), `path_len`, UTF-8 `virtual_path`. Entry-point validation in `2.0` requires the exact declared `entry` to exist as `LSRC` or `LUAB` with no silent `/main.lua` fallback.
  - **FourCC Tags:** `BMET` (`BiosMeta` — up to `16 KiB`, includes `64×64` 4bpp RGB444 artwork), `LSRC` (Lua source), `LUAB` (Lua 5.4.6 bytecode), `SCXC` (`.scx` precompiled `SCX1` `wasm32` native module), `SPRT` (6bpp sprite sheet), `TILE` (tile bank), `MAPP` (map chunk), `LPSQ` (sequencer track), `SFXX` (SFX), `PALT` (palette), `FONT` (font), `DATA` (generic), or `Custom([u8; 4])`.
- **Authentication, Integrity & Trust (`1,024 B` at `auth_offset`):** `magic = b"AUTH"`, `record_version = 0x0101`, `flags: u16`, `game_id` (`32 B` kept synchronized with manifest identity), `content_hash` (`32 B` SHA-256 finalized after final header/metadata layout), `publisher_public_key` (`32 B` RFC 8032 Ed25519), `publisher_signature` (`64 B` Ed25519 over the `104 B` canonical prefix). Verification reports three independent results:
  - **Integrity:** All sections decompress within bounds matching `section_hash` and `content_hash` matches.
  - **Signature:** `Valid`, `Unsigned`, or `Invalid`.
  - **Trust (`TrustStore`):** `Trusted` (valid signature + key present in `TrustStore`), `ValidUntrusted` (valid signature, unknown key), `Unsigned`, or `Invalid`.

#### Project Manifest (`package.toml`) & Lua Bytecode Profiles (`at32-lua-sys`)
- **Static Manifests:** Canonical `package.toml` (`[package]`, `[runtime]`, `[build]`, `[permissions]`, `[resources]`, `[dependencies]`, `[library]`) is parsed purely as data; legacy `manifest.lua` files are imported statically without executing Lua code. Never execute package manifests to inspect metadata.
- **Build Profiles & Vendored Lua 5.4.6 `LUAB`:**
  - `debug`: Packages `LSRC` `.lua` source files (ideal for Clio editing).
  - `release`: Compiles `.lua` -> `.luab` (`LUAB`) using the vendored Lua 5.4.6 `luaL_loadbufferx(..., "t")` + `lua_dump(..., strip=true)` pipeline (`ABI 0x5400`); original source stays in the developer's source tree.
  - `hybrid`: Packages both `.lua` source and `.luab` bytecode (runtime prefers compatible `.luab`; Clio prefers `.lua`).
  - **Important Semantics:** `LUAB` is standard vendored Lua 5.4.6 VM bytecode loaded explicitly in `"b"` binary mode with header/ABI validation. It reduces startup parsing work, **is still interpreted by the Lua 5.4.6 VM (not native compilation), is NOT a security boundary**, and remains subject to full Rust `at32_cycle_hook` metering and VFS/capability sandboxing.

#### `.SCX` Precompiled Native Execution (`at32-scx`, `at32-scx-compiler`, `at32-scx-runtime`)
- **Purpose & Portability:** `.scx` accelerates pure numeric/simulation Lua 5.4 functions inside `.sapp` and `.slib` packages by compiling eligible functions ahead of time to sandboxed **`wasm32`** modules executed via **`wasmtime` + Cranelift**. A single `.scx` section is portable across `x86_64` and `aarch64` (including 64-bit Raspberry Pi OS) and executes inside a strict linear-memory sandbox with mandatory Lua `LSRC`/`LUAB` fallback.
- **`SCX1` Container (`crates/at32-scx`, `64 B` header LE):** `magic = b"SCX1"`, `format_version = 2`, `target = 1` (`Wasm32`), `abi_version = 2`, `lua_abi = 0x5400`, `compiler_version`, `flags` (`SCX_FLAG_STRIPPED`, `SCX_FLAG_HAS_DEBUG_MAP`), `func_count` (`<= 4,096`), `wasm_len` (`<= 8 MiB`), and `payload_sha256` covering the canonical function descriptor table (`ScxFuncDesc`: `symbol_name`, `lua_chunk_path`, `wasm_export_name`, `params: Vec<ScxType>`, `param_access: Vec<ScxBufferAccess>`, `returns: Vec<ScxType>`, `entry_cost`, `source_line`), `wasm32` binary payload, and optional debug map.
  - **Supported `ScxType` Tags:** `Void`, `I64`, `F64`, `Bool`, `BufF32`, `BufF64`, `BufI32`, `BufU8` (`in`/`out`/`inout` buffer access modes lowered to bounds-checked `(i32 ptr, i32 len)` WASM linear memory arguments with atomic copy-in/copy-back).
- **Offline Compiler & `at32c` CLI (`crates/at32-scx-compiler`):**
  - Uses a single-pass `LuaCompilation` frontend via `at32-lua-sys` (`compile_bytecode_pair` + `parse_luab`) -> static analysis (`-- @scx compile|lua`, `-- @scx param <name>: [in|out|inout] <type>`) -> basic-block CFG -> typed SSA/CFG IR -> structured WASM32 lowering with source debug maps.
  - **Eligible Subset & Fallback Rules:** Scalar `i64`/`f64`/`bool` arithmetic (`+`, `-`, `*`, `/`, `//` floor division, `%` floor modulo, `^`, unary `-`), bitwise ops (`&`, `|`, `~`, `<<`, `>>`), `if/elseif/else`, numeric `for`/`while`/`repeat..until`, `or` defaults, intra-module calls, typed `scx.buffer` operations (`#buf`, `:len()`, `:get(i)`, `:set(i, v)`, `:fill(v)`), and pure `math.*` intrinsics with validated arity (`sin`, `cos`, `tan`, `asin`, `acos`, `atan(x[, y])`, `sqrt`, `abs`, `floor`, `ceil`, `min(...)`, `max(...)`, `fmod(x, y)`, `exp`, `log(x[, base])`). 0-arg or >2-arg `atan`/`log`, zero-arg `min()` / `max()`, open-argument calls (`OP_CALL b == 0`), dynamic tables (`OP_NEWTABLE`), string concatenation (`..`), varargs (`...`), generic `for` iterators, and mutable upvalues cleanly fall back to Lua with line-accurate diagnostics.
  - **Subcommands (`cargo run -p at32-scx-compiler --bin at32c -- <cmd>`) & Manifest Integrity:** `analyze <file_or_dir.lua>`, `compile <src.lua> --out <mod.scx> [--strip]`, `inspect <mod.scx>`, `verify <mod.scx>`, `build <project_dir> --out <pkg.sapp|slib> [--profile debug|release|hybrid] [--scx auto|off|strict] [--sign <key>]`, and `benchmark <script.lua> <fn_name> [args...]`. `build_scx_package_from_files()` preserves pre-declared `manifest.scx_modules`, rejects missing/duplicate entries and undeclared path collisions, and `ScxModule::decode()`-validates all SCX sections (even under `--scx off`). (`game2d.slib` ships `/scx/noise.scx` built via `at32c build`; `scpkg inspect` and `sys.package_info()` expose `scx_abi`, `scx_modules`, and `SCXC` exports.)
- **Sandboxed Execution, Memory Isolation & Deterministic Metering (`crates/at32-scx-runtime`, `at32-script`):**
  - `ScxEngine` enforces `wasmtime::ResourceLimiter` (`MAX_SCX_INSTANCE_MEMORY = 16 MiB` / `256` pages per instance) plus a VM-mode-aware aggregate `ScxMemoryBudget` (`1 MiB` child / `15 MiB` OS) with atomic reservation rollback on failed growth and unconditional release on drop, alongside pre-instantiation import allowlisting (`at32_math::*` only) and `memory64`/shared-memory rejection.
  - `FUEL_PER_AT32_CYCLE = 16` Wasm fuel per virtual CPU cycle plus centralized `ScxCostSchedule` charges (`at32_math` host imports, byte-sensitive buffer operations, marshalling transfers, and per-page memory growth) are settled **exactly once** before buffer writeback in `scx_dispatch_trampoline` (with `longjmp`-safe stack formatting and preserved `ScxCallMetrics` on `DivZero`, `OutOfBounds`, and generic traps).
  - **Lua APIs & Inline Buffers:** `scx.buffer("f32"|"f64"|"i32"|"u8", len)` (`:len()`, `#buf`, `:kind()`, `:get(i)`, `:set(i, v)`, `:fill(v)`, `4 MiB` max) stores its backing array inline inside an 8-byte-aligned Lua userdata allocation tracked directly by `MemoryTracker` (with a lightweight `__gc` hook for `buffer_memory_used` telemetry). `scx.bind(tbl, [pkg_scope], [lua_section])` validates strict `lua_tointegerx` integer conversion (falling back to Lua on fractional/`NaN`/`Inf` values), and `scx.info()` / `sys.scx_info()` expose `wasm_memory_used`, `wasm_memory_peak`, `wasm_memory_limit`, `memory_limit_failures`, `buffer_memory_used`, `buffer_memory_peak`, `buffer_alloc_failures`, `buffer_count`, `host_bytes_copied`, `trap_fuel_consumed`, `host_intrinsic_cycles`, and `scx_call_failures`.

#### `.simg` Image & `.svid` Video Formats
- **`.simg` (`16 B` header LE):** `b"SIMG"`, `version = 1`, `target_plane` (`1` or `2`), `width: u16`, `height: u16`, `flags` (`bit 0 = MASKED`, `bit 1 = ZSTD`), `5 B` reserved; payload is `indices[w*h]` + optional `mask[(w*h+7)/8]` (optionally Zstd-compressed).
- **`.svid` (`34 B` header LE):** `b"SVID"`, `version` (`1..5`), `width: u16` (`1..4096`), `height: u16` (`1..4096`), `fps: u8` (`>=1`), `audio_sample_rate: u16`, `audio_channels: u8`, `total_frames: u32`, `audio_format: u8` (`0=U8`, `1=I16`, `2=ImaAdpcm`, `3=Ogg`), `audio_blob_offset: u64`, `audio_blob_len: u64`. Per-frame chunks: `frame_type` (`0=I`, `1=XOR P`, `2=MC P/YCbCr420 v5`, `3=Skip`), `audio_len: u16`, `video_len: u32` (`<= 16 MiB`), PCM bytes, Zstd video bytes.

#### `scpkg` CLI Tool Subcommands (`cargo run -p at32-package --bin scpkg -- <cmd>`)
1. `inspect <package>` — Dump container kind, format version, manifest, runtime ABI, and canonical section directory for `.sapp` or `.slib`.
2. `verify <package> [--trust-key <hex>] [--trust-file <path>]` — Check container structure, SHA-256 digests, content hash, Ed25519 signature, and publisher trust.
3. `extract <package> <dest_dir> [--overwrite | --skip]` — Safely extract all sections + reconstructed `package.toml` (enforcing canonical path/symlink containment and explicit conflict policy).
4. `keygen [--out <key_prefix>]` — Generate an Ed25519 publisher signing seed + public key pair.
5. `pack --project <dir> --out <app.sapp> [--manifest <toml>] [--profile debug|release|hybrid] [--sign <key>]` (or explicit source list `--out <path.sapp> --title <t> --entry <e> <files...>`) — Deterministically build a `.sapp` package.
6. `pack-sapp <dir | file.lua> <out.sapp> [--profile debug|release|hybrid] [--sign <key>]` — Build an AT-32 `.sapp` application/game (reads `package.toml` or imports `manifest.lua`).
7. `pack-slib <dir | file.lua> <out.slib> [--profile debug|release|hybrid] [--sign <key>]` — Build a shared `.slib` library module.
8. `convert-spritesheet <in.png> <out.sprt> [--tile-w 16] [--tile-h 16] [--prefix name]` — Quantize PNG sheet to 6bpp `SPRT`.
9. `convert-tilebank <in.png> <out.tbnk> [--tile-size 16]` — Quantize PNG tiles (`12` or `16`) to `TILE`.
10. `convert-image <in.png> <out.simg> [--plane 1|2] [--width w] [--height h] [--mode fit|cover|stretch|clip|tile] [--no-dither] [--no-compress]` — Convert PNG to `.simg`.
11. `convert-midi <track.mid> <out.lpsq> [--ticks-per-second 60]` — Convert MIDI to `.lpsq`.
12. `import-video <in.mp4> <out.svid> [--width 240] [--height 135] [--fps 30] [--rate 22050] [--no-dither] [--ffmpeg <bin>]` — Transcode video via `ffmpeg` to `.svid`.

---

## 3. Olympus Operating System

### 3.1 Kernel Services, Capabilities & Quotas (`at32-services`)

- **Identifiers:** Every client/process owns a **`ClientId(u32)`** (`1` = `system.desktop`, `1..99` reserved for kernel, `100+` allocated to spawned apps) and acquires monotonic `ServiceHandle(u32)` handles via `ServiceRegistry` (which initializes/shuts down services in topological dependency order and automatically revokes all handles and quotas on termination or crash).
- **Capabilities (`Capability` — 12 variants):** `FsRead`, `FsWrite`, `NetConnect`, `NetListen`, `AudioDirect`, `GfxDirect`, `RawHardware`, `ProcessSpawn`, `SystemAdmin`, `StorageGame`, `HostWindow`, `HostAudio`.
- **Privilege Separation:** `SystemAdmin` grants write/delete/rename authority over `sys://` and access to OS lifecycle helpers (`sys.repair_os`, `sys.restore_factory`, `sys.panic`). Normal user applications cannot self-grant `SystemAdmin` or `RawHardware` via `proc.spawn`.
- **Quota Profiles:**

| Profile | Memory | Storage | Open Handles | Capabilities |
| :--- | :---: | :---: | :---: | :--- |
| `ResourceQuota::default()` | `4 MiB` | `16 MiB` | `64` | `FsRead`, `FsWrite` (`1 MB/s` net cap field) |
| `AppManifest::default_game_app` | `8 MiB` | `4 MiB` | `32` | `FsRead`, `FsWrite`, `AudioDirect`, `GfxDirect` |
| `proc.spawn` default child | `2 MiB` (min `256 KiB`) | `4 MiB` | `64` | `FsRead`, `FsWrite` (`800,000` cycles/tick, min `50,000`) |
| `AppManifest::system_app` (`system.desktop`) | `30 MiB` | `64 MiB` | `256` | All except `RawHardware` (`2,400,000` cycles/tick; includes `SystemAdmin`) |
| `ResourceQuota::system_unrestricted()` | Unlimited | Unlimited | Unlimited | All 12 |

- **Async I/O Service (`async_io`):** Worker-thread pool capped at `32` pending requests per client, `128` total active requests, draining up to `256` completed results per tick deterministically with strict client ownership checks.

### 3.2 Virtual Filesystem (`at32-fs`), Provisioning & Recovery Architecture

- **Path Normalization (`VirtualPath::parse`):** Accepts `scheme://path` or `scheme:/path`, lowercases scheme, converts `\` to `/`, strips leading `/` and `.`, and **strictly rejects any `..` segment or NUL byte with `VfsError::InvalidPath`** (the shell resolves `..` in Lua before invoking VFS). Host-backed drives canonicalize every component and reject symlink escapes.
- **`VfsError` Variants:** `NotFound`, `AccessDenied`, `AlreadyExists`, `NotADirectory`, `IsADirectory`, `InvalidPath`, `UnmountedScheme`, `ReadOnly`, `QuotaExceeded`, `IoError`.

| Drive | Backend | Access | Mapping & Notes |
| :--- | :--- | :--- | :--- |
| `rom://` | `RomBackend` | Read-Only | Immutable three-tier firmware image: `rom://firmware/` (`version`, `motd`), independent `rom://recovery/` (`boot/recovery.lua`, `bin/recovery_sh.lua`, `tools/diagnostics.lua`, `lib/{std,ui}.slib`), and factory payload tier `rom://factory/` (`manifest.json` SHA-256 index + `packages/...`), plus compatibility aliases |
| `sys://` | `HostDirectoryBackend` | Protected R/W | `<working_dir>/system/` — readable by all processes; writes/deletes/mkdirs/renames gated by `Capability::SystemAdmin`. Hierarchy: `boot/`, `bin/`, `apps/`, `lib/`, `config/`, `fonts/`, `themes/`, `services/`, `manifests/` |
| `user://` | `HostDirectoryBackend` | Read/Write | `<working_dir>/user/` — personal storage (`Desktop/`, `Documents/`, `Downloads/`, `Applications/`, `bin/`, `lib/`, `config/`, `.local/`) |
| `ram://` | `RamBackend` | Read/Write | Volatile in-memory scratch disk (`ram://.cache/images/`, bounded by client storage quota) |

- **First-Boot Provisioning, Repair & Recovery Lifecycle (`firmware/os_install.rs`):**
  - Before booting in `BootMode::Normal`, firmware runs `validate_installed_os()` against `sys://manifests/installed.json`, `sys://boot/manifest.json`, `sys://config/system.json`, and SHA-256 digests of required core files.
  - **Unprovisioned `sys://`:** Automatically installs the factory image from `rom://factory/` into `sys://` and creates `user://` standard directories.
  - **Corrupted `sys://`:** Halts normal boot cleanly instead of falling back silently to `rom://`, directing the user to BIOS Setup or the independent **ROM Recovery Environment** (`rom://recovery/boot/recovery.lua`). Recovery supports `status`, `diag`, non-destructive `repair` (preserving `user://` and custom `sys://apps/`), and explicitly confirmed `restore --confirm`.
- **Shared Library (`.slib`) Resolution Order (`std/init.lua`):**
  - **Normal Installed Olympus OS (`SCOS.installed_os = true`):** `require()` resolves strictly `user://lib/` → `sys://lib/` (`rom://lib/` is excluded so missing or damaged system libraries cannot be masked silently).
  - **Recovery Mode (`SCOS.recovery = true`):** `require()` resolves `rom://recovery/lib/` → `rom://lib/`.
- **Transactional `sys://` Updates (`firmware/os_update.rs`):** Stages updates into `sys://.updates/staging/<id>/`, verifies SHA-256 digests and `at32-package` headers, snapshots replaced files into `sys://.updates/rollback/<id>/` before committing, and supports atomic `rollback_sys_update` and `purge_sys_rollback`.

### 3.3 Virtual Terminal (`at32-term`) & Shell (`rom://bin/sh.lua`)

- **Terminal Modes (`term.set_mode`):**
  - `"80x25"` / `"standard"` (default): `80 × 25` grid (`8 × 16` cells, centered at `x = 40, y = 16`, `640 × 400` on Plane 3).
  - `"90x27"` / `"workstation"`: `90 × 27` grid (`8 × 16` cells, full-screen `720 × 432` on Plane 3).
- **Buffers & Line Editor:** `500`-line scrollback (`PageUp`/`PageDown` scroll by `rows / 2`), `100`-entry deduplicated history (`Up`/`Down`), 4-column tab stops, `Left`/`Right`/`Home`/`End`/`Backspace`/`Delete`, `Tab` VFS-aware command & path completion, `Ctrl+L` clear/redraw, `Ctrl+C` interrupt.
- **ANSI CSI Escape Support (`ESC [`):**
  - Cursor: `A`, `B`, `C`, `D`, `H`/`f` (CUP), `G` (CHA), `s`/`u` (save/restore), `?25h`/`?25l` (cursor visibility).
  - Erase: `0J`/`1J`/`2J`/`3J`, `0K`/`1K`/`2K`.
  - SGR (`m`): `0` reset, `1`/`22` bold, `4`/`24` underline, `7`/`27` inverse, `38;5;N`/`48;5;N` (S48 `N % 48`), `39`/`49` default FG (`47`) / BG (`0`).
  - Standard S48 SGR mapping: FG `30..37` → `[0, 20, 18, 22, 17, 21, 19, 47]`; BG `40..47` → `[0, 4, 2, 6, 1, 5, 3, 46]`; Bright `90..97` / `100..107` → `[8, 28, 26, 30, 25, 29, 27, 47]`.
- **Shell Syntax (`rom://bin/sh.lua`):**
  - `#` full-line comments, `'...'` literal quotes, `"..."` quotes with `\n`, `\t`, `\<char>`, `$VAR` / `${VAR}` expansion, unquoted `\` escapes, `|` pipelines, `>` overwrite / `>>` append redirection, `&&` conditional chaining, 1-level aliases (`cls=clear`, `dir=ls`), scheme shorthands (`cd rom`, `cd user`), `user://.sh_history` persistence, and `user://.shrc` startup script.
  - Unrecognized commands resolve via `cwd` then `PATH` (`user://bin;user://apps;sys://bin;sys://apps;rom://bin;rom://apps`) for `.sapp` or `.lua`.
- **All 50 Shell Built-In Commands:**
  - **System & Process (23):** `help [cmd]`, `hotkeys`, `ver`, `uptime`, `mounts`, `drives` (alias), `tasks`, `ps`, `svc [list|start|stop|wake|emit|reload]`, `spawn <path> [id]`, `suspend <id>`, `resume <id>`, `restart <id>`, `kill <app_id|task_#>`, `clear`, `env`, `export [K=V ...]`, `unset <VAR ...>`, `alias [k=v|k]`, `history`, `panic [reason]`, `reboot`, `exit`.
  - **Filesystem & Text (15):** `pwd`, `cd [path]`, `ls [-l] [path]`, `stat <path>`, `cat [file...]`, `head [-n N|-N] [file]`, `tail [-n N|-N] [file]`, `grep [-i] <pat> [file]`, `echo [text...]`, `touch <file>`, `mkdir [-p] <path>`, `rmdir [-r|-rf] <path>`, `rm [-r|-rf|-fr] <path>`, `cp <src> <dst>`, `mv <src> <dst>`.
  - **Apps, Converters & Network (12):** `run [--bg | --game] <script.lua|app.sapp> [args...]`, `fetch <url>`, `edit <file>`, `sysmon`, `player [file]`, `play [file]` (alias), `imgconv <src> <dst> [--plane 1|2] [--mode ...] [--no-dither] [--no-compress]`, `vidconv <src> <dst.svid> [--width 240] [--height 135] [--fps 20] [--rate 22050] [--audio adpcm|ogg|pcm] [--no-dither]`, `audconv <src> <dst> [--rate 22050] [--tps 60]`, `git <cmd> [args...]`, `desktop`, `pack <file.lua|dir> [out.sapp] [title]`.
  - *(Note: `diag` appears in `help` text, but has no registered command handler in `cmds_sys.lua`.)*

### 3.4 Asynchronous Networking (`Zephyr-NET`) & Host Git Bridge

- **`at32-net`:**
  - **DNS:** Synchronous `net.resolve` with `300 s` TTL cache (`Capability::NetConnect`).
  - **HTTP/HTTPS (`ureq`):** Async via `AsyncIoService`, default timeout `10,000 ms` (`timeout_ticks = ceil(timeout_ms * 60 / 1000)` = `600` ticks at `60 Hz`), max `5` redirects, `16 MiB` response body cap (`MAX_HTTP_BODY_BYTES`), non-2xx responses return normally with `status`. Charset transcoding (UTF-8 / ISO-8859-1 / Windows-1252) exposed via `net.transcode`.
  - **UDP:** Non-blocking sockets (`4,096 B` receive buffer). Ephemeral bind (`*:0`) requires `NetConnect`; explicit ports require `NetListen`.
  - **TCP:** Implemented in Rust `at32-net`, intentionally **not** exposed to Lua `net.*`.
- **Host Git Bridge (`git.*`):** Resolves `git` via `at32-host-tools` (`AT32_GIT_BIN` / `GIT_PATH`, managed tools directory, `<exe_dir>` / `<exe_dir>/tools/mingit/cmd/git`, `PATH`, or standard install paths), and confines execution to host-backed drives (`user://` RW; `sys://` RO allowing only read-only subcommands: `blame`, `cat-file`, `describe`, `diff`, `help`, `log`, `ls-files`, `ls-tree`, `rev-parse`, `shortlog`, `show`, `status`, `version`, single-arg `branch`). Isolates with `GIT_CEILING_DIRECTORIES`, `GIT_TERMINAL_PROMPT=0`, `GIT_PAGER=cat`, `GIT_EDITOR=true`, `-c color.ui=never`, and supplies fallback identity `AT-32 User <user@at32.workstation>` when unconfigured. `git.spawn` auto-injects `--progress` for `clone`/`fetch`/`pull`/`push`.

### 3.5 Process Lifecycle & IPC (`at32-app`)

- **States (`AppState`):** `Unloaded`, `Loaded`, `Running`, `Suspended`, `Terminated(exit_code)`, `Crashed(reason)`.
  - Legal transitions: `Unloaded → Loaded|Running`; `Loaded → Running|Terminated|Crashed`; `Running ↔ Suspended`; `Running|Suspended → Terminated|Crashed`; `Terminated|Crashed → Loaded|Running` (re-launch).
- **App IDs:** Normalized ASCII lowercase `[a-z0-9_.-]`, non-empty, no `".."`. `"system.desktop"` is protected from overwrite or termination via `proc.*`.
- **Child VM Scheduler:** Round-robin across running non-system `AppContext`s. `MAX_AUTO_RESTARTS = 3` when `restart_on_crash = true`. On exit/crash, `"system.desktop"` receives an IPC notification with topic `"proc.exited"` or `"proc.crashed"`.
- **IPC Mailboxes (`at32-services::ipc`):** Addressed by normalized **app ID string** (e.g., `"system.desktop"`), NOT numeric PID. FIFO queue with `MAX_MAILBOX_DEPTH = 128` messages, `MAX_IPC_PAYLOAD_BYTES = 64 KiB`, topic length `1..128` bytes.

### 3.6 Olympus Desktop, Configuration & Application Suite

#### Embedded `.sapp` Applications & `.slib` Libraries (`rom://`)

| App / Library | Package Path | Manifest `id` | Role |
| :--- | :--- | :--- | :--- |
| **Olympus Desktop** | `rom://apps/desktop.sapp` | `system.desktop` | Top panel (`Applications` searchable scrollable dropdown, `System`), 4 virtual workspaces, volume/clock/sysmon widgets, wallpaper, `.link` icons, right-click `New...` menu, auto-seeded user directories (`Desktop`, `Documents`, `downloads`, `Pictures`, `Music`, `Videos`) |
| **Hermes Files** | `rom://apps/files.sapp` | `system.files` | File manager with system directory sidebar (`Home`, `Desktop`, `Documents`, `Downloads`, `Pictures`, `Music`, `Videos`, `Recycle Bin`), unabbreviated action buttons, featured right-click `New...` menu, multi-select, copy/cut/paste, drag-move, trash/restore, properties, Open Terminal Here (`data.mime`, `data.config`, `sys_kit.path`, `core.text` `.slib`s) |
| **Hephaestus Terminal** | `rom://apps/terminal.sapp` | `system.terminal` | Multi-tab windowed terminal defaulting to `user://`, tab completion, native `hotkey_overrides` (`ctrl+c/a/w` pass-through) |
| **Clio Editor** | `rom://apps/edit.sapp` | `system.edit` | Code/text editor with syntax highlighting, `dbg.*` coroutine debugger, Package Inspector/Extractor/Disassembler & `.sapp` builder (`Debug`/`Release`/`Hybrid`) |
| **Iris Paint** | `rom://apps/iris.sapp` | `system.iris` | Raster paint & illustration program (up to 4 layers, brushes, spray, shapes, Bayer-dithered gradient, procedural `noise.slib` fills, `.simg`/`.png` export, Set as Wallpaper) |
| **Tessera Sprite** | `rom://apps/sprite.sapp` | `system.sprite` | Dedicated pixel-art, 3×3 tile-wrap & frame-animation studio (`8×8`..`64×64`, onion skin, timeline, `.simg` spritesheet & `.png` export) |
| **Helios Viewer** | `rom://apps/imgview.sapp` | `system.imgview` | Standalone image & `.simg` viewer (maximized start, top `Dock` menu, zoom/pan, sibling nav, convert, set wallpaper, trash) |
| **Apollo Browser** | `rom://apps/browser.sapp` | `system.browser` | Multi-tab retro browser (DuckDuckGo, `wiki://` Wikipedia reader, multi-source Photo Search: Web Photos/Openverse/NASA/Commons/Archive, Readability, offline HTML+asset saving, shared `data.json`) |
| **Orpheus Player** | `rom://apps/player.sapp` | `system.player` | `.svid`/ffmpeg video, `.wav`/`.mp3`/`.ogg` audio, `.lpsq`/`.mid` music player |
| **Argus Monitor** | `rom://apps/sysmon.sapp` | `system.sysmon` | Two-tab layout (`Overview` 2×2 live cards + system summary; `Tasks & Memory` with live 3-card `Kernel`/`App RAM`/`VRAM` strip and 4 sub-tabs: `Apps & Tasks` per-app/task/service `SVC` CPU/VDP/SCP/RAM + pinned `TOTAL` row, `SYSRAM`, `VRAM/ROM`, `Alerts`), live `SVC` right-click `Start`/`Stop`/`Wake`/`Snapshot Health`, standardized top-bar `View` / `Sort` / `Options` menus (including `Crash Capsules`), `Focus`/`Restart`/`End Task` actions, and hover tooltips |
| **Athena Settings** | `rom://apps/settings.sapp` | `system.settings` | Top `Dock` menu, Display, dynamic `.sfont` font & `.theme` selectors, audio, clock, input, wallpaper, live **Services** toggle tab, and capability revocation |
| **Pythagoras Calc** | `rom://apps/calc.sapp` | `system.calc` | Desktop calculator with compact `Dock` menu and `_G.hotkeys` clipboard integration |
| **Emporium** | `rom://apps/emporium.sapp` | `system.emporium` | Official software storefront over `emporium.slib` (top `Dock` menu, search, categories, trust/Ed25519 signature status, install/update/rollback, automatic `.slib` dependency resolution) |
| **Pegasus Mail** | `rom://apps/pegasus.sapp` | `system.pegasus` | Minimal stateless email reader (zero local mail cache) over native Rust `mail.*` IMAP/TLS + `ring` vault, top `Dock` menu, `ui_kit.selection` reader highlighting, attachment downloads to `user://Downloads/` |
| **Standard Library** | `rom://lib/std.slib` | `system.lib.std` | Compiled from `slibs/std/` (`at32-package` 2.0 Release `LUAB`): cooperative `task` fair-share scheduler, zero-idle `service` supervisor, `_G.hotkeys` dispatch service, `_G.crash` capsules, `app.launch`, cascading `require` |
| **UI Framework** | `rom://lib/ui.slib` | `system.lib.ui` | Compiled from `slibs/ui/` (`at32-package` 2.0 Release `LUAB`): window manager (8-dir resize, edge-collision snap), scrollable/searchable dropdowns, layout containers, `.theme`/`.sfont` loaders, `ui.intents`, `ui.perms`, Standalone UI Harness |
| **Core Utilities** | `rom://lib/core.slib` | `system.lib.core` | `core.{collections, text, mathx, events, log, datetime}` (with SCX-accelerated `mathx`) |
| **Data & Formats** | `rom://lib/data.slib` | `system.lib.data` | `data.{json, url, mime, config, ini}` |
| **Procedural Noise** | `rom://lib/noise.slib` | `system.lib.noise` | SCX-accelerated `value2d`, `fbm2d`, `ridged2d`, `value3d`, `fbm3d`, `ridged3d`, and `fill_f32` |
| **Deterministic PRNG** | `rom://lib/random.slib` | `system.lib.random` | Seeded `SplitMix32` / `Xorshift32` PRNG (`new`, `int`, `float`, `range`, `bool`, `pick`, `shuffle`, `weighted`) |
| **Cryptography** | `rom://lib/crypto.slib` | `system.lib.crypto` | Pure Lua 5.4 `sha256`, `hmac_sha256`, `crc32`, `fnv1a`, `chacha20`, `hex_encode/decode`, `constant_time_eq` |
| **Compression** | `rom://lib/zro.slib` | `system.lib.zro` | Streaming `ZRO2` archiver (`SC-47`), `compress`/`decompress` (`ZRO1` LZSS), and `compress_rle`/`decompress_rle` (`ZR1R` RLE) |
| **Extended UI Kit** | `rom://lib/ui_kit.slib` | `system.lib.ui_kit` | `ui_kit.{layout, widgets, dialogs, anim, color, toolbar, selection}` |
| **System Kit** | `rom://lib/sys_kit.slib` | `system.lib.sys_kit` | `sys_kit.{path, shparse, prefs, notify, perms}` |
| **Network Kit** | `rom://lib/net_kit.slib` | `system.lib.net_kit` | `net_kit.{http, cache}` |
| **Storage Kit** | `rom://lib/store.slib` | `system.lib.store` | `store.vfs` |
| **2D Game Toolkit** | `rom://lib/game2d.slib` | `system.lib.game2d` | `game2d.{vec2, geom, collision, camera, random (aliases random.slib), noise, particles, pathfinding, scene}` |
| **3D Game Toolkit** | `rom://lib/game3d.slib` | `system.lib.game3d` | `game3d.{vec3, mat4, quat, camera, mesh, lighting, render, collision}` (over `vdp.project_verts` & `draw_tri*`) |
| **Audio Kit** | `rom://lib/audio_kit.slib` | `system.lib.audio_kit` | `audio_kit.{sfx, chimes}` (throttled SFX, OS/UI chimes, chords/arpeggios & bus volume helpers over Syrinx APU) |
| **Emporium Library** | `rom://lib/emporium.slib` | `system.lib.emporium` | `emporium.{repository, catalogue, registry, verify, download, install, deps, update, trust}` (atomic installs/rollbacks & Ed25519 trust) |

- **System App & Library Source Layout:** Built-in `.sapp` sources live under `crates/at32-fs/assets/rom/apps_src/` (including modular `desktop/{launcher,icons,menus}.lua`, `pegasus/*.lua`, `edit/*.lua`, and `apollo/*.lua`), shell modules live under `rom/bin/sh.lua` + `rom/bin/sh/*.lua`, cooperative services live under `rom/services/`, and shared library sources live under `crates/at32-fs/assets/slibs/`. Optional games such as **Pulsar Pong** (`system.pong`) are distributed via the official **Emporium** repository (`Edwigeon/Olympus-OS`).
- **Clio Package Workflow (`edit.lua`):** Use **File -> Open Package...** or the **`Pkg`** menu to inspect any `.sapp` or `.slib` metadata, publisher signature/trust state, and section tree; **Open Section** recovers exact `.lua` (`LSRC`) source directly into the editor; **Extract Section / Extract All...** writes verified sections and `package.toml` under explicit conflict rules without executing package code; **Disassemble LUAB** lists Lua 5.4 VM opcodes; **Decompile LUAB (Lossy)** performs best-effort source reconstruction clearly tagged as lossy (never claiming exact source recovery from stripped bytecode); **Set Project Root** + **Build SAPP / Build SLIB** compiles source directories through the `at32-scx-compiler` pipeline under `Debug`, `Release`, or `Hybrid` profiles with `auto`, `strict`, or `off` SCX policy, logging per-file SCX eligibility and fallback reports into the Output drawer.

#### Desktop Shortcuts, `.link` Format & `user://.config/*`
- **Active UI Keybindings (`ui/input.lua`):** `Ctrl+1`..`Ctrl+4` (switch workspace), `F11` (toggle window fullscreen), `Esc` (dismiss alert / menu / taskview / context menu / fullscreen / blur text input), global `_G.hotkeys` dispatch (`Ctrl+S/C/X/V/A/Z/Y/F/W` with per-window `hotkey_overrides`), text-input editing (`Ctrl+A/C/X/V`, `Shift+Arrows`, `Home`/`End`).
- **Desktop `.link` Format (`user://Desktop/*.link`):** Plain `key=value` lines:
  ```ini
  name=My App
  target=user://Applications/my_app.sapp
  kind=app
  ```
  (`kind`: `link`, `app`, `browser`, `term`, `folder`, `file`).
- **Configuration Files (`user://.config/`):** `wallpaper.path`, `wallpaper.mode` (`cover|fit|tile|stretch|clip`), `desktop_icons.pos`, `desktop_seeded_v6`, `trash.meta`, `font.mode` (`mono|serif|ui|retro`, backed by `sys://fonts/*.sfont`), `theme.name` (`olympus|aegean|helios|arcadia|sparta|marble`, backed by `sys://themes/*.theme`), `intents.json`, `permissions.conf`, `pegasus_accounts.vault`, `clock.cfg`, `audio.cfg`, `input.cfg`, `topbar_sysmon.cfg`, `files.show_hidden`, `files.view_mode`, `bookmarks.txt`, `browser_history.txt`, `apollo_weather.json`.

---

## 4. Lua 5.4.6 API Reference

### 4.1 Sandbox, Lifecycle Callbacks & Global Namespaces

- **Lua Engine:** Lua **5.4.6** (`LUA_COMPAT_5_3`). Chunk loader enforces **text chunks only** (`mode = "t"`; binary bytecode is rejected).
- **Enabled Standard Libraries:** `base`, `coroutine`, `table`, `string`, `math`, `utf8`.
- **Disabled / Removed:** `io`, `os`, `package`, `debug`, `dofile`, `loadfile` are `nil` (not compiled into the VM). In Olympus OS, `require` is provided by `rom://lib/std.lua` and gated debugging by `dbg.*`.
- **`print(text)` Caveat:** Global `print` is bound directly to `term.print`, which outputs **only its first string/number argument** (it does not concatenate multiple arguments with tabs like stock Lua `print`). Use `print("a " .. tostring(b))`.
- **Exact Lifecycle Callbacks Invoked by `LuaVm`:**
  1. **Top-level chunk:** Executed once when the `.sapp` package or script loads.
  2. **`at32_tick(dt, tick)`:** Invoked at `60 Hz` (`dt` in seconds, `tick` integer counter).
  3. **`at32_render(alpha)`:** Invoked at `60 Hz+` presentation rate (`alpha` interpolation factor `[0.0, 1.0]`) with an isolated `600,000`-cycle budget.
  4. **`sh.tick()`:** Invoked every tick in Olympus OS mode when global `sh.tick` is a function (drives `task.tick()`).
  *(Note: `init()`, `update()`, and `render()` are **not** called by `LuaVm` — always define `at32_tick` and `at32_render`.)*
- **Global Namespaces & Aliases:**
  - `vdp` = `gfx` = `at32.vdp` = `at32.gfx`
  - `input` = `at32.input` | `audio` = `at32.audio` *(no `sfx` alias)*
  - `world` = `map` = `at32.world` = `at32.map`
  - `entity` = `scp` = `at32.entity` = `at32.scp`
  - `storage` = `project` = `at32.storage` = `at32.project`
  - `memory` = `at32.memory` | `fs` = `at32.fs` | `sys` = `at32.sys` | `term` = `at32.term`
  - `proc` = `at32.proc` | `ipc` = `at32.ipc` | `net` = `at32.net` | `git` = `at32.git` | `media` = `at32.media` | `dbg` = `at32.dbg` | `scx`
  - Legacy top-level helpers also aliased directly on `at32.*`: `get_cycles_remaining`, `get_memory_used`, `button_down`, `pointer_pos`, `draw_text`, `set_font`, `get_font`, `fill_rect`, `fill_rect_dither`, `draw_rect`, `clear_rect`, `draw_panel`, `set_clip`, `clear_clip`, `draw_sprite`, `draw_image`, `draw_thumbnail`, `draw_image_rect`, `draw_cursor`, `save_image`, `convert_image`.

### 4.2 `vdp` (`gfx`) — Graphics, Palette, 2D, Video & 3D Rasterizer

**Constants:** `vdp.S48_PALETTE_SIZE = 48`, `vdp.S144_PALETTE_SIZE = 144`, `vdp.TONE_BASE = 0`, `vdp.TONE_SHADOW = 1`, `vdp.TONE_HIGHLIGHT = 2`.
*(All pixel coordinates are 0-based. Optional `[plane]` defaults to `vdp.get_target_plane()`, initially `3`.)*

#### Palette
| Function | Signature & Defaults | Returns |
| :--- | :--- | :--- |
| `vdp.to_shadow` | `(pal_idx)` | `int` (`48..95`) |
| `vdp.to_highlight` | `(pal_idx)` | `int` (`96..143`) |
| `vdp.to_base` | `(pal_idx)` | `int` (`0..47`) |
| `vdp.tone` / `vdp.resolve_color` | `(pal_idx, [tier = 0])` — `tier`: `0`/`"base"`, `1`/`"shadow"`, `2`/`"highlight"` | `int` (`0..143`) |
| `vdp.get_palette_rgb` | `(pal_idx)` — modulo `144` | `r, g, b` (`0..255`) |

#### 2D Shapes, Text & Clipping
| Function | Signature & Defaults | Notes |
| :--- | :--- | :--- |
| `vdp.fill_rect` | `(x, y, w, h, pal_idx, [plane])` | `pal_idx` `0..143`; supports Planes 1, 2, 3 |
| `vdp.fill_rect_dither` | `(x, y, w, h, pal_idx, [opacity = 8], [plane])` | `opacity` `0..15`; masked Planes 2, 3 only |
| `vdp.draw_rect` | `(x, y, w, h, pal_idx, [plane])` | 1 px outline; supports Planes 1, 2, 3 |
| `vdp.clear_rect` | `(x, y, w, h, [plane])` | Plane 1 fills `40`; Planes 2/3 clear mask + index `0` |
| `vdp.draw_panel` | `(x, y, w, h, border_idx, bg_idx, [plane])` | Masked Planes 2, 3 only; `0..143` |
| `vdp.draw_text` | `(text, x, y, scale, [pal_idx = 47], [plane], [font])` | `scale >= 1`; `pal_idx` `0..47` (`>=48` falls back to `47`); `font`: `"ui"`/`"sans"`/`"crisp"` else `"bios"`; Planes 2, 3 only |
| `vdp.draw_glyph` | `(ascii, x, y, scale, pal_idx, [plane])` | `ascii % 128`, `scale >= 1`, `pal_idx` `0..143`; Planes 2, 3 only |
| `vdp.set_font` / `vdp.get_font` | `set_font(name)` / `get_font() -> string` | Supports `"mono"` (*Logos Code*, default), `"serif"` (*Olympus Serif*), `"ui"`/`"sans"`, `"retro"`/`"bios"`, or `.sfont` VFS path |
| `vdp.load_font` | `(vfs_path)` | `true` or `(nil, err)` — loads a `.sfont` (`SFNT` 16B header + 1,024B bitmap) from VFS (e.g. `sys://fonts/mono.sfont`) |
| `vdp.set_clip` / `vdp.clear_clip` | `set_clip(x, y, w, h, [plane])` / `clear_clip([plane])` | Clamped to `720×432`; masked Planes 2, 3 only |

#### Sprites, Images & Video
Valid fit `mode` strings: `"fit"` (default for images), `"cover"`/`"fill"`/`"crop"` (default for thumbnails), `"stretch"`, `"clip"`/`"center"`, `"tile"`/`"repeat"`. Supported inputs: `.simg`, `.png`, `.gif`, `.jpg`, `.jpeg`.

| Function | Signature & Defaults | Returns |
| :--- | :--- | :--- |
| `vdp.draw_sprite` | `(name, x, y, scale, [opacity = 15], [plane])` | none (`scale` `1..16`, `opacity` `0..15`, Planes 2/3) |
| `vdp.draw_image` | `(path, [x = 0], [y = 0], [plane], [mode = "fit"], [dither = true])` | `true` or `(false, err)` *(note: `x, y` ignored; blits full plane by `mode`)* |
| `vdp.draw_thumbnail` | `(path, x, y, w, h, [plane], [mode = "cover"])` | `true` or `(false, err)` (`w: 8..360`, `h: 8..240`, Planes 2/3) |
| `vdp.draw_image_rect` | `(path, vx, vy, vw, vh, [plane], [zoom_pct = 0], [pan_x = 0], [pan_y = 0])` | `(true, img_w, img_h)` or `(false, err)` (`zoom_pct <= 0` fits; `>0` scales `0.1..8.0×`) |
| `vdp.draw_cursor` | `(path, x, y, [plane = 3])` | `true` or `(false, err)` (`.simg` only, cached) |
| `vdp.save_image` | `(path, [plane])` | `true` or `(false, err)` (writes RGBA8 PNG via VFS) |
| `vdp.convert_image` | `(src, dst, [plane = 2], [mode = "fit"], [dither = true], [compress = true])` | `true` or `(false, err)` (writes `.simg` or `.png`) |
| `vdp.get_video_info` | `(path)` | `{ width, height, fps, total_frames, audio_rate, channels, audio_format, duration_ms }` or `(nil, err)` |
| `vdp.draw_video_frame` | `(path, [x = 0], [y = 0], [plane = 2], [push_audio = true])` | `bool` (`true` if frame drawn, `false` on EOF/error; auto-rewinds on EOF) |
| `vdp.close_video` | `(path)` | none |

#### Planes, Camera & Presentation
| Function | Signature & Defaults | Returns / Notes |
| :--- | :--- | :--- |
| `vdp.set_target_plane` / `get_target_plane` | `(plane)` / `() -> int` | Accepts `1..3` (default `3`) |
| `vdp.set_plane1_pixel` / `get_plane1_pixel` | `(x, y, pal_idx)` / `(x, y) -> int\|nil` | `0 <= x < 240`, `0 <= y < 144` |
| `vdp.clear_plane1` | `([pal_idx = 40])` | Fills Plane 1 back buffer |
| `vdp.set_camera` / `get_camera` | `(x, y)` / `() -> x, y` | Also aliased on `world` / `map` |
| `vdp.set_opacity` | `(target, opacity)` | `target`: plane int, sprite string, or table (`name`/`id`/`plane`; updates `target.opacity`) |
| `vdp.set_plane_opacity` / `get_plane_opacity` | `(plane, opacity)` / `(plane) -> int` | `opacity` `0..15`; setter cancels active plane fade |
| `vdp.fade_plane` | `(plane, from, to, ms, [easing="linear"])` **or** `(plane, { from=0, to=15, duration=1000, easing="linear" })` | Time-based plane opacity animation |
| `vdp.fade_sprite` / `get_sprite_opacity` | `(name_or_tbl, from, to, ms, [easing])` or `(name_or_tbl, opts)` / `(name_or_tbl) -> int` | Default sprite opacity `15` |
| `vdp.set_global_fade` / `get_global_fade` | `(level, [color=40])` or `({ opacity=15, color=40 })` / `() -> int` | `color` clamped to S48 `0..47` else `40` |
| `vdp.fade_screen` | `(from, to, ms, [easing="linear"], [color=40])` **or** `({ from, to, duration, easing, color })` | Global screen fade animation |
| `vdp.shake_screen` | `(intensity, ms)` **or** `({ intensity=4, duration=500 })` | `intensity >= 1`, `duration >= 1` |
| `vdp.transition` | `(name, [opts_table])` | `name`: `"wipe_h"`/`"horizontal_wipe"`, `"wipe_v"`/`"vertical_wipe"`, else dissolve. **`opts_table` ONLY:** `{ duration=1000, direction="in"\|"out", easing="linear" }` |
| `vdp.start_wipe` | `(horizontal: bool, forward: bool, duration_ms, [easing="linear"])` | 4 **positional** arguments |
| `vdp.cancel_transition` / `is_animating` | `()` / `() -> bool` | Cancel or query active presentation animations |
| `vdp.reset_presentation` | `()` | Resets opacities/fades/shake/transition/target plane `3` and clears Planes 2 & 3 (keeps camera) |

#### Hardware 3D & Z-Buffer
> **Plane Warning:** Only Plane `1` (`240×144`) and Plane `2` (`720×432`) have Z-buffers. Plane `3` has **no** Z-buffer; if `[plane]` is omitted while `vdp.get_target_plane()` is `3` (default), 3D calls route to Plane `2`'s back buffer. Pass `plane = 1` or `2` explicitly.

| Function | Signature & Defaults | Returns / Notes |
| :--- | :--- | :--- |
| `vdp.clear_zbuffer` | `([plane])` | `1`, `2`, or `nil` (clears both to `65535`) |
| `vdp.set_ztest` | `([enabled = true], [plane])` | `1`, `2`, or `nil` (both) |
| `vdp.set_depth_fog` / `clear_depth_fog` | `([z_start = 10.0], [z_end = 200.0])` / `()` | `z_end <= z_start` disables fog |
| `vdp.load_texture` | `(path)` | `tex_id: int (>=1)` or `(nil, err)` (requires VFS — Olympus OS mode) |
| `vdp.free_texture` | `(tex_id)` | `bool` |
| `vdp.draw_tri` | `(x0,y0,z0, x1,y1,z1, x2,y2,z2, pal_idx, [band=5], [plane], [opacity=15], [cull_ccw=false])` | `pal_idx: 0..143`, `band: 0..8`; pass `plane = 1` or `2` |
| `vdp.draw_tri_tex` | `(x0,y0,z0,u0,v0, x1,y1,z1,u1,v1, x2,y2,z2,u2,v2, tex_id, [band=5], [plane], [opacity=15], [wrap_uv=false], [cull_ccw=false])` | Perspective-correct textured triangle with 1-bit mask cutout; pass `plane = 1` or `2` |
| `vdp.draw_quad_tex` | `(x0,y0,z0, x1,y1,z1, x2,y2,z2, x3,y3,z3, tex_id, [band=5], [plane], [opacity=15], [wrap_uv=false], [cull_ccw=false])` | 2 triangles `(0,1,2)` & `(0,2,3)` with UVs `(0,0),(1,0),(1,1),(0,1)`; pass `plane = 1` or `2` |
| `vdp.draw_line_z` | `(x0,y0,z0, x1,y1,z1, pal_idx, [band=5], [plane])` | Integer endpoints, float `z`, `1/z` depth-tested; pass `plane = 1` or `2` |
| `vdp.project_verts` | `(mat4, verts_flat, [half_w=120], [half_h=72], [focal=160], [near_z=0.1])` | `{ sx0, sy0, cz0, ... }` (defaults target Plane 1 `240×144`; pass `360, 216, 480` for Plane 2 `720×432`) |

### 4.3 `input` — Gamepad, Pointer & Modifiers

| Function | Aliases | Signature & Defaults | Returns |
| :--- | :--- | :--- | :--- |
| `input.button_down` | `at32.button_down` | `(btn = "A", player = 0)` | `bool` (`player` clamped `0..3`) |
| `input.button_pressed` | `input.button_just_pressed` | `(btn = "A", player = 0)` | `bool` (rising edge / latched tap) |
| `input.button_released` | `input.button_just_released` | `(btn = "A", player = 0)` | `bool` (falling edge / latched release) |
| `input.pointer_pos` | `at32.pointer_pos` | `(player = 0)` | `x, y` (`0..719`, `0..431`) |
| `input.pointer_down` | — | `(mb = "LEFT")` | `bool` (always reads Player 0) |
| `input.pointer_pressed` | `input.pointer_just_pressed` | `(mb = "LEFT")` | `bool` (Player 0 rising edge) |
| `input.pointer_released` | `input.pointer_just_released` | `(mb = "LEFT")` | `bool` (Player 0 falling edge) |
| `input.pointer_wheel` | — | `()` | `dx, dy` (Player 0 wheel delta) |
| `input.modifiers` | — | `()` | `{ ctrl: bool, shift: bool, alt: bool }` |
| `input.modifier_down` | — | `(name)` | `bool` (`"ctrl"`/`"control"`, `"shift"`, `"alt"`) |

### 4.4 `audio` — Synth, Sequencer & PCM

Volume setters accept `0.0..1.0` **or** `0..100` (values `> 1.0` are automatically divided by `100.0`). `play`, `play_sfx`, `play_music` enforce `Capability::AudioDirect`.

| Function | Signature & Defaults | Returns / Notes |
| :--- | :--- | :--- |
| `audio.play` | `(src, ...)` | `bool` — routes `.lpsq` to `play_music`, otherwise `play_sfx` |
| `audio.play_sfx` | `(name, [freq = nil], [vol = 1.0], [pan = 0.0], [priority = 0])` | `bool` — built-ins: **UI/OS:** `"ui_click"`, `"ui_tick"`, `"ui_open"`, `"ui_close"`, `"ui_confirm"`, `"ui_notify"`, `"ui_warn"`, `"ui_error"`; **Synth:** `"chime"`, `"lead"`, `"bass"`, `"pad"`; **Arcade/Game:** `"blip"`, `"coin"`, `"hit"`, `"crit"`, `"player_hurt"`, `"spark"`, `"potion"` |
| `audio.play_note` | `(channel, patch_name, note_str, [duration = 0.2], [vol = 1.0], [pan = 0.0])` | none — `note_str` e.g. `"C-4"`, `"A#3"` |
| `audio.play_music` | `(path, [loop = true])` | `bool` — loads `.lpsq` from `.sapp` package sections or VFS |
| `audio.stop_music` / `pause_music` / `resume_music` / `is_music_playing` | `()` | `is_music_playing() -> bool` |
| `audio.push_pcm` | `(bytes, [fmt = "u8"])` | `bool` — binary-safe; `"i16"` → 11 kHz stereo `i16 LE`, else 11 kHz stereo `u8` |
| `audio.clear_pcm` / `pcm_buffered` / `is_pcm_active` | `()` | `pcm_buffered() -> int` (frames), `is_pcm_active() -> bool` |
| `audio.set_master_volume` / `get_master_volume` | `(vol)` / `() -> number` | Also `music`, `sfx`, `pcm` getter/setter pairs |
| `audio.set_muted` / `is_muted` | `(muted)` / `() -> bool` | Master mute toggle |

### 4.5 `fs` — Virtual Filesystem

Available in Olympus OS mode (binary-safe `read`/`write`/`append`). Enforces `FsRead`/`FsWrite` and storage quotas.

| Function | Signature & Defaults | Returns |
| :--- | :--- | :--- |
| `fs.read` | `(path)` | `bytes: string` or `(nil, err)` |
| `fs.write` / `fs.append` | `(path, [data = ""])` | `true` or `(nil, err)` |
| `fs.delete` | `(path)` | `true` or `(nil, err)` (files only) |
| `fs.exists` | `(path)` | `bool` |
| `fs.list` | `(path)` | `{ { name, is_dir, size }, ... }` or `(nil, err)` |
| `fs.mkdir` | `(path, [parents = false])` | `true` or `(nil, err)` |
| `fs.rmdir` | `(path, [recursive = false])` | `true` or `(nil, err)` |
| `fs.copy` | `(src, dst)` | `true` or `(nil, err)` (recursive for dirs) |
| `fs.move` / `fs.rename` | `(src, dst)` | `true` or `(nil, err)` (fast atomic rename on same host mount) |
| `fs.swap` | `(path_a, path_b)` | `true` or `(nil, err)` (atomic 3-way sibling swap with rollback on same writable mount) |
| `fs.commit_batch` | `(ops)` | `count: int` or `(nil, err)` (all-or-nothing staged write/replace/delete batch with reverse rollback) |
| `fs.stat` | `(path)` | `{ size, is_dir, readonly }` or `(nil, err)` |
| `fs.mounts` | `()` | `string[]` (e.g., `{"ram", "rom", "sys", "user"}`) |

### 4.6 `sys` — System, Memory, Packaging & Clipboard

| Function | Signature & Defaults | Returns / Notes |
| :--- | :--- | :--- |
| `sys.version` / `arch` / `platform` | `()` | `"1.0.0"` / `"at32-vm"` / `"olympus"` |
| `sys.uptime` / `tick` / `client_id` | `()` | `sim_time_ms: number` / `tick: int` / `client_id: int` |
| `sys.time` | `()` | `epoch_secs: number, { year, month, day, hour, min, sec }` (UTC) |
| `sys.exit` / `sys.reboot` | `([code = 0])` / `()` | `reboot` requires `Capability::ProcessSpawn` |
| `sys.panic` | `([reason = "Manual kernel panic"])` | Triggers fatal RSOD (`ConsoleState::Panic`); requires `Capability::SystemAdmin` |
| `sys.cycles_remaining` / `vdp_cycles_remaining` / `scp_cycles_remaining` | `()` | `int` — remaining cycles in active CPU (`36 MHz`), VDP (`24 MHz`), or SCP (`24 MHz`) budget |
| `sys.cycle_info` | `()` | Legacy keys `{ cpu_remaining, cpu_cap, cpu_total, vdp_remaining, vdp_cap, vdp_total, scp_remaining, scp_cap, scp_total }` plus `in_render`, `hook_step`, `virtual_time_ms`, per-domain `*_accrued`/`*_consumed`/`*_carryover`/`*_peak`/`*_avg`/`*_exhaustions`, and `render_{cpu,vdp,scp}_{remaining,cap,total}` |
| `sys.memory_used` / `memory_limit` / `gc` | `()` | `int` (`gc` runs full collection and returns new `memory_used`) |
| `sys.memory_info` | `()` | Legacy `{ heap_used, heap_peak, heap_limit, sysram_total, sysram_app_total, sysram_used }` plus `{ kernel_{total,used,free,peak,allocations,largest_block,fragmentation,pressure}, app_ram_{total,used,free,peak,allocations,largest_block,fragmentation,pressure}, vm_heap_{used,peak,limit}, vram_{total,used,free,peak,host_backing}, bios_rom_{total,mapped}, rom_access_violations }` |
| `sys.memory_detail` | `()` | Detailed breakdown table: `{ kernel = { ..., categories }, app_ram = { ... }, vm_heaps = { ... }, vram = { ..., categories }, rom = { ... }, processes = { ... }, alerts = { { domain, level, message }, ... } }` |
| `sys.unpack_sapp` / `sys.unpack_slib` | `(vfs_path, [section_name])` | `data: string` or `(nil, err)` (default: declared `entry` or `"/main.lua"`; supports `LUAB`) |
| `sys.pack_sapp` | `(src_path, [out_path], [opts])` | `(true, { path, bytes, sections, entry, title, id, kind, profile, scx_policy, scx_modules, scx_functions, scx_eligible, scx_fallback, scx_report })` or `(nil, err)` (`opts`: `{ id, title, author, version, entry, kind = "app"\|"lib"\|"cart", profile = "debug"\|"release"\|"hybrid", scx_policy = "auto"\|"off"\|"strict" }`; reads `package.toml` or imports `manifest.lua`) |
| `sys.sapp_info` | `(path)` | `{ id, title, author, version, entry, description, has_icon, has_signature }` or `(nil, err)` |
| `sys.package_info` | `(vfs_path)` | `{ kind, format_version, id, title, author, version, description, entry, build_profile, script_format, lua_version, bytecode_abi, section_count, total_bytes, stored_bytes, decompressed_bytes, requested_permissions, host_dependencies, has_signature, ... }` or `(nil, err)` |
| `sys.package_sections` | `(vfs_path)` | Array of `{ path, type, compression, stored_size, decompressed_size, sha256, flags }` or `(nil, err)` |
| `sys.package_read` | `(vfs_path, section_path)` | Verified decompressed `bytes: string` or `(nil, err)` |
| `sys.package_extract` | `(vfs_path, dest_dir, [opts])` | `(true, { extracted, skipped, package_toml_written, bytes_written })` or `(nil, err)` (`opts`: `{ conflict = "error"\|"overwrite"\|"skip", section = path, write_package_toml = bool }`; enforces VFS quotas & containment) |
| `sys.package_verify` | `(vfs_path, [opts])` | `{ kind, id, integrity_ok, integrity_error, signature_status, trust_status, content_hash_ok, game_id_matches, sections_verified, sections_failed }` (`opts`: `{ trust_file, trusted_keys }`) |
| `sys.verify_ed25519` | `(pubkey_hex, payload, sig_hex)` | `bool [, err]` — host-verified Ed25519 signature check (`pubkey_hex`: 64 hex chars, `sig_hex`: 128 hex chars) |
| `sys.disassemble_luab` | `(vfs_path \| bytes)` | Readable Lua 5.4 VM opcode listing or `(nil, err)` |
| `sys.decompile_luab` | `(vfs_path \| bytes)` | Best-effort **lossy** Lua source reconstruction (`-- NOTE: Best-effort LOSSY...`) or `(nil, err)` |
| `sys.get_clipboard` / `set_clipboard` | `()` / `(text)` | `string` / `bool` |

### 4.7 `term`, `proc`, `ipc`, `net`, `git`, `mail`

- **`term`:** `write(s)`, `print(s)`, `clear()`, `clear_line()`, `set_cursor(col, row)`, `get_cursor() -> col, row`, `get_size() -> cols, rows`, `set_cursor_visible(bool)`, `set_color(fg, bg)`, `set_prompt(s)`, `get_prompt() -> s`, `print_prompt()`, `set_cwd(s)`, `get_cwd() -> s`, `set_mode("80x25"|"standard"|"90x27"|"workstation") -> bool`, `read_line() -> string|nil`, `has_input() -> bool`, `render()`, `set_visible(bool)`, `is_visible() -> bool`.
- **`proc`:**
  - `proc.self() -> { id, client_id, state, mem_used, mem_peak, mem_limit, guest_sysram_used, guest_sysram_peak, guest_sysram_limit, cycles_total, vdp_cycles_total, scp_cycles_total, budget_exhaustions, ticks }`
  - `proc.list() -> { { id, name, client_id, state, mem_used, mem_peak, mem_limit, guest_sysram_used, guest_sysram_peak, guest_sysram_limit, storage_used, storage_limit, cycles_total, cycles_last_tick, vdp_cycles_total, vdp_cycles_last_tick, scp_cycles_total, scp_cycles_last_tick, budget_exhaustions, ticks, crash_count, background, is_system }, ... }`
  - `proc.spawn(path, [opts]) -> app_id | (nil, err)` — requires `ProcessSpawn`; `opts`: `{ id, name, mem_limit, storage_limit, cycle_quota, restart_on_crash, background, capabilities }`. Capability tokens: `"FsRead"`/`"fs_read"`, `"FsWrite"`/`"fs_write"`, `"NetConnect"`/`"net_connect"`, `"NetListen"`/`"net_listen"`, `"AudioDirect"`/`"audio"`, `"GfxDirect"`/`"gfx"`, `"RawHardware"`/`"raw"`, `"ProcessSpawn"`/`"proc"`.
  - `proc.suspend(app_id)`, `proc.resume(app_id)`, `proc.terminate(app_id, [exit_code = 0])`, `proc.restart(app_id)` → `true | (nil, err)`.
- **`ipc`:**
  - `ipc.send(target_app_id, topic, [payload = ""]) -> msg_id | (nil, err)`
  - `ipc.recv() -> { id, from, from_client, topic, payload, timestamp } | nil`
  - `ipc.pending() -> int`
- **`net`:**
  - `net.resolve(host) -> ip_list | (nil, err)`
  - `net.http_get(url, [timeout_ms = 10000], [headers]) -> req_id | (nil, err)`
  - `net.http_post(url, [body = ""], [timeout_ms = 10000], [headers]) -> req_id | (nil, err)`
  - `net.poll(req_id) -> status, [resp_or_err]` — `status`: `"pending"`, `"completed"` (`resp = { status, status_text, url, body, headers }`), `"failed"`, `"timed_out"`, `"cancelled"`.
  - `net.cancel(req_id) -> true | (nil, err)`
  - `net.udp_bind([addr = "0.0.0.0:0"]) -> sock_id | (nil, err)`, `net.udp_send(sock_id, target, [data]) -> bytes | (nil, err)`, `net.udp_recv(sock_id) -> (data, sender) | nil`, `net.udp_close(sock_id) -> true | nil | (nil, err)`
  - `net.transcode(bytes, [charset]) -> utf8_string`
- **`git`:**
  - `git.is_available() -> bool, version_or_err` *(purely informational; never triggers an install prompt)*
  - `git.exec(cwd, [args], [stdin]) -> ok, stdout, stderr, exit_code, [err_code]` (`args`: string or `string[]`; returns `err_code == "dependency_missing"` when Git is absent without blocking)
  - `git.spawn(cwd, [args], [stdin]) -> job_id | (nil, err, [err_code])` *(queues an async Git dependency request if missing)*
  - `git.poll(job_id) -> status ("awaiting_approval"|"installing_dependency"|"waiting_for_dependency"|"running"|"completed"|"declined"|"cancelled"|"failed"), stdout_chunk, stderr_chunk, progress_str|nil, exit_code|nil`
  - `git.cancel(job_id) -> bool`
- **`mail` (TLS IMAP4rev1 & Rust-Native Credential Vault — see [Appendix A.10](#a10-pegasus-mail-pegasussapp--native-mail-bridge)):**
  - Vault (`user://.config/pegasus_accounts.vault`, ChaCha20-Poly1305 + PBKDF2-HMAC-SHA256, passwords never returned to Lua): `mail.unlock_vault(passphrase, [vpath])`, `mail.lock_vault()`, `mail.vault_status()`, `mail.list_accounts()`, `mail.save_account(profile, [secret])`, `mail.remove_account(id)`, `mail.is_account_authenticated(id)`.
  - Live async IMAP4rev1 (zero local mail caching; requires `NetConnect`, plus `FsWrite` for attachments): `mail.connect_test(id)`, `mail.list_folders(id)`, `mail.fetch_headers(id, folder, limit, offset)`, `mail.fetch_body(id, folder, uid)`, `mail.fetch_attachment(id, folder, uid, part_idx, dest_vfs_path)`, `mail.set_flags(id, folder, uid, flags)`, `mail.poll(req_id)`, `mail.cancel(req_id)`.
- **`host_tools` (`at32.host_tools`):**
  - `host_tools.has(tool_name) -> (available: bool, version|nil, source|nil)` *(purely informational)*
  - `host_tools.list() -> { { tool, display_name, available, version?, source? }, ... }`
  - `host_tools.request(tool_name, [reason]) -> req_id | (nil, err)` *(deduplicated; does not install without consent; `.sapp` packages may also declare `FLAG_REQUIRES_FFMPEG`/`FLAG_REQUIRES_FFPROBE`/`FLAG_REQUIRES_GIT` or host dependencies in `package.toml`)*
  - `host_tools.poll(req_id) -> status ("awaiting_approval"|"declined"|"installing"|"verifying"|"ready"|"failed"|"cancelled"), detail|nil, version|nil` *(0 native cycles while waiting)*
  - `host_tools.cancel(req_id) -> bool`
  - Root Olympus OS (`client_id == 1` with mounted OS VFS) only: `host_tools.pending_approvals()`, `host_tools.approve(req_id)`, `host_tools.decline(req_id)`.

### 4.8 `world` (`map`), `entity` (`scp`), `memory`, `media`, `dbg`

- **`world` / `map` (Per-App Euclid SCP Coprocessor):**
  - `set_focus(wx, wy, [radius = 2])`, `is_resident(cx, cy) -> bool`, `get_stage(cx, cy) -> string`, `get_resident_count() -> int`, `get_tile(wx, wy, [layer = 0]) -> int | nil`, `set_tile(wx, wy, tile, [layer = 0]) -> bool`, `is_solid(wx, wy) -> bool`, `get_height(wx, wy) -> int`, `set_camera(x, y)`, `get_camera() -> x, y`.
- **`entity` / `scp`:**
  - Handles are tables `{ id, gen, packed }` (`packed = (id << 16) | gen`); functions accept either the table or the packed integer.
  - `spawn(kind, x, y, [is_ai = false], [persistent = false]) -> handle | (nil, err)`, `despawn(h) -> bool`, `is_valid(h) -> bool`, `get_pos(h) -> (x, y) | nil`, `set_pos(h, x, y) -> bool`, `get_kind(h) -> int | nil`, `count() -> total, ai`, `find_in_radius(x, y, r) -> handle[]`, `find_in_rect(min_x, min_y, max_x, max_y) -> handle[]`.
- **`memory` (Application Working SysRAM `0x0008_0000..0x01FF_FFFF`):**
  - `read_u8/16/32(addr) -> int | (nil, err)`, `write_u8/16/32(addr, val) -> true | (false, err)`
  - `read_block(addr, len) -> bytes | (nil, err)`, `write_block(addr, data) -> true | (false, err)`, `copy(src, dst, len) -> true | (false, err)`
  - `allocate(size) -> (handle, addr) | (nil, nil, err)`, `free(handle) -> true | (false, err)`, `get_info(handle) -> (addr, size, is_active) | nil`
- **`media` (Olympus OS Unified Video/Audio/Music Engine):**
  - `open(path) -> status | (nil, err, [err_code])` *(native `.svid`, `.wav`, and `.lpsq` never require FFmpeg; FFmpeg-backed formats/streams return `"dependency_missing"` as 3rd return value when missing)*, `play(path) -> bool`, `pause(path) -> bool`, `stop(path) -> bool`, `close(path)`, `seek(path, ms) -> bool`, `set_loop(path, bool)`, `status(path) -> status | nil`, `render(path, x, y, w, h, [plane = 2], [push_audio = true]) -> status | nil`
  - Status table fields: `{ kind ("video"|"audio"|"music"), format, width, height, fps, total_frames, frame_idx, audio_rate, duration_ms, position_ms, playing, paused, loop, eof, bars (int[16] 0..100) }`.
  - `convert(src, dst, [opts]) -> ok, msg_or_err, [err_code]`, `start_convert(src, dst, [opts]) -> job_id | (nil, err, [err_code])`, `poll_convert(job_id) -> { done, ok, progress, message, output_path, bytes } | nil`, `has_ffmpeg() -> bool` *(informational check)*.
  - Convert `opts`: `{ width (16..720, def 240), height (16..432, def 135), fps (1..60, def 20), rate (11025|22050, def 22050), dither (def true), tps (1..240, def 60), audio_format ("ima_adpcm"|"ogg"|"vorbis"|"i16"|"pcm"|"u8", def "ima_adpcm") }`.
- **`dbg` (Gated Coroutine Debugger):**
  - `attach(co, [source_filter = ""]) -> true | (false, err)`, `detach() -> true`, `set_breakpoints(lines_tbl) -> bool`, `set_mode("continue"|"step_into"|"step_over"|"step_out"|"pause") -> bool`, `status() -> { enabled, paused_line, paused_source, call_depth }`, `stack(co) -> { { level, name, what, source, line }, ... }` (up to 16), `locals(co, [level = 0]) -> { { name, value, type }, ... }` (up to 32), `upvalues(co, [level = 0]) -> { { name, value, type }, ... }` (up to 32).

### 4.9 Embedded ROM Libraries (`std.slib` & `ui.slib`)

Preloaded automatically in Olympus OS mode:
- **Helpers (`std.slib`):** `SCOS = { version = "1.0", rom = true, arch = "at32-vm" }`, `string.split(str, [delim = "%s"])`, `string.trim(s)`.
- **`task`:** `task.spawn(fn, [name]) -> id`, `task.yield()`, `task.sleep(ms)`, `task.kill(id)`, `task.kill_user_tasks() -> killed_count`, `task.count() -> int`, `task.list() -> { { id, name, state, priority, cycles_last, cycles_total, deferred }, ... }`, `task.set_priority(id, class)`, `task.budgets()`, `task.tick()`.
- **`hotkeys`:** `hotkeys.register(item_or_list)` (`{ key = "...", desc = "..." }`), `hotkeys.clear()`, `hotkeys.list()` (returns 7 immutable system hotkeys + app hotkeys), `hotkeys.bind(combo, fn [, opts])`, `hotkeys.unbind(combo)`, `hotkeys.dispatch(combo, win [, ctx])` (routes default combos `ctrl+s/c/x/v/a/z/y/f/w` to window hooks unless overridden via `win.hotkey_overrides`; see [Appendix A.12](#a12-cooperative-os-services-system-hotkeys--multi-line-selection)).
- **`app` & `require`:**
  - `app.launch(path, [opts]) -> bool, [err_or_app_id]` — if `opts.game_mode` is true (or target `.sapp` is a game), unloads desktop, pauses services, wipes screen, and spawns foreground via `proc.spawn`; if `opts.isolated` is truthy, spawns an isolated VM via `proc.spawn`; otherwise runs cooperatively inside `task.spawn` (if the entry chunk returns a table with `.tick`, polls `ret.tick()` each frame until `ret.running == false` and invokes `ret.on_close()`).
  - `app.current_sapp() -> path | nil`, `app.set_active_dir(dir)`, `app.read_asset(section_path) -> data | (nil, err)`.
  - **`require(mod_name)` Exact Search Order:**
    1. Active `.sapp` bundle: `/<mod/path>.lua`, then `/lib/<mod/path>.lua`
    2. Active loose script directory: `<dir><mod/path>.lua`, then `<dir>lib/<mod/path>.lua`
    3. Global module cache (`loaded_modules[mod_name]`)
    4. Library roots (`.lua` flat/slashed, then `<mod>.slib` entry): `user://lib/`, `sys://lib/`, `rom://lib/`
    5. Multi-module `.slib` submodule lookup when `mod_name` is `<pkg>.<sub>`: checks `<mount>lib/<pkg>.slib` for `/<sub/path>.luab`, `/<sub/path>.lua`, `/<sub/path>/init.luab`, then `/<sub/path>/init.lua` across `user://`, `sys://`, and `rom://` (auto-detecting `\27Lua` bytecode vs. source).
- **`ui` (`ui.slib` — see also [Appendix A.13](#a13-olympus-ui-framework-v2-milestones-18)):**
  - Core: `ui.create_window(opts)`, `ui.remove_window(id)`, `ui.focus_window(id)`, `ui.has_window(id)`, `ui.list_windows()` (each entry: `{ id, title, visible, minimized, maximized, fullscreen, active, workspace, sticky, w, h, perf_cyc, perf_mem_kb, win }`), `ui.sample_system_metrics([force])` (`{ cpu_pct, cpu_avg_cyc, vdp_pct, vdp_avg_cyc, scp_pct, scp_avg_cyc, mem_pct, mem_used_kb, mem_limit_kb, heap_peak_kb, proc_count, task_count, win_count }`), `ui.mark_dirty()`, `ui.mark_canvas_dirty()`, `ui.alert(title, msg, [type="info"|"warning"|"danger"])`, `ui.confirm(opts)` (`{ title, requester, tool_name, reason, rows, confirm_label, cancel_label, on_approve, on_decline }`), `ui.dismiss_confirm(choice)`, `ui.show_context_menu(x, y, items, [opts])` *(auto-scrollable overflow + optional `opts.search = true` live filter)*, `ui.set_cursor(kind)` (`arrow|hand|ibeam|move|resize_ns|resize_ew|resize_nwse|resize_nesw|wait`), `ui.set_game_mode(enable, [win])`, `ui.set_font(mode, persist)` / `ui.get_font_mode()` / `ui.measure_text(text, [font_w], [line_h])`, `ui.validate_theme(theme)` / `ui.preview_theme(name)` / `ui.commit_theme()` / `ui.cancel_theme_preview()`, `ui.get_resize_zone(win, px, py)` / `ui.detect_snap(win, [prev_snap])`, `ui.switch_workspace(1..4)`, `ui.get_clipboard()` / `ui.set_clipboard(text)`.
  - **`ui.create_window(opts)` Options:** `title`, `x` (`60`), `y` (`60`), `w` (`320`), `h` (`200`), `min_w` (`160`), `min_h` (`100`), `max_w`, `max_h`, `closable` (`true`), `resizable` (`true`), `workspace`, `sticky`, `frameless`, `skip_taskbar`, `close_on_blur`, `parent_id`, `game_mode`, `live_canvas` (`false`; opt-in for periodic 15 Hz `on_draw` polling without `on_60hz_frame`).
  - **Window Callbacks:** `on_draw(win, cx, cy, cw, ch)`, `on_60hz_frame(win)`, `on_background_tick(win)`, `on_resize(win, nw, nh)`, `on_click(win, lx, ly)`, `on_mouse_down(win, lx, ly, "left")`, `on_mouse_move(win, lx, ly, captured)`, `on_mouse_up(win, lx, ly, "left")`, `on_hover(win, lx, ly) -> cursor?`, `on_scroll(win, wx, wy, lx, ly)`, `on_right_click(win, lx, ly, px, py)`, `on_key(win, key, is_special)`, `on_close(win)`, `on_exit_fullscreen(win)`.
  - **Window Methods, Widgets & Layout Containers:**
    - Geometry & lifecycle: `win:client_rect()`, `win:fit_rect(sw, sh, mode)`, `win:apply_layout()`, `win:set_state("normal"|"maximized"|"snapped_left"|"snapped_right"|"fullscreen")`, `win:set_fullscreen(bool)`, `win:toggle_fullscreen()`, `win:snap("left"|"right"|"max")`, `win:maximize()`, `win:resize(nw, nh)`, `win:close()` *(re-entrancy safe; cancels drag/resize/capture, closes child modals, invokes `on_close`, and runs `sys.gc()` on non-frameless windows)*.
    - Widgets (all support `:set_enabled(bool)`, `:set_visible(bool)`, `:set_position(x, y)`, `:set_size(w, h)`, `:set_tooltip(text)`, `:destroy()`): `win:add_button(label, x, y, w, h, on_click)`, `win:add_label(text, x, y, col, max_w)`, `win:add_text_input(text, x, y, w, h, on_change, on_submit)`, `win:add_scroll_text(text, x, y, w, h, col)`, `win:add_scrollbar(opts)`, `win:add_checkbox(opts)`, `win:add_toggle(opts)`, `win:add_radio(opts)`, `win:add_slider(opts)`, `win:add_progress_bar(opts)`, `win:add_dropdown(opts)`, `win:add_listbox(opts)`.
    - Layout containers: `win:add_panel(x_or_opts, ...)`, `win:add_row(opts)`, `win:add_column(opts)`, `win:add_grid(opts)` (auto-reflow on resize).

---

## 5. Development Guide & Verified Implementation Examples

All examples below are verified end-to-end by automated integration tests in [manual_examples_verification.rs](../crates/at32-core/tests/manual_examples_verification.rs).

### 5.1 Example: 2D Game App Loop with Interpolated Motion & Audio (`.sapp`)

Save as `/main.lua` inside a `.sapp` game package (`is_game = true` in `package.toml`; top-level code runs once on launch; `at32_tick` runs at `60 Hz`; `at32_render` runs at `60 Hz+` with interpolation factor `alpha`). Launching a game `.sapp` automatically enters **Bare-Shell Game Mode** (unloading Desktop if active and wiping shell text):

```lua
local px, py = 120, 72
local prev_x, prev_y = px, py

-- Top-level initialization runs once when the game launches
vdp.clear_plane1(40)

function at32_tick(_dt, _tick)
    prev_x, prev_y = px, py
    local spd = 2
    if input.button_down("LEFT")  then px = px - spd end
    if input.button_down("RIGHT") then px = px + spd end
    if input.button_down("UP")    then py = py - spd end
    if input.button_down("DOWN")  then py = py + spd end

    if input.button_pressed("A") then
        audio.play_sfx("coin", 987.77, 0.55, 0.0)
    elseif input.button_pressed("B") then
        audio.play_note(4, "chime", "C5", 0.2, 0.5, 0.0)
    end
end

function at32_render(alpha)
    local rx = prev_x + (px - prev_x) * alpha
    local ry = prev_y + (py - prev_y) * alpha
    vdp.clear_plane1(40)
    vdp.fill_rect(math.floor(rx) - 4, math.floor(ry) - 4, 8, 8, 23, 1)
    vdp.clear_rect(0, 0, 720, 24, 3)
    vdp.draw_text("POS: " .. math.floor(rx) .. "," .. math.floor(ry), 8, 8, 1, 47, 3)
end
```

### 5.2 Example: True 3D Textured Scene with Hardware Z-Buffer & Depth Fog (Olympus OS)

Because `vdp.load_texture(path)` loads images from VFS (`rom://`, `user://`, `ram://`), textured 3D scenes load textures when granted `FsRead` capability in **Olympus OS** (save as `user://cube3d.lua` and launch from the shell with `run user://cube3d.lua`, or pack into a `.sapp`; note `_G.at32_tick` / `_G.at32_render` are assigned on `_G` when launching standalone scripts via `run`). Flat/band-shaded `vdp.draw_tri` and `vdp.draw_line_z` with `vdp.project_verts` work with zero VFS reads.

```lua
local tex_id = assert(vdp.load_texture("rom://icons/apollo.simg"))
local angle = 0

-- Unit cube vertices (8 corners, right-handed Y-up)
local CUBE_VERTS = {
    -1,-1,-1,  1,-1,-1,  1, 1,-1, -1, 1,-1,
    -1,-1, 1,  1,-1, 1,  1, 1, 1, -1, 1, 1,
}
-- Screen-space CCW faces (front-facing when cull_ccw = true)
local FACES = {
    { 1, 2, 3, 4, 6 }, -- Front  (shade band 6)
    { 6, 5, 8, 7, 4 }, -- Back   (shade band 4)
    { 5, 1, 4, 8, 5 }, -- Left   (shade band 5)
    { 2, 6, 7, 3, 5 }, -- Right  (shade band 5)
    { 4, 3, 7, 8, 7 }, -- Top    (shade band 7)
    { 5, 6, 2, 1, 3 }, -- Bottom (shade band 3)
}

vdp.set_depth_fog(6.0, 20.0)
term.set_visible(false)

_G.at32_tick = function(_dt, _tick)
    angle = angle + 0.04
end

_G.at32_render = function(_alpha)
    vdp.clear_plane1(88)
    vdp.clear_zbuffer(1)
    vdp.set_ztest(true, 1)

    local c, s = math.cos(angle), math.sin(angle)
    local mat4 = {
        c, 0,  s, 0,
        0, 1,  0, 0,
       -s, 0,  c, 4.5,
        0, 0,  0, 1,
    }
    local proj = vdp.project_verts(mat4, CUBE_VERTS, 120, 72, 140, 0.5)

    for _, f in ipairs(FACES) do
        local i0, i1, i2, i3, band = (f[1]-1)*3, (f[2]-1)*3, (f[3]-1)*3, (f[4]-1)*3, f[5]
        local z0, z1, z2, z3 = proj[i0+3], proj[i1+3], proj[i2+3], proj[i3+3]
        if z0 > 0.5 and z1 > 0.5 and z2 > 0.5 and z3 > 0.5 then
            vdp.draw_quad_tex(
                proj[i0+1], proj[i0+2], z0,
                proj[i1+1], proj[i1+2], z1,
                proj[i2+1], proj[i2+2], z2,
                proj[i3+1], proj[i3+2], z3,
                tex_id, band, 1, 15, false, true
            )
        end
    end
end
```

### 5.3 Example: Olympus Desktop App (`.sapp`) with `ui.create_window`

Directory layout (`user://my_app/`):

- `manifest.lua`:
  ```lua
  return {
      id = "user.hello_app",
      title = "Hello App",
      author = "Developer",
      version = "1.0.0",
      entry = "/main.lua",
  }
  ```
- `main.lua`:
  ```lua
  local ui = require("ui")
  local audio_kit = require("audio_kit")
  local count = 0

  local win = ui.create_window({
      title = "Counter",
      x = 120, y = 80, w = 240, h = 120,
  })
  win:add_button("Increment", 16, 44, 100, 22, function()
      count = count + 1
      audio_kit.chimes.click()
      ui.mark_dirty()
  end)
  win.on_draw = function(_w, cx, cy, _cw, _ch)
      vdp.draw_text("Count: " .. tostring(count), cx + 16, cy + 16, 1, ui.theme.text or 47, 2)
  end
  ```

Package and launch from either Olympus Desktop (Hephaestus Terminal) or the bare shell (activates the Standalone UI Harness automatically):
```sh
pack user://my_app user://Applications/hello.sapp
run user://Applications/hello.sapp
```

### 5.4 Example: Async HTTP Request with Cooperative `task` Coroutine

Runs in Olympus OS mode (shell or desktop app). Note that the HTTP response status code field is **`resp.status`** (along with `resp.status_text`, `resp.url`, `resp.body`, and `resp.headers`):

```lua
task.spawn(function()
    local req_id, err = net.http_get("https://example.com", 5000)
    if not req_id then print("HTTP ERR: " .. tostring(err)); return end
    while true do
        local st, resp = net.poll(req_id)
        if st == "completed" then
            print("Status: " .. tostring(resp.status) .. " | Bytes: " .. #(resp.body or ""))
            break
        elseif st ~= "pending" then
            print("Request failed: " .. tostring(st))
            break
        end
        task.sleep(50)
    end
end, "http_demo")
```

### 5.5 Example: VFS Persistent Save / Load (`fs.*` & `user://`)

Runs inside any **`.sapp` process** granted `FsRead` / `FsWrite`, persisting files cleanly inside `user://`:

```lua
local ok, err = fs.write("user://save_slot0.dat", "level=3;score=12500")
assert(ok == true, "Save failed: " .. tostring(err))

local data, read_err = fs.read("user://save_slot0.dat")
assert(data == "level=3;score=12500", "Load mismatch: " .. tostring(read_err))

assert(fs.exists("user://save_slot0.dat") == true)
assert(fs.delete("user://save_slot0.dat") == true)
```

### 5.6 Example: Isolated Background Process & IPC Messaging (`proc.*` / `ipc.*`)

Runs in **Olympus OS Mode**. Spawns an isolated Lua VM worker (`user://worker.lua`) and exchanges messages by normalized app ID:

- `user://worker.lua`:
  ```lua
  function at32_tick(_dt, _tick)
      local msg = ipc.recv()
      if msg and msg.topic == "ping" then
          ipc.send(msg.from, "pong", "ack:" .. msg.payload)
          sys.exit(0)
      end
  end
  ```
- Caller (shell or desktop app):
  ```lua
  local app_id, err = proc.spawn("user://worker.lua", {
      id = "demo.worker",
      background = true,
      capabilities = { "FsRead" },
  })
  assert(app_id, err)
  ipc.send(app_id, "ping", "hello")
  -- On a subsequent tick, ipc.recv() returns:
  -- { from = "demo.worker", topic = "pong", payload = "ack:hello", ... }
  ```

### 5.7 Building, Packaging & Testing (Windows MSVC & `scpkg` Toolchain)

Run from **Developer PowerShell for VS 2022** (or initialize `vcvars64.bat` so `cl.exe` is on `PATH` for `zstd-sys` and `at32-lua-sys`'s embedded Lua 5.4.6 C build):

```powershell
# 1. Rebuild embedded ROM .sapp / .slib packages (Release LUAB + SCX by default; --debug, --hybrid, --scx auto|off|strict available)
cargo run -p at32-scx-compiler --bin make_rom_apps

# 2. Package, inspect, verify, and extract via the unified scpkg CLI
cargo run -p at32-package --bin scpkg -- pack --project ./my_game --out mygame.sapp --profile release
cargo run -p at32-package --bin scpkg -- pack-sapp ./my_app my_app.sapp --profile hybrid
cargo run -p at32-package --bin scpkg -- pack-slib ./my_lib my_lib.slib
cargo run -p at32-package --bin scpkg -- inspect my_app.sapp
cargo run -p at32-package --bin scpkg -- verify my_app.sapp
cargo run -p at32-package --bin scpkg -- extract my_app.sapp ./extracted_proj

# 3. Build & run the AT-32 host binary (run from repo root so user:// resolves to ./user)
cargo build --release --bin at32
.\target\release\at32.exe                 # Boots shell-first Olympus OS (sys://bin/sh.lua)
.\target\release\at32.exe mygame.sapp     # Boots Olympus OS and launches mygame.sapp foreground
.\target\release\at32.exe --gpu --monitor # GPU compositor + System Monitor overlay

# 4. Run test suites (including SCX compiler/runtime, package, bytecode, virtual budget & manual verification suites)
cargo test -p at32-lua-sys -p at32-scx -p at32-scx-runtime -p at32-scx-compiler -p at32-package -p at32-vdp
cargo test -p at32-script
cargo test -p at32-core --test package_runtime_conformance --test manual_examples_verification --test boot_sapp_package --test process_model_phase1 --test os_shell_and_hotkeys_verification --test virtual_budget_conformance
```

### 5.8 Example: Atomic Multi-File Saves & Swaps (`fs.commit_batch` & `fs.swap`)

Use host-side atomic VFS primitives whenever updating multiple related files (e.g. a savegame + checksum/index) so a crash or quota failure never leaves half-written state on disk:

```lua
local data = require("data")
local crypto = require("crypto")

local save_json = data.json.encode({ level = 7, hp = 95, gold = 420 })
local meta_json = data.json.encode({ sha256 = crypto.sha256(save_json), slot = 1 })

-- All-or-nothing batch write + stale temp cleanup (rolls back on any error)
local count, err = fs.commit_batch({
    { path = "user://saves/slot1.json", data = save_json },
    { path = "user://saves/slot1.meta", data = meta_json },
    { path = "user://saves/slot1.tmp",  delete = true },
})
assert(count == 3, "Atomic save failed: " .. tostring(err))

-- Atomically swap two save slots on the same writable mount
local ok, swap_err = fs.swap("user://saves/slot1.json", "user://saves/slot2.json")
assert(ok == true, "Slot swap failed: " .. tostring(swap_err))
```

### 5.9 Example: Zero-Idle Background Services & Fair-Share Tasks (`service.*` & `task.*`)

For periodic or event-driven daemons (sync, notifications, telemetry), register a zero-idle **service** instead of polling inside a tight `task.spawn` loop. Services consume zero cycles while sleeping and automatically pause during Bare-Shell Game Mode:

```lua
-- Register a zero-idle timer service (wakes every 30 seconds, 0 cycles while sleeping)
service.register("my.sync", function(_payload, svc)
    crash.log_event("my.sync", "wake #" .. tostring(svc.wakes))
    -- Perform lightweight incremental work here
end, {
    group = "USR",
    trigger = "timer",
    interval_ms = 30000,
    max_restarts = 3,
    backoff_ms = 2000,
})

-- Topic-triggered service (wakes only when service.emit("my.event", ...) fires)
service.register("my.notifier", function(payload)
    print("Notification: " .. tostring(payload))
end, { group = "USR", trigger = "topic", topic = "my.event" })

service.emit("my.event", "Save complete")

-- Long-running pure-Lua work: yield cooperatively under background fair-share budget (25%)
local tid = task.spawn(function()
    for i = 1, 500 do
        -- heavy chunk step...
        if (i % 10) == 0 then task.yield() end
    end
end, "background_indexer")
task.set_priority(tid, "background") -- keeps foreground UI (65% share) responsive
```

### 5.10 Guide: Bare-Shell Game Mode & Direct-from-Shell UI Apps

Olympus OS supports two complementary full-screen bare-shell paths with zero desktop overhead:

1. **Games (`is_game = true`):**
   - Set `is_game = true` in `package.toml` (or launch any script/package with `run --game <path>` or Clio's **Run → Run (Game Mode)**).
   - When launched from Olympus Desktop or Emporium, `app.launch` automatically calls `desktop.unload({ return_to = "desktop" })`, pauses background services (`service.pause_for_game(true)`), wipes `term` and all VDP planes (`plane1_world`, `plane2_detail`, `plane3_interface`), and spawns the game as an exclusive foreground process.
   - When the game exits (or traps), `sh.tick()` unpauses services, captures a crash capsule if it faulted, and consumes `ram://game_mode_return.json` to reload Desktop (or reopen Clio on the edited file when launched from Clio).
   - Launching directly from the bare shell (`run mygame.sapp`) wipes all shell text before frame 1 and drops cleanly back to the shell prompt on exit.

2. **UI `.sapp` Apps Direct from Bare Shell (Standalone UI Harness):**
   - Standard `ui.slib` apps require **zero code changes** to run directly from the bare shell (`run edit.sapp`, `run emporium.sapp`, `run sysmon.sapp`, etc.).
   - When `ui.create_window(...)` runs with no active desktop, `ui.enter_standalone_mode(win)` clears shell text, maximizes the primary window to `720×432`, binds `_G.at32_tick` / `_G.at32_render`, and exits cleanly (`sys.exit(0)`) when the last window closes.

### 5.11 Guide: Intent Routing, Capabilities & Crash Capsules (`ui.intents`, `ui.perms`, `crash.*`)

- **Open files/URLs via intents instead of hardcoded app paths:**
  ```lua
  local ui = require("ui")
  ui.intents.open("user://Documents/notes.md")   -- dispatches to Clio or user's registered handler
  ui.intents.view("user://Pictures/hero.simg")   -- dispatches to Helios Viewer
  ```
- **Check live capability grants before sensitive actions:**
  ```lua
  local ui = require("ui")
  if ui.perms and not ui.perms.has("my.app", "FsWrite", "user://Pictures/") then
      ui.alert("PERMISSION REQUIRED", "Grant FsWrite on user://Pictures/ in Athena Settings.", "warning")
      return
  end
  ```
- **Record breadcrumbs for deterministic crash capsules:**
  ```lua
  crash.log_event("my.app", "loaded level 4")
  -- Any unhandled task/service/process trap automatically writes a .crash capsule
  -- under user://.local/state/crashes/ with traceback, cycle/VRAM/heap snapshot, and recent events.
  ```

### 5.12 Guide: Publishing to Emporium & Ed25519 Release Signing

To distribute a `.sapp` or `.slib` via an Emporium repository (such as `Edwigeon/Olympus-OS`):

1. **Build & verify the release archive:**
   ```bash
   cargo run -p at32-package --bin scpkg -- pack --project ./my_app --out my_app.sapp --profile release
   cargo run -p at32-package --bin scpkg -- verify my_app.sapp
   cargo run -p at32-package --bin scpkg -- inspect my_app.sapp
   ```
2. **Compute exact size and SHA-256:**
   ```bash
   sha256sum my_app.sapp
   stat -c "%s" my_app.sapp
   ```
3. **(Recommended) Sign with Ed25519:**
   - Generate a keypair offline (`scpkg keygen publisher.key`; never commit private keys).
   - Sign the canonical domain-separated payload:
     - Package: `AT32-SAPP-SIG-V1:<lowercase-sha256-of-artifact>`
     - Catalogue: `AT32-REPO-SIG-V1:<lowercase-sha256-of-catalog.json>`
   - Embed the signature envelope in `catalog.json`:
     ```json
     "signature": {
       "key_id": "olympus-official-2026",
       "algorithm": "ed25519",
       "value": "<128-hex-char Ed25519 signature>"
     }
     ```
   - Clients verify the signature in the Rust host TCB via `sys.verify_ed25519(pubkey_hex, payload, sig_hex)` through `emporium.trust` (which strictly rejects algorithm downgrades).
4. **Validate before pushing:**
   ```bash
   python3 scripts/validate_catalog.py
   ```

### 5.13 Guide: Syrinx APU Sound Design, OS/UI Chimes & `audio_kit.slib`

The **Syrinx APU** (`22,050 Hz` output) provides **8 polyphonic PSG voices** (voices `0..7` with dual-oscillator mixing, ADSR envelopes, pitch sweeps, vibrato/tremolo LFOs, saturation, and configurable bit depth) plus a **PCM streaming channel** (`audio.push_pcm`) and an **`.lpsq` music sequencer**.

#### 1. Built-In Syrinx Patch Bank (19 Presets)
| Category | Patch Names | Typical Use |
| :--- | :--- | :--- |
| **UI / OS Chimes** | `"ui_click"`, `"ui_tick"`, `"ui_open"`, `"ui_close"`, `"ui_confirm"`, `"ui_notify"`, `"ui_warn"`, `"ui_error"` | Tactile clicks, hover pips, window open/close, confirmations, alerts & fault tones |
| **Melodic Synth** | `"chime"`, `"lead"`, `"bass"`, `"pad"` | `audio.play_note` melodies, basslines, chords, and OS startup/shutdown triads |
| **Arcade / Game** | `"blip"`, `"coin"`, `"hit"`, `"crit"`, `"player_hurt"`, `"spark"`, `"potion"` | Pickups, menu blips, combat impacts, spells, and healing effects |

#### 2. Using `audio_kit.chimes` for Consistent OS & UI Audio
Instead of calling raw `audio.play_sfx("spark", ...)` everywhere, import `audio_kit` for cooldown-throttled UI chimes, chords, and non-blocking arpeggios:

```lua
local audio_kit = require("audio_kit")
local chimes = audio_kit.chimes

chimes.click()      -- crisp 14 ms button click (25 ms cooldown)
chimes.tick()       -- soft menu / slider tick
chimes.open()       -- rising window/dialog open chime
chimes.close()      -- falling window/dialog close chime
chimes.confirm()    -- warm C5 -> G5 positive tone
chimes.notify()     -- clean E5 -> A5 bell notification
chimes.warn()       -- amber warning tone
chimes.error()      -- low damped fault tone
chimes.boot()       -- non-blocking Olympus OS startup triad (C5-E5-G5-C6)
chimes.shutdown()   -- gentle descending shutdown triad (G5-E5-C5)

-- Custom chords (simultaneous on voices 4..7) & arpeggios (via task.spawn)
chimes.play_chord("pad", { "C4", "E4", "G4", "B4" }, 0.45, 0.35)
chimes.play_arpeggio("lead", { "A4", "C5", "E5", "A5" }, 65, 0.18, 0.4)
```

#### 3. Direct Voice Control (`audio.play_note`) & Procedural PCM (`audio.push_pcm`)
- **Melodic notes across 8 voices:** `audio.play_note(channel, patch, note, duration, vol, pan)` lets you layer bass (`ch 0`, `"bass"`), chords (`ch 1..3`, `"pad"`), and lead (`ch 4`, `"lead"`) simultaneously with stereo panning (`-1.0..1.0`).
- **Custom procedural waveforms via PCM:** When you need a sound outside the PSG patch bank (e.g. filtered sweep, speech blip, or custom drum), synthesize an `11,025 Hz` stereo `u8` (or `i16` LE) byte string in Lua and stream it with `audio.push_pcm(bytes, "u8")`:
  ```lua
  -- Synthesize a 100 ms 660 Hz sine ping at 11,025 Hz stereo u8
  local frames = 1102
  local buf = {}
  for i = 0, frames - 1 do
      local t = i / 11025
      local env = math.max(0, 1.0 - i / frames)
      local s = math.floor(128 + math.sin(2 * math.pi * 660 * t) * 90 * env)
      local ch = string.char(s, s) -- stereo L+R
      buf[#buf + 1] = ch
  end
  audio.push_pcm(table.concat(buf), "u8")
  ```
- **Music tracks (`.lpsq` / `.wav`):** Convert MIDI tracks into compact `.lpsq` sequences with `audconv song.mid user://song.lpsq --tps 60` (or `scpkg convert-midi`) and play them with `audio.play_music("user://song.lpsq", true)`.

### 5.14 Demo: Procedural Terrain & Chime Showcase (`noise.slib`, `random.slib`, `audio_kit.slib`)

Generates a deterministic 40×14 ANSI-colored heightmap using `noise.fbm2d` and `random.new(seed)`, selects a biome with weighted selection, and plays a notification chime when complete:

```lua
local noise     = require("noise")
local random    = require("random")
local audio_kit = require("audio_kit")

local SEED = 421337
local W, H = 40, 14

local rng = random.new(SEED)
local biome = rng:weighted({
    { value = "Aegean Coast",   weight = 3 },
    { value = "Arcadian Woods", weight = 3 },
    { value = "Spartan Peaks",  weight = 2 },
    { value = "Helios Dunes",   weight = 2 },
})

local function glyph_for(h)
    if h < 0.30 then return "~", "\27[34m" end -- water
    if h < 0.40 then return ".", "\27[33m" end -- sand / shore
    if h < 0.62 then return ",", "\27[32m" end -- grass / plains
    if h < 0.78 then return "^", "\27[37m" end -- hills
    return "A", "\27[1;37m"                    -- peaks
end

term.print("\27[1;36m=== SLIB TERRAIN SYNTH DEMO ===\27[0m")
term.print("Seed: " .. tostring(SEED) .. "  |  Biome: " .. tostring(biome))
term.print("")

local water, land, peaks = 0, 0, 0
for y = 0, H - 1 do
    local row = {}
    for x = 0, W - 1 do
        local h = noise.fbm2d(x * 0.14, y * 0.22, 3, 2.0, 0.5, SEED)
        local n = math.max(0.0, math.min(1.0, (h + 1.0) * 0.5))
        local ch, col = glyph_for(n)
        if n < 0.30 then
            water = water + 1
        elseif n < 0.78 then
            land = land + 1
        else
            peaks = peaks + 1
        end
        row[#row + 1] = col .. ch
    end
    term.print(table.concat(row) .. "\27[0m")
end

local spawn_x = rng:int(1, W)
local spawn_y = rng:int(1, H)
term.print("")
term.print(string.format("Tiles: water=%d land=%d peaks=%d | Spawn=(%d,%d)", water, land, peaks, spawn_x, spawn_y))

if audio_kit and audio_kit.chimes then
    audio_kit.chimes.notify(0.35)
end
```

### 5.15 Demo: Atomic Save, Compression & Crypto Verification (`data.slib`, `zro.slib`, `crypto.slib`)

Serializes game state with `data.json`, compresses it with `zro.compress_rle`, computes `crypto.sha256` and `crypto.hmac_sha256`, commits both files atomically via `fs.commit_batch`, reloads and verifies with `crypto.constant_time_eq`, then cleans up:

```lua
local data   = require("data")
local zro    = require("zro")
local crypto = require("crypto")

local SAVE_PATH = "ram://demo_save.zr1r"
local META_PATH = "ram://demo_save.meta.json"
local SECRET    = "olympus-demo-local-key"

term.print("\27[1;36m=== SLIB SECURE ARCHIVE DEMO ===\27[0m")

local inventory = {}
for i = 1, 20 do
    inventory[i] = { item = "bronze_arrow", qty = 10, slot = i }
end
local state = {
    player = "Atalanta",
    level = 9,
    gold = 1280,
    region = "Arcadia",
    inventory = inventory,
}

local raw_json = data.json.encode(state)
local packed   = zro.compress_rle(raw_json)
local digest   = crypto.sha256(packed)
local mac      = crypto.hmac_sha256(SECRET, digest)

local meta_json = data.json.encode({
    sha256 = digest,
    hmac   = mac,
    raw_bytes = #raw_json,
    packed_bytes = #packed,
})

local n_ops, err = fs.commit_batch({
    { path = SAVE_PATH, data = packed },
    { path = META_PATH, data = meta_json },
})
assert(n_ops == 2, "commit_batch failed: " .. tostring(err))

local ratio = math.floor((#packed / math.max(1, #raw_json)) * 100)
term.print(string.format("Saved %d B -> %d B (%d%% of original)", #raw_json, #packed, ratio))
term.print("SHA-256: " .. digest:sub(1, 24) .. "...")

local loaded_packed = assert(fs.read(SAVE_PATH))
local loaded_meta   = data.json.decode(assert(fs.read(META_PATH)))
local actual_sha    = crypto.sha256(loaded_packed)
local actual_mac    = crypto.hmac_sha256(SECRET, actual_sha)

assert(crypto.constant_time_eq(actual_sha, loaded_meta.sha256), "SHA-256 mismatch!")
assert(crypto.constant_time_eq(actual_mac, loaded_meta.hmac), "HMAC mismatch!")

local restored_json = assert(zro.decompress_rle(loaded_packed))
local restored      = data.json.decode(restored_json)
assert(restored.player == "Atalanta" and restored.level == 9 and #restored.inventory == 20)

term.print("\27[32mVerified OK:\27[0m " .. restored.player .. " Lv." .. tostring(restored.level) .. " (" .. restored.region .. ")")

fs.commit_batch({
    { path = SAVE_PATH, delete = true },
    { path = META_PATH, delete = true },
})
term.print("Cleaned up ram:// demo files.")
```

### 5.16 Demo: Syrinx APU Chime Soundboard (`ui.slib`, `audio_kit.slib`)

Works inside Olympus Desktop **and** directly from the bare shell via the Standalone UI Harness:

```lua
local ui        = require("ui")
local audio_kit = require("audio_kit")
local chimes    = audio_kit.chimes

local last_played = "Click any button to play a Syrinx APU sound."

local win = ui.create_window({
    title = "Syrinx Chime Board",
    x = 120, y = 70, w = 420, h = 220,
    min_w = 340, min_h = 190,
})

local buttons = {
    { label = "Click",    fn = function() chimes.click() end },
    { label = "Tick",     fn = function() chimes.tick() end },
    { label = "Open",     fn = function() chimes.open() end },
    { label = "Close",    fn = function() chimes.close() end },
    { label = "Confirm",  fn = function() chimes.confirm() end },
    { label = "Notify",   fn = function() chimes.notify() end },
    { label = "Warn",     fn = function() chimes.warn() end },
    { label = "Error",    fn = function() chimes.error() end },
    { label = "Boot",     fn = function() chimes.boot() end },
    { label = "Shutdown", fn = function() chimes.shutdown() end },
    { label = "Pad Chd",  fn = function() chimes.play_chord("pad", { "C4", "E4", "G4", "B4" }, 0.45, 0.35) end },
    { label = "Lead Arp", fn = function() chimes.play_arpeggio("lead", { "A4", "C5", "E5", "A5" }, 65, 0.18, 0.38) end },
}

local cols = 4
local bw, bh = 88, 26
local gap_x, gap_y = 8, 8
for i, b in ipairs(buttons) do
    local col = (i - 1) % cols
    local row = math.floor((i - 1) / cols)
    local x = 16 + col * (bw + gap_x)
    local y = 44 + row * (bh + gap_y)
    win:add_button(b.label, x, y, bw, bh, function()
        b.fn()
        last_played = "Played: " .. b.label
        ui.mark_dirty()
    end)
end

win.on_draw = function(_w, cx, cy, _cw, ch)
    local t = ui.theme
    vdp.draw_text("Syrinx APU OS/UI Chimes (audio_kit.chimes)", cx + 16, cy + 16, 1, t.accent or 47, 2)
    vdp.draw_text(last_played, cx + 16, cy + ch - 24, 1, t.muted_text or t.text or 47, 2)
end
```

### 5.17 Demo: Shell & Terminal Interaction (`term` ANSI CSI, `sh`, `fs`)

Demonstrates terminal dimensions, mounted drives, live kernel/heap telemetry, ANSI SGR colors, shell pipelines (`echo` / `cat` / `grep` / `ls` / `rm`), and inline progress bars:

```lua
term.clear()
term.print("\27[1;36m+----------------------------------------------+\27[0m")
term.print("\27[1;36m|  AT-32 Shell & Terminal Interaction Demo     |\27[0m")
term.print("\27[1;36m+----------------------------------------------+\27[0m")
term.print("")

local cols, rows = term.get_size()
local mounts = fs.mounts()
term.print(string.format("Terminal : %dx%d", cols, rows))
term.print("Mounts   : " .. table.concat(mounts, ", "))

if sys and sys.memory_info then
    local mi = sys.memory_info()
    local k_kb = math.floor((mi.kernel_used or 0) / 1024)
    local k_tot = math.floor((mi.kernel_total or 0) / 1024)
    local h_kb = math.floor((mi.vm_heap_used or mi.heap_used or 0) / 1024)
    term.print(string.format("Kernel   : %d / %d KiB | Lua Heap: %d KiB", k_kb, k_tot, h_kb))
end
term.print("")

local colors = {
    { code = "31", name = "RED" },
    { code = "32", name = "GRN" },
    { code = "33", name = "YEL" },
    { code = "34", name = "BLU" },
    { code = "35", name = "MAG" },
    { code = "36", name = "CYN" },
}
local swatch = {}
for _, c in ipairs(colors) do
    swatch[#swatch + 1] = "\27[1;" .. c.code .. "m[" .. c.name .. "]\27[0m"
end
term.print("ANSI SGR : " .. table.concat(swatch, " "))
term.print("")

if _G.sh and _G.sh.execute_line then
    term.print("\27[1;33mRunning shell commands via sh.execute_line:\27[0m")
    _G.sh.execute_line("echo alpha > ram://sh_demo.txt")
    _G.sh.execute_line("echo olympus_os >> ram://sh_demo.txt")
    _G.sh.execute_line("echo beta >> ram://sh_demo.txt")
    _G.sh.execute_line("cat ram://sh_demo.txt | grep olympus")
    _G.sh.execute_line("ls ram://")
    _G.sh.execute_line("rm ram://sh_demo.txt")
else
    term.print("Shell table unavailable; running direct VFS demo.")
    fs.write("ram://sh_demo.txt", "alpha\nolympus_os\nbeta\n")
    term.print(fs.read("ram://sh_demo.txt") or "")
    fs.delete("ram://sh_demo.txt")
end

term.print("")
if term.replace_progress then
    for pct = 0, 100, 25 do
        local filled = math.floor(pct / 5)
        local bar = "[" .. string.rep("#", filled) .. string.rep("-", 20 - filled) .. "] " .. pct .. "%"
        term.replace_progress("Progress: " .. bar, pct == 0)
    end
else
    term.print("Progress: [####################] 100%")
end
term.print("\27[32mDone!\27[0m")
```

---

## Appendix: Recent Olympus OS Subsystems & APIs

### A.1 Materialized OS Data (`sys://`)
Core presentation and system definitions are materialized as inspectable files under `sys://`:
- **Fonts (`sys://fonts/*.sfont`):** Loadable 8×8 bitmap font format (`SFNT` 16-byte header + 1,024-byte bitmap). *Logos Code* (`MONO_FONT_8X8`) is the default shell and BIOS font (`at32-term` printable ASCII `32..=126`). Guest APIs: `vdp.load_font`, `vdp.set_font`, `ui.list_fonts()`.
- **Themes (`sys://themes/*.theme`):** Six contrast-verified plain-text theme files (`olympus`, `aegean`, `helios`, `arcadia`, `sparta`, `marble`). Guest APIs: `ui.reload_themes()`, `ui.list_themes()`.
- **Services (`sys://services/services.conf`):** Declarative configuration for cooperative background daemons.
- **Modular Desktop (`sys://bin/desktop/`):** Split into `desktop.lua` plus `launcher.lua`, `icons.lua`, and `menus.lua` (with duplicate launcher stems deduplicated against built-in apps).

### A.2 Verb & Intent Router (`ui.intents`)
Decouples app launches from hardcoded `rom://` paths across Hermes, Apollo, Clio, Athena, and Emporium:
- Keys handlers by verb (`open`, `view`, `edit`, `play`, `extract`) and extension/MIME pattern.
- Emporium automatically registers and unregisters package intents during install and uninstall.

### A.3 Live Capability Grants & Scoped Paths (`ui.perms`)
Runtime enforcement complementing `QuotaTracker`:
- Supports path-scoped grants (e.g. write access limited to a specific `user://` subdirectory) and live revocation in Athena Settings without restarting Olympus OS.
- Emporium surfaces requested permissions prior to install and only persists explicitly granted capabilities.

### A.4 Cooperative Zero-Idle Service Supervisor (`_G.service`)
Zero-idle background daemons managed in `std.slib` (`rom/lib/std.slib` / `sys://lib/std.slib`):
- Services sleep with zero coroutine resumes until woken by timer, topic emit, or explicit wake.
- API: `service.register(name, fn, opts)`, `service.unregister(name)`, `service.start(name)`, `service.stop(name)`, `service.wake(name, payload)`, `service.emit(topic, payload)`, `service.list()`, `service.tick(now, budget)`, `service.pause_for_game(bool)`, `service.is_paused_for_game()`.
- Automatic restart on trap with exponential backoff; displayed distinctly as `SVC` rows in Argus System Monitor.

### A.5 Fair-Share Cycle Budgets
`_G.task.tick()` partitions the remaining virtual cycle pool across three priority classes:
- **`foreground` (65%):** Runs first for responsive UI; unused share rolls over to `background`.
- **`background` (25%):** Round-robin cooperative scheduling across background jobs.
- **`service` (10%):** Reserved slice for `_G.service.tick(now, budget)`.
- API: `task.set_priority(id, class)`, `task.budgets()`. Per-tick usage (`cycles_last`) is visible on `TSK` rows in Argus.

### A.6 Deterministic Crash Capsules (`_G.crash`)
Captures compact post-mortem `.crash` files under `user://.local/state/crashes/` whenever a task, service, or isolated process traps:
- Stores source (`proc` / `task` / `service` / `manual`), ID, optional version/SHA-256/crash count, tick & uptime, error string, Lua traceback (`debug.traceback`), CPU/VDP/SCP cycle snapshot, kernel/app/heap/VRAM memory snapshot, and a 16-entry `recent_events` ring buffer.
- API: `crash.capture(opts)`, `crash.log_event(tag, msg)`, `crash.list()`, `crash.read(name_or_path)`, `crash.clear()`.
- Viewable from Argus System Monitor (**Options → Crash Capsules (N)**), opening via `ui.intents.open`.

### A.7 Host-Side Atomic VFS Primitives
Implemented in `VfsManager` (`at32-fs`) and exposed to Lua (`at32-script`):
- **`fs.swap(path_a, path_b) -> true | (nil, err)`:** 3-way sibling rename with rollback on host-backed mounts (`user://`, `sys://`), or content swap with rollback on `ram://`. Both paths must share the same writable mount.
- **`fs.commit_batch(ops) -> count | (nil, err)`:** All-or-nothing batch write/replace/delete with upfront permission checks, sibling `.tmp`/`.bak` staging, and reverse-order rollback on any error. Entry forms: `{ path = "...", data = "..." }`, `{ path = "...", delete = true }`, `{ "...", "..." }`, or `{ "...", false }`.

### A.8 Host-Verified Ed25519 Signatures
Asymmetric signature verification in the Rust host TCB reusing `at32_package::crypto::VerifyingKey`:
- **`sys.verify_ed25519(pubkey_hex, payload, sig_hex) -> boolean [, err]`:** Validates 32-byte public key (64 hex chars) and 64-byte signature (128 hex chars) with deterministic native cycle accounting.
- Integrated into `emporium.trust` (`algorithm = "ed25519"`), enforcing strict `key_alg == sig_alg` matching to prevent downgrade attacks from Ed25519 to `hmac-sha256`.
- Domain-separated payloads: `AT32-SAPP-SIG-V1:<sha256>` (packages) and `AT32-REPO-SIG-V1:<sha256(catalog.json)>` (catalogues).
- Emporium uses `fs.commit_batch` for atomic installs, rollbacks, and `registry.json`/`repos.json`/`keyring.json` persistence, fails closed if package bytes cannot be read for SHA-256 verification, and caches detail-view signature verification instead of running crypto every 60 Hz frame.

### A.9 Bare-Shell Game Mode & Standalone UI Harness
Allows games and standalone UI `.sapp` apps to run directly on the bare shell (`sys://bin/sh.lua`) with maximum SysRAM, Prisma VRAM, and cycle headroom:
- **`desktop.unload(opts)`:** Tears down windows, icons, menus, wallpaper VRAM handles, and app singletons; invokes `sys.gc()`; writes an optional `ram://game_mode_return.json` bookmark (`return_to`: `"desktop"` | `"clio"` | `"shell"`). Also exposed via **System → Exit to Shell**.
- **Clean screen handoff:** Both `sh/cmds_apps.lua` (`run`) and host `launch_child_process` clear `term` and all VDP planes (`plane1_world`, `plane2_detail`, `plane3_interface`) before foreground child execution.
- **Game Mode triggers:** `run --game <script.lua | app.sapp>`, launching a `type = "game"` `.sapp` via `app.launch` or Emporium, and Clio **Run (Game Mode)**. Pauses cooperative background daemons via `service.pause_for_game(true)`.
- **Exit & return:** When the foreground process exits or crashes, `sh.tick()` unpauses services, records crash capsules on faults, and consumes `ram://game_mode_return.json` to reload Desktop (and reopen Clio on the edited file when `return_to == "clio"`).
- **Standalone UI Harness (`ui.slib`):** `ui.enter_standalone_mode(win)` / `ui.exit_standalone_mode()` activate automatically when a UI `.sapp` creates a window with no active desktop, clearing shell text, maximizing the primary window to `720×432`, wiring `_G.at32_tick`/`_G.at32_render`, and calling `sys.exit(0)` when the last window closes.

### A.10 Pegasus Mail (`pegasus.sapp`) & Native `mail.*` Bridge
Minimal, stateless email reader (`rom://apps/pegasus.sapp`, manifest ID `system.pegasus`) designed for browsing folders, reading messages, and downloading attachments to `user://Downloads/` with **zero local mail caching**:
- **Native Credential Vault (`at32-net/src/mail_vault.rs`):** All secrets stay strictly in Rust and are encrypted on disk (`user://.config/pegasus_accounts.vault`, magic `AT32MV01`) using **`ring` ChaCha20-Poly1305** + **PBKDF2-HMAC-SHA256** (`100,000` rounds, 16-byte OS CSPRNG salt, 12-byte OS CSPRNG nonce, AAD `AT32-MAIL-VAULT-V1`). Raw passwords/tokens are **never** returned to Lua; decrypted buffers are zeroized on `mail.lock_vault()` / drop.
- **Native Async IMAP4rev1 Bridge (`at32-net/src/mail_imap.rs`):** Supports plain loopback TCP and implicit TLS (`rustls` + `webpki-roots`, port `993`) with a `10 MiB` message/attachment cap, minimal RFC 5322/2045 multipart MIME parsing, and background thread execution polled via `mail.poll(req_id)`.
- **Capabilities:** All transport calls (`connect_test`, `list_folders`, `fetch_headers`, `fetch_body`, `set_flags`) require **`Capability::NetConnect`**. `mail.fetch_attachment` additionally requires **`Capability::FsWrite`** and validates destination paths via `VfsManager::resolve_host_path`.
- **Guest API (`mail.*`):**
  - Vault: `mail.unlock_vault(passphrase, [vpath])`, `mail.lock_vault()`, `mail.vault_status()`, `mail.list_accounts()`, `mail.save_account(profile, [secret])`, `mail.remove_account(id)`, `mail.is_account_authenticated(id)`.
  - Transport: `mail.connect_test(account_id)`, `mail.list_folders(account_id)`, `mail.fetch_headers(account_id, folder, [offset], [limit])`, `mail.fetch_body(account_id, folder, uid)`, `mail.fetch_attachment(account_id, folder, uid, part_id, dest_vpath)`, `mail.set_flags(account_id, folder, uids, flags, [add])`, `mail.poll(req_id)`.
- **Pegasus UI:** Starts maximized with a standardized top-bar dropdown menu (`File`, `View`, `Message`, `Accounts`, `Help`), 3-pane layout (`Folders` | `Message List` | `Reader`), smart right-click context menus, clickable URLs opening in **Apollo Browser**, and attachment download chips. Supports both Mode A (`mail.*` native IMAP) and Mode B (loopback HTTP-to-IMAP JSON bridge).

### A.11 Edge-Dockable Stacked Toolbars (`ui_kit.toolbar` & `Dock`)
Reusable toolbar & palette strip system exported from `rom://lib/ui_kit.slib` (`require("ui_kit.toolbar")`), paired with smart edge-flipping in `ui.show_context_menu` (including `prefer_up` and `prefer_left`):
- **Single Toolbar (`toolbar.new(opts)`):**
  - Supports `edge = "top" | "bottom" | "left" | "right"`, `id`, `visible`, `thickness`, `pad`, `gap`, and `items`.
  - Item kinds: `button`, `menu` (dropdown with automatic screen-edge flipping), `group` (boxed button row like formatting controls), `swatch` (color palette box), `sep`, `spacer`, and `label`.
  - Methods: `bar:layout(rx, ry, rw, rh) -> cx, cy, cw, ch`, `bar:draw(ui, vdp)`, `bar:hit_test(px, py)`, `bar:on_mouse_move(px, py) -> tip`, `bar:on_mouse_down(px, py, btn, ui)`, `bar:set_active(id, bool)`, `bar:set_disabled(id, bool)`, `bar:set_label(id, text)`, `bar:set_visible(bool)`, `bar:set_edge(edge)`.
- **Stacked Dynamic Dock (`toolbar.new_dock([bars])`):**
  - Manages any number of toolbars stacked outer-edge inward across all 4 edges.
  - Methods: `dock:add(bar [, index])`, `dock:remove(id)`, `dock:find(id)`, `dock:set_visible(id, bool)` (collapses space automatically), `dock:move(id, new_edge [, index])` (runtime re-dock + automatic dropdown flip), `dock:layout(rx, ry, rw, rh) -> cx, cy, cw, ch`, `dock:content_rect()`, `dock:draw(ui, vdp)`, `dock:on_mouse_move(px, py) -> tip`, `dock:on_mouse_down(px, py, btn, ui)`.

### A.12 Cooperative OS Services, System Hotkeys & Multi-Line Selection
- **Cooperative OS Services (`sys://services/`):**
  - Managed via `sys://services/services.conf` (`name|trigger|interval_or_topic|group|enabled|script`) and loaded once on Desktop boot by `sys://services/loader.lua` (skipped automatically during Bare-Shell Game Mode).
  - **Enabled Tier-1 `SYS` services:** `sys.notify` (`notify.push`), `sys.crash_watch` (`crash.captured` → `ram://crash_counts.json`), `sys.prefs_sync` (`prefs.changed`), `sys.ram_trim` (`timer` `60000` ms, >85% GC watchdog), `sys.health_snapshot` (`diag.snapshot` → `ram://health.json`).
  - **Opt-in Tier-2 services (disabled by default):** `emporium.update_check` (`timer` `3600000` ms), `pegasus.mail_check` (`mail.check`, vault-unlock aware, zero mail caching).
  - Shell control: `svc [list | start <name> | stop <name> | wake <name> [payload] | emit <topic> [payload] | reload]`.
  - `crash.capture()` emits `service.emit("crash.captured", entry)` automatically.
- **In-Process Hotkeys Dispatch (`_G.hotkeys` in `std.slib`):**
  - `hotkeys.bind(combo, fn [, opts])`, `hotkeys.unbind(combo)`, `hotkeys.dispatch(combo, win [, ctx])`.
  - Default bindings route to standard window hooks (`ctrl+s` → `on_save`, `ctrl+c` → `on_copy`, `ctrl+x` → `on_cut`, `ctrl+v` → `on_paste`, `ctrl+a` → `on_select_all`, `ctrl+z` → `on_undo`, `ctrl+y` → `on_redo`, `ctrl+f` → `on_find`, `ctrl+w` → `on_close_hotkey`).
  - Apps opt out (`win.hotkey_overrides["ctrl+c"] = false`) or override with a function. Wired directly in `ui/input.lua` before `w.on_key`.
- **Multi-Line Text Selection (`ui_kit.selection`):**
  - Reusable line-array selection & highlight helper (`selection.new()`): `start(line, col)`, `extend(line, col)`, `finish()`, `clear()`, `select_all(lines)`, `normalized()`, `get_text(lines)`, `hit_pos(...)`, and `draw(...)`.





### A.13 Olympus UI Framework v2 (Milestones 1–8)

Key reliability, window-management, widget, layout, and theming upgrades in `rom://lib/ui.slib`:

- **Permissions & Canonical VFS Scopes (`ui.perms`)**:
  - `ui.perms.check(app_id, cap, vpath)` validates schemes (`scheme://`), normalizes `\`/`//`/`.`/`..` without escaping the scheme root, and enforces path-component boundaries (`user://Documents/` allows `user://Documents/file.txt` and denies `user://DocumentsPrivate/file.txt`).
  - Denying `ui.perms.request_consent(...)` preserves all previously granted capabilities and scopes.
- **Window Geometry, 8-Direction Resizing & Edge-Collision Snapping**:
  - `ui.WORK_AREA`, `ui.snap_config` (`edge_threshold = 8`, `release_threshold = 18`, `enabled = true`), `ui.resize_config` (`edge_size = 5`, `corner_size = 10`, `enabled = true`).
  - `win:set_state("normal" | "maximized" | "snapped_left" | "snapped_right" | "fullscreen")` manages restore bounds and prevents invalid state combinations.
  - `ui.get_resize_zone(win, px, py)` + `ui.apply_resize_bounds(sb, zone, dx, dy, constraints)` implement 8-direction resizing (`n/s/e/w/nw/ne/sw/se`) preserving opposite edges on min/max clamps with matching cursors (`resize_ns`, `resize_ew`, `resize_nwse`, `resize_nesw`).
  - `ui.detect_snap(win, prev_snap)` evaluates window bounds against `ui.WORK_AREA` with corner priority (`top-left → left`, `top-right → right`, `top → max`) and hysteresis; snapping commits on pointer release.
- **Lifecycle Safety**:
  - `win:close()` guards against re-entrant calls, cancels drag/resize/capture/snap previews, and closes child modal windows (`parent_id`).
  - `ui/render.lua` snapshots `w.widgets`, skips destroyed/closing windows, and restores clip rects after custom `on_draw` callbacks.
- **Standard Widget Contract & Controls**:
  - Every widget provides `:set_enabled(bool)`, `:set_visible(bool)`, `:set_position(x, y)`, `:set_size(w, h)`, `:set_tooltip(text)`, and `:destroy()`.
  - Built-in controls: `add_checkbox`, `add_toggle`, `add_radio`, `add_slider`, `add_progress_bar`, `add_dropdown`, `add_listbox`.
- **Layout Containers**:
  - `win:add_panel({ x, y, w, h, padding, spacing, layout })`, `win:add_row(opts)`, `win:add_column(opts)`, and `win:add_grid({ cols, spacing, padding })` reflow automatically on window resize.
- **Theme Validation, Preview & Text Measurement**:
  - `ui.validate_theme(theme)`, `ui.preview_theme(name)`, `ui.commit_theme()`, `ui.cancel_theme_preview()`, and `ui.measure_text(text, font_w, line_h)`.
- **Scrollable & Searchable Dropdowns + Toolbar Overflow**:
  - `ui.show_context_menu(x, y, items, opts)` supports automatic screen-bound scrolling (`^`/`v`, wheel, `↑`/`↓`/`Enter`), optional edge-slotted live search (`opts.search = true`), and `tag`/`sub` details.
  - `ui_kit.toolbar` automatically collapses overflowing items into a trailing `>>` dropdown.

### A.14 Standalone Builds & Host API v1.0.0 (`at32-deploy`, `host.*`, `storage.*`, `config.*`)

The same `.sapp` game or application can run inside **Olympus OS** or ship as a self-contained **Standalone Build** without changing its Lua code (`crates/at32-core/src/host/standalone.rs`, `crates/at32-core/src/bin/at32_deploy.rs`, `crates/at32-script/src/api/host.rs`):

- **Deployment Tool (`at32-deploy`):**
  - `at32-deploy validate <standalone.toml>` — validates `standalone.toml` (`schema_version = 1`, `[application]`, `[target]`, `[branding]`, `[standalone]`, `[host]`) and verifies the referenced `.sapp` package (rejects `.slib`).
  - `at32-deploy build <standalone.toml> [--out <dir>] [--runtime-bin <path>]` — produces a distributable folder under `dist/<executable_name>/` containing the branded runtime binary, `.sapp` payload, and `standalone.toml`.
  - `at32-deploy inspect <dist_game_dir>` / `at32-deploy clean <standalone.toml> [--out <dir>]`.
  - Runtime auto-detects `standalone.toml` next to the executable (or accepts `--standalone <path>`), booting directly into the packaged `.sapp` with `FileHostBackend` instead of BIOS/Olympus when `show_bios = false` and `show_olympus = false`.
- **Host Capabilities (`at32-services`):**
  - `Capability::StorageGame` — gates `storage.*` and `config.*` persistence.
  - `Capability::HostWindow` — gates `host.window.*` and `host.display.*` mutations.
  - `Capability::HostAudio` — gates `host.audio.*` mutations (separate from Syrinx APU synthesis).
- **Guest Host API v1.0.0 (`app.*`, `host.*`, `storage.*`, `config.*`):**
  - **`app`:** `app.get_identity() -> { id, name, version, environment }`, `app.get_version()`, `app.get_environment() -> "olympus"|"standalone"`, `app.get_api_version() -> "1.0.0"`, `app.request_exit([code]) -> "applied"|"pending"|(nil, err)`, plus event helpers `app.on_suspend(fn)`, `app.on_resume(fn)`, `app.on_shutdown(fn)`, `app.on_focus(fn)`.
  - **`host.window`:** `get_info() -> { mode, width, height, focused, monitor_index, resizable, title }`, `set_mode("windowed"|"borderless"|"fullscreen")`, `set_size(w, h)`, `set_title(title)`.
  - **`host.display`:** `get_info() -> { physical_width, physical_height, virtual_width, virtual_height, scale_factor, vsync, scaling, frame_rate_limit, refresh_rate_hz, monitor_count }`, `set_vsync(bool)`, `set_scaling("integer"|"fit"|"fill"|"stretch")`, `set_frame_rate_limit(fps|nil)`.
  - **`host.audio`:** `get_info() -> { volume, muted, supported }`, `get_volume()`, `set_volume(0.0..1.0)`, `is_muted()`, `set_muted(bool)`.
  - **`host.events`:** `poll() -> event[]`, `on(event_type, fn)`, `dispatch() -> count`.
  - **`storage` (namespaced save slots):** `save(slot, data, [format_version = 1]) -> (true, meta) | (nil, err)`, `load(slot) -> (data, format_version) | (nil, err)`, `delete(slot) -> bool | (nil, err)`, `exists(slot) -> bool`, `list() -> meta[]`.
  - **`config` (typed JSON key/value store):** `get(key, [default]) -> val`, `set(key, val) -> true | (nil, err)`, `delete(key) -> bool | (nil, err)`, `keys() -> string[]`, `flush() -> true | (nil, err)`.

