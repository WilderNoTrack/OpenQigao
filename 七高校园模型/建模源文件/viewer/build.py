"""Build the offline public viewer using only this checkout."""
import base64
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BUILD = ROOT.parent / "工作区" / "build"


def main():
    npm = shutil.which("npm.cmd" if sys.platform == "win32" else "npm")
    if not npm:
        raise SystemExit("请先安装 Node.js 和 npm")
    cli = HERE / "node_modules" / ".bin" / ("esbuild.cmd" if sys.platform == "win32" else "esbuild")
    if not cli.exists():
        subprocess.run([npm, "ci", "--no-audit", "--no-fund"], cwd=HERE, check=True)
    bundle = BUILD / "bundle.js"
    subprocess.run([str(cli), "main.js",
                    "--bundle", "--minify", "--target=es2022", "--format=iife",
                    "--legal-comments=inline", f"--outfile={bundle}"], cwd=HERE, check=True)
    cameras = json.loads((BUILD / "cameras.json").read_text("utf8"))
    data = {"names": [c["name"].split(" ", 1)[1] for c in cameras],
            "routes": json.loads((HERE / "routes.json").read_text("utf8"))}
    html = (HERE / "index.template.html").read_text("utf-8-sig")
    html = html.replace("/*STYLE*/", (HERE / "site.css").read_text("utf8"))
    html = html.replace("/*SCRIPT*/", bundle.read_text("utf8"))
    html = html.replace("__PICTURES__", json.dumps(data, ensure_ascii=False).replace("<", r"\u003c"))
    html = html.replace("__PACK__", base64.b64encode((BUILD / "viewer.gz").read_bytes()).decode("ascii"))
    notice = (HERE / "THREE-LICENSE.txt").read_text("utf8")
    license_text = (ROOT.parent / "LICENSE").read_text("utf8")
    html += f"\n<!--\n{notice}\n{license_text}\n-->\n"
    out = ROOT / "打开三维校园.html"
    out.write_text(html, encoding="utf8")
    print(out, len(cameras), "views,", len(data["routes"]), "routes")


if __name__ == "__main__":
    main()
