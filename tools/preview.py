"""Capture comparable views of a built checkout, without sending feedback."""
import argparse
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--views", nargs="+", type=int, default=[1, 78, 80])
    parser.add_argument("--out", type=Path, default=Path("工作区/previews"))
    parser.add_argument("--browser", help="Optional Chrome/Chromium executable")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    root = Path(__file__).resolve().parents[1]
    url = (root / "七高校园模型" / "打开三维校园.html").as_uri()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.browser,
                                     args=["--enable-unsafe-swiftshader"])
        page = browser.new_page(viewport={"width": 960, "height": 600}, offline=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda message: print(message.text[:200]) if message.type == "warning" else None)
        page.add_init_script("window.open = url => {window.issueUrl = String(url)}")
        page.goto(url)
        page.wait_for_selector('#app[data-ready="3d"]', timeout=120000)
        page.wait_for_selector("#loading", state="detached")
        page.add_style_tag(content="#hint{display:none!important}")
        page.keyboard.press("h")
        for view in args.views:
            if not 1 <= view <= 99:
                raise ValueError("机位范围是 1–99")
            page.evaluate("n => location.hash = String(n)", view)
            page.wait_for_function("n => Number(document.querySelector('#frame').textContent) === n", arg=view)
            page.evaluate("() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve(true))))")
            image = args.out / f"{view:02d}.png"
            page.screenshot(path=image)
            print(image, flush=True)
        page.keyboard.press("h")
        page.locator("#study").click()
        issue = urlsplit(page.evaluate("window.issueUrl"))
        assert issue.hostname == "github.com" and issue.path == "/WilderNoTrack/OpenQigao/issues/new"
        assert parse_qs(issue.query)["spot"][0].startswith(f"{args.views[-1]:02d} ")
        page.evaluate("location.hash = 'route1'")
        page.wait_for_selector("#app.guided")
        browser.close()
        if errors:
            raise RuntimeError(errors)


if __name__ == "__main__":
    main()
