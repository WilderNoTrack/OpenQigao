"""Stage the compiled model for the optional cinematic camera project."""
from pathlib import Path
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
src = root / "七高实时漫游" / "Godot工程" / "data"
cinema = root / "cinema"
dest = cinema / "film" / "data"

if __name__ == "__main__":
    files = ["grounds.scn", "aerial.scn", "tour.json", "detail.res", "sky_grid.res",
             "campus.tres", "glass.tres", "water.tres", "room_light.res", "rooms.json"]
    if not all((src / f).exists() for f in files):
        raise SystemExit("请先完成 Godot 场景编译，参见七高实时漫游/制作工具/README.md")
    for name in files:
        shutil.copyfile(src / name, dest / name)
    subprocess.run([sys.executable, "-X", "utf8", "district.py"], cwd=cinema, check=True)
