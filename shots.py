#!/usr/bin/env python3
"""Render deterministic 1280x720 JPEG screenshots of game/index.html via file://."""

from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
INDEX_URI = (HERE / "game" / "index.html").as_uri()
OUT_DIR = HERE / "screenshots"

SHOTS = [
    ("title", "1-title.jpg"),
    ("table", "2-table.jpg"),
    ("victory", "3-victory.jpg"),
    ("defeat", "4-defeat.jpg"),
]

MAX_BYTES = 256 * 1024  # 256 KiB


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1280, "height": 720},
            device_scale_factor=1,
        )
        page = context.new_page()
        page.on("pageerror", lambda exc: errors.append(f"pageerror: {exc}"))
        page.on(
            "console",
            lambda msg: errors.append(f"console.{msg.type}: {msg.text}")
            if msg.type == "error"
            else None,
        )

        for shot_key, filename in SHOTS:
            url = f"{INDEX_URI}?shot={shot_key}"
            page.goto(url, wait_until="load")
            page.wait_for_timeout(200)

            state = page.evaluate("window.__AETHERWEAVE__ && window.__AETHERWEAVE__.getState()")
            out_path = OUT_DIR / filename
            page.screenshot(path=str(out_path), type="jpeg", quality=82)
            size = out_path.stat().st_size
            if size >= MAX_BYTES:
                raise RuntimeError(f"{filename} exceeds 256 KiB ({size} bytes)")
            print(f"Saved {filename}: {size:,} bytes ({size / 1024:.1f} KiB) | state={state}")

        browser.close()

    if errors:
        raise RuntimeError("Browser errors detected:\n" + "\n".join(errors))


if __name__ == "__main__":
    main()
