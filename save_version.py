#!/usr/bin/env python3
"""
Manual version snapshot helper (no Git needed).
Usage:
  python save_version.py v1.1
Copies the current wood-stove deliverables into versions/v1.1/
and prints a reminder to add one line to CHANGELOG.md.
Run from D:\\AI\\Muse\\FreeCad\\Test01 (or this mirror folder).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [
    "build_wood_stove.py",
    "wood_stove.FCStd",
    "wood_stove.step",
    "wood_stove_bottom.dxf",
    "wood_stove_top_frame.dxf",
    "wood_stove_grate.dxf",
    "wood_stove_outer_front.dxf",
    "wood_stove_outer_back.dxf",
    "wood_stove_outer_left.dxf",
    "wood_stove_outer_right.dxf",
    "wood_stove_inner_front.dxf",
    "wood_stove_inner_back.dxf",
    "wood_stove_inner_left.dxf",
    "wood_stove_inner_right.dxf",
    "wood_stove_pot_support_A.dxf",
    "wood_stove_pot_support_B.dxf",
    "wood_stove_lock_clip.dxf",
    "wood_stove_lock_clip_back.dxf",
    "wood_stove_lock_clip_left.dxf",
    "wood_stove_lock_clip_right.dxf",
    "CHANGELOG.md",
]


def main():
    if len(sys.argv) != 2:
        print("Usage: python save_version.py v1.1")
        sys.exit(1)
    ver = sys.argv[1]
    dest = os.path.join(HERE, "versions", ver)
    os.makedirs(dest, exist_ok=True)
    missing = []
    for f in FILES:
        src = os.path.join(HERE, f)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(dest, f))
        else:
            missing.append(f)
    print(f"snapshot -> {dest}")
    print(f"copied {len(FILES) - len(missing)} files")
    if missing:
        print("missing (not copied):", ", ".join(missing))
    print("Remember: add one line to CHANGELOG.md, and do not cut from an unverified version.")


if __name__ == "__main__":
    main()
