# 🏂 SSX 3 — Community Android & Handheld Port

<p align="center">
  <a href="https://github.com/dmillerzx/SSX3RecompAndroid/releases/latest">
    <img src="https://img.shields.io/github/v/release/dmillerzx/SSX3RecompAndroid?label=Latest%20Android%20APK&color=brightgreen&style=for-the-badge" alt="Latest Android APK">
  </a>
  <a href="https://github.com/dmillerzx/SSX3RecompAndroid/releases">
    <img src="https://img.shields.io/badge/Platform-Android%20arm64--v8a-blue?style=for-the-badge&logo=android" alt="Platform: Android arm64-v8a">
  </a>
  <img src="https://img.shields.io/badge/Graphics-Vulkan%201.1%2B%201080p%2060FPS-red?style=for-the-badge&logo=vulkan" alt="Vulkan 1.1+ 1080p 60FPS">
  <a href="https://apps.obtainium.imranr.dev/redirect?r=obtainium://add/https://github.com/dmillerzx/SSX3RecompAndroid">
    <img src="https://img.shields.io/badge/Updates-Obtainium%20Ready-purple?style=for-the-badge" alt="Obtainium Ready">
  </a>
  <img src="https://img.shields.io/badge/Verified-Retroid%20Pocket%205-blueviolet?style=for-the-badge" alt="Verified on Retroid Pocket 5">
  <a href="https://github.com/dmillerzx/SSX3RecompAndroid/blob/main/LICENSE">
    <img src="https://img.shields.io/github/license/dmillerzx/SSX3RecompAndroid?style=for-the-badge&color=lightgrey" alt="License">
  </a>
  <img src="https://img.shields.io/badge/Game%20Data-BYOD%20Required-blue?style=for-the-badge" alt="BYOD Required">
  <a href="https://github.com/sponsors/dmillerzx">
    <img src="https://img.shields.io/badge/Sponsor-%40dmillerzx-pink?style=for-the-badge&logo=githubsponsors" alt="Sponsor @dmillerzx">
  </a>
  <a href="https://ko-fi.com/dmillerzx">
    <img src="https://img.shields.io/badge/Ko--fi-%40dmillerzx-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi @dmillerzx">
  </a>
  <a href="https://playported.com/ports/1080-ssx-3/">
    <img src="https://img.shields.io/badge/Listed%20on-PlayPorted-2ea44f?style=for-the-badge" alt="Listed on PlayPorted">
  </a>
  <br>
  <a href="https://github.com/dmillerzx/SSX3RecompAndroid/issues">
    <img src="https://img.shields.io/github/issues/dmillerzx/SSX3RecompAndroid?style=for-the-badge&color=orange" alt="GitHub Issues">
  </a>
  <a href="https://github.com/dmillerzx/SSX3RecompAndroid/releases">
    <img src="https://img.shields.io/github/downloads/dmillerzx/SSX3RecompAndroid/total?style=for-the-badge&color=teal" alt="Total Downloads">
  </a>
  <a href="https://github.com/dmillerzx/SSX3RecompAndroid/commits/main">
    <img src="https://img.shields.io/github/last-commit/dmillerzx/SSX3RecompAndroid/main?style=for-the-badge&label=Last%20Commit&color=blue" alt="Last Commit">
  </a>
  <a href="https://github.com/dmillerzx/SSX3RecompAndroid/actions/workflows/android-ci.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/dmillerzx/SSX3RecompAndroid/android-ci.yml?branch=main&style=for-the-badge&label=Android%20CI" alt="Android CI">
  </a>
</p>

