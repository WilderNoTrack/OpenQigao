"""Compile Godot assets after 'python build.py godot', then test routes."""
import os
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
project = root / "七高实时漫游" / "Godot工程"
raw = root / "工作区" / "实时"
godot = os.getenv("GODOT", "godot")


def run(*args):
    subprocess.run([godot, "--path", str(project), *args], check=True, timeout=600)


if __name__ == "__main__":
    for name in ("campus.dat", "bake.dat", "aerial.dat", "room_light.dat"):
        if not (raw / name).exists():
            raise SystemExit("请先执行 python build.py godot")
    for flags in ([], ["aerial"]):
        run("--position", "-4900,-2700", "--script", "res://tools/assemble.gd", "--", str(raw), *flags)
    run("--headless", "--import")
    run("--headless", "--script", "res://tools/check_walk.gd")
