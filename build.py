"""OpenQigao build entry point. Run from any directory."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "七高校园模型" / "建模源文件"
GAME = ROOT / "七高实时漫游"


def run(script, *args):
    print(">>", script.relative_to(ROOT), *args, flush=True)
    subprocess.run([sys.executable, "-X", "utf8", str(script), *args],
                   cwd=script.parent, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=["check", "model", "web", "godot"], default="web", nargs="?")
    target = parser.parse_args().target
    run(MODEL / "make.py")
    run(MODEL / "verify_walk.py", "--all")
    run(MODEL / "verify_rooms.py")
    run(MODEL / "verify_volume.py")
    run(MODEL / "verify_volume.py", "--lite")
    if target in ("model", "web"):
        run(MODEL / "export.py")
    if target == "web":
        run(MODEL / "viewer" / "build.py")
    if target == "godot":
        (GAME / "Godot工程" / "data").mkdir(exist_ok=True)
        for name in ("pack_scene", "aerial", "sky_access", "room_light"):
            run(GAME / "制作工具" / (name + ".py"))


if __name__ == "__main__":
    main()