> [!NOTE]
> **Native Android-Only Fork**: This repository is a community-driven fork maintained by [dmillerzx](https://github.com/dmillerzx) dedicated **exclusively to native Android (`arm64-v8a`) handheld releases** of **SSX 3 (Original Xbox, PAL)** — actively tuned and verified on the **Retroid Pocket 5** (Qualcomm Snapdragon 865, Adreno 650, Android 13).
>
> * **Android Releases Only**: We do **not** publish Windows, Linux, or macOS releases from this repository. Upstream desktop recompilation lives at [koenhendriks/SSX3-recomp](https://github.com/koenhendriks/SSX3-recomp), and the upstream Android port & `xboxrecomp` toolkit live at [DouglasHalse/SSX3RecompAndroid](https://github.com/DouglasHalse/SSX3RecompAndroid) and [DouglasHalse/xboxrecomp](https://github.com/DouglasHalse/xboxrecomp).
> * **No Game Assets**: This repository and its releases contain **no game data or copyrighted files**. You must provide your own legally obtained **SSX 3 (Original Xbox, PAL)** `.iso` or `.xiso` disc image (trimmed or redump).

> [!TIP]
> **Save Data, Cache & Checksum Verification**: Imported game files, saves, settings (`recomp.cfg`), pipeline caches (`vkr_pipe_*.bin`), and logs (`stderr.log`) live in `/sdcard/Android/data/com.douglashalse.ssx3/files/ssx3/` (back up this folder before uninstalling if a signing key ever rotates). Every release includes a `.sha256` file (`sha256sum -c ssx3-android-*.apk.sha256`).

| In-Game 1080p 16:9 Widescreen | Android Launcher |
| :---: | :---: |
| ![SSX 3 in-game widescreen with touch controls](docs/screenshots/33-android-touch-controls.jpg) | ![SSX 3 Android launcher home screen](docs/screenshots/54-launcher-android-home.png) |

---

### Upstream vs. This Fork

> **Latest Verified Build:** [`android-v0.2.11`](https://github.com/dmillerzx/SSX3RecompAndroid/releases/latest) — verified 1080p widescreen on Retroid Pocket 5 (Snapdragon 865 / Adreno 650)

| | Upstream (`DouglasHalse/SSX3RecompAndroid`) | This Fork (`dmillerzx/SSX3RecompAndroid`) |
| :--- | :--- | :--- |
| **Target Hardware** | High-end flagship Android (Galaxy S24 / Xclipse) | Adreno 650 / Vulkan 1.1 handhelds (RP5 primary target) |
| **APK Releases / Obtainium** | Upstream builds | Signed, Obtainium-ready APKs + `.sha256` checksums |
| **Key Additions** | Core Xbox recomp & Android port | `VkRenderPass` + `AHardwareBuffer` zero-copy, persistent pipeline cache, global `signals.log` cap, rebase invariant checks |
| **Issue Tracker** | Upstream tracker | [Android Issues](https://github.com/dmillerzx/SSX3RecompAndroid/issues) |

### What Makes This Android Fork Different

| Feature | Android Handheld Implementation |
| :--- | :--- |
| **VSH SPIR-V JIT & Pipeline Cache** | Compiles Xbox vertex shaders (`vsh_spv.c`) to Vulkan SPIR-V and persists compiled pipelines (`pcache_graphics`) across runs to eliminate repeat shader stutters |
| **AHardwareBuffer Zero-Copy & Triple Buffering** | Uses `VK_ANDROID_external_memory_android_hardware_buffer` (`VKR_FRAMES=3`) with `AHardwareBuffer` EGLImage presentation to avoid CPU framebuffer readback/upload stalls |
| **Vulkan 1.1 Render-Pass & TBDR Optimizations** | Supports `VkRenderPass` + `VK_KHR_push_descriptor` + `VK_EXT_extended_dynamic_state` on Vulkan 1.1 drivers, prefers `D24_UNORM_S8_UINT`, and deduplicates uniform buffers (`last_ub`) and stencil state (`last_st_words`) |
| **Fault-Log Cap & Watchdog Recovery** | Caps `signals.log` globally at 2,000 entries across all fault codes (`SEGV_MAPERR` / `SEGV_ACCERR`) to prevent multi-GB storage saturation, paired with upstream's `gpu.cfg` build-tagged recovery |
| **Preemptible Recompiled Code & Audio Servo** | Lifted with `--entry-stubs --back-edge-yield` for clean guest CPU yielding, paired with `xboxrecomp` time-based AAudio queue servo (48 kHz, 0 underruns) |
| **In-Place XISO Import & Rebase Guard** | Streams `.iso`/`.xiso` directly from Android SAF file descriptors (verifying PAL `default.xbe` before extracting ~2.1 GB), with [`scripts/verify_android_invariants.py`](scripts/verify_android_invariants.py) guarding Adreno 650 invariants across rebases |

---

### 🎮 Android Quick Start & Hardware Compatibility

1. **Download**: Grab the latest `ssx3-android-*.apk` from [GitHub Releases](https://github.com/dmillerzx/SSX3RecompAndroid/releases/latest).
2. **Import Disc Image**: Open **SSX 3**, tap **IMPORT**, and select your own PAL **SSX 3** `.iso` or `.xiso` disc image (trimmed or full redump). The app verifies the disc fingerprint and extracts game data into `Android/data/com.douglashalse.ssx3/files/ssx3/`.
3. **Diagnostic Logs**: Runtime and Vulkan diagnostics are written to `/sdcard/Android/data/com.douglashalse.ssx3/files/ssx3/stderr.log`.
4. **Obtainium Auto-Updates**: Add `https://github.com/dmillerzx/SSX3RecompAndroid` in Obtainium with APK filter `ssx3-android-.*\.apk$` to receive automatic updates.

| Device | GPU | Vulkan | Status |
| :--- | :--- | :--- | :--- |
| **Retroid Pocket 5 (RP5)**, Android 13, `arm64-v8a` | Qualcomm Adreno 650 (Snapdragon 865) | 1.1 | Verified 1080p widescreen, `VkRenderPass` + `AHardwareBuffer` zero-copy, persistent pipeline cache, 48 kHz audio, physical & touch controls |
| **Samsung Galaxy S24**, Android 16, `arm64-v8a` | Samsung Xclipse 940 | 1.3 | Verified (upstream baseline: boot, menus, races, save/load/delete, 48 kHz audio) |

---

### Handheld & On-Screen Controls

Physical Bluetooth/USB controllers work out of the box as Pad 0. In **Settings -> On-screen controls**, **Auto** (default) hides the touch overlay when a controller is used and restores it on screen touch; **On** and **Off** lock it on or off.

| Input | Action |
| :--- | :--- |
| **L / R Triggers** | **R** grabs; **L** tweaks a held grab and shoves on the ground |
| **D-Pad** | Steer and late spins/flips in the air (diagonals supported) |
| **A / B / X / Y** | Face buttons (zone diamond allows rolling/holding adjacent buttons) |
| **HAND** | Hand plant / hand spring (White + Black buttons) |
| **BACK / START** | Back / Pause |
| **Left / Right Touch Zones** | Virtual analog sticks (left steers/brakes, right performs board presses) |

---

### Building from Source (Android)

1. Run `scripts/setup.ps1` (or `scripts/setup.sh`) to prepare the `xboxrecomp` Python environment and NDK dependencies.
2. Place your PAL `default.xbe` and `data/` under `game/` and lift the XBE (`scripts/regen.ps1 lift`).
3. Verify Android invariants (`python scripts/verify_android_invariants.py`), configure/build `build-android/libmain.so` with the Android NDK (`aarch64`, API 33+), and package the APK with `android/build_apk.sh`.

---

### Credits & Legal

- **Desktop Static Recompilation & Vulkan Renderer**: [koenhendriks/SSX3-recomp](https://github.com/koenhendriks/SSX3-recomp)
- **Upstream Android Port & `xboxrecomp` Toolkit**: [DouglasHalse/SSX3RecompAndroid](https://github.com/DouglasHalse/SSX3RecompAndroid) and [DouglasHalse/xboxrecomp](https://github.com/DouglasHalse/xboxrecomp)
- **Gamepad Overlay Inspiration**: [LibertyRecompAndroid](https://github.com/vaduur/LibertyRecompAndroid)
- **License**: See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md). No copyrighted Microsoft/EA assets are included in this repository or its releases.

---

## More Android Ports

Check out my other native Android ports on [github.com/dmillerzx](https://github.com/dmillerzx) (**OutRun 2006**, **Castlevania: SotN**, **Diddy Kong Racing**, **Banjo-Kazooie**, **SSX 3**, **TimeSplitters Collection**), or track automatic APK updates with [Obtainium-Emulation-Pack](https://github.com/dmillerzx/Obtainium-Emulation-Pack).

---

## Support

Every port I maintain stays free and open source. If this build saved you some tinkering or brought a favorite game back to your handheld, you can toss a tip toward my AI dev usage and extra Mali/Snapdragon test hardware on [GitHub Sponsors](https://github.com/sponsors/dmillerzx), [Ko-fi](https://ko-fi.com/dmillerzx), or [Buy Me a Coffee](https://buymeacoffee.com/dmillerzx). Zero pressure—just playing it and filing bug reports helps plenty.
