"""Sign the persistent capture profile in. Reads INJ_USER / INJ_PASS from the environment."""
import os, pathlib
from playwright.sync_api import sync_playwright
PROFILE = pathlib.Path(__file__).resolve().parent.parent / "chrome-profile"
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(str(PROFILE), channel="chrome", headless=False,
        viewport={"width": 1280, "height": 800},
        args=["--disable-blink-features=AutomationControlled"])
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    page.goto("https://injected-irc.com/#login", wait_until="load")
    page.fill("input[autocomplete=username]", os.environ["INJ_USER"])
    page.fill("input[type=password]", os.environ["INJ_PASS"])
    btn = page.locator("button[type=submit]")
    for _ in range(90):  # wait up to 90s for Turnstile (solve it by hand if it asks)
        if btn.is_enabled():
            break
        page.wait_for_timeout(1000)
    page.screenshot(path=str(PROFILE.parent / "raw" / "pre-login.png"))
    print("enabled", btn.is_enabled())
    btn.click(timeout=5000)
    page.wait_for_timeout(8000)
    page.screenshot(path=str(PROFILE.parent / "raw" / "after-login.png"))
    print("url", page.url, "token" if page.evaluate("Object.keys(localStorage).join(',')") else "no-storage",
          page.evaluate("Object.keys(localStorage).join(',')"))
    ctx.close()
