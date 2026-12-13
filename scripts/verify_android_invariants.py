#!/usr/bin/env python3
"""Post-rebase verification check for SSX 3 Android / Adreno 650 invariants.

Ensures upstream merges or rebases never silently drop critical Android
performance, zero-copy presentation, or safety invariants.
"""

from __future__ import annotations

import pathlib
import re
import sys


def check_file(path: pathlib.Path, patterns: list[tuple[str, str]], errors: list[str]) -> None:
    if not path.exists():
        errors.append(f"MISSING FILE: {path}")
        return
    text = path.read_text(encoding="utf-8", errors="replace")
    for label, regex in patterns:
        if not re.search(regex, text, re.MULTILINE | re.DOTALL):
            errors.append(f"{path.as_posix()}: missing invariant '{label}' (pattern: {regex})")


def main() -> int:
    repo = pathlib.Path(__file__).resolve().parents[1]
    errors: list[str] = []

    check_file(
        repo / "src/vk/vkr.c",
        [
            ("VKR_FRAMES == 3", r"#define\s+VKR_FRAMES\s+3\b"),
            ("VSH SPIR-V JIT wired", r"vsh_spv_compile\s*\("),
            ("AHardwareBuffer Vulkan ext", r"VK_ANDROID_external_memory_android_hardware_buffer"),
            ("AHardwareBuffer_allocate", r"AHardwareBuffer_allocate\s*\("),
            ("D24_UNORM_S8_UINT preferred on Android", r"#ifdef\s+__ANDROID__.*?VK_FORMAT_D24_UNORM_S8_UINT"),
            ("pcache_graphics pipeline cache", r"vkCreatePipelineCache\s*\("),
            ("set_stencil last_st_words dedup", r"memcmp\s*\(\s*c->last_st_words\s*,\s*words"),
            ("vkr_draw last_ub update", r"c->ub_serial\s*=\s*c->upload_serial;.*?c->ub_serial\s*=\s*c->upload_serial;"),
        ],
        errors,
    )

    check_file(
        repo / "src/vk/vkr_backend.c",
        [
            ("AHB publish path", r"xbox_FramebufferPublishAHB\s*\("),
        ],
        errors,
    )

    check_file(
        repo / "src/vk/CMakeLists.txt",
        [
            ("vsh_spv.c in vkr library", r"vsh_spv\.c"),
            ("NO_SAMPLE_MASK on Android", r"NO_SAMPLE_MASK"),
        ],
        errors,
    )

    check_file(
        repo / "src/main.c",
        [
            ("signals_log global cap (no code==2 bypass)", r"if\s*\(\s*lines\s*>=\s*2000\s*\)\s*return;"),
        ],
        errors,
    )

    check_file(
        repo / "android/java/com/douglashalse/ssx3/Settings.java",
        [
            ("Android default msaa=0", r'"RECOMP_MSAA"[^;]*,\s*0\)\);'),
        ],
        errors,
    )

    xboxrecomp = repo.parent / "src_xboxrecomp"
    if xboxrecomp.exists():
        check_file(
            xboxrecomp / "src/video/fb_present_sdl.c",
            [
                ("SDL zero-copy AHB EGLImage", r"xbox_FramebufferPublishAHB"),
            ],
            errors,
        )

    if errors:
        print("FAILED Android/Adreno 650 invariant check:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("OK: All SSX 3 Android/Adreno 650 performance and safety invariants verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
