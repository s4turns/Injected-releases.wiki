"""Capture one screenshot of injected-irc.com with a persistent Chrome profile.

usage: shoot.py <out.png> <url|-> [steps.json] [--mobile] [--hold N]

steps.json is a list of actions run in order:
  {"click": "<selector>"}            playwright selector (text=..., css, role=...)
  {"fill": "<selector>", "value": "..."}
  {"press": "Enter"}
  {"wait": 800}                      milliseconds
  {"hover": "<selector>"}
  {"rightclick": "<selector>"}
Alongside out.png it writes out.boxes.json: visible buttons/inputs/labels with
their text and bounding boxes, used to place annotation arrows.
"""
import json, sys, time, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
PROFILE = HERE.parent / "chrome-profile"

DUMP_JS = """
() => {
  const out = [];
  const els = document.querySelectorAll('button, a, input, select, textarea, label, [role=button], [role=tab], [title], h1, h2, h3');
  for (const el of els) {
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2 || r.bottom < 0 || r.top > innerHeight) continue;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity === 0) continue;
    const text = (el.innerText || el.value || el.placeholder || '').trim().slice(0, 60);
    out.push({tag: el.tagName.toLowerCase(), text, title: el.title || el.getAttribute('aria-label') || '',
              cls: (el.className && el.className.baseVal === undefined ? el.className : '').toString().slice(0, 60),
              x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)});
  }
  return out;
}
"""


def main():
    args = sys.argv[1:]
    mobile = "--mobile" in args
    hold = 0
    if "--hold" in args:
        i = args.index("--hold"); hold = int(args[i + 1]); del args[i:i + 2]
    args = [a for a in args if a != "--mobile"]
    out, url = args[0], args[1]
    steps = json.loads(pathlib.Path(args[2]).read_text(encoding="utf-8")) if len(args) > 2 else []
    vp = {"width": 390, "height": 844} if mobile else {"width": 1280, "height": 800}
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            str(PROFILE), channel="chrome", headless=False, viewport=vp,
            device_scale_factor=1, is_mobile=mobile, has_touch=mobile,
            args=["--disable-blink-features=AutomationControlled"])
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        if url != "-":
            page.goto(url, wait_until="load")
        page.wait_for_timeout(1500)
        for st in steps:
            if "click" in st: page.click(st["click"], timeout=8000)
            elif "rightclick" in st: page.click(st["rightclick"], button="right", timeout=8000)
            elif "hover" in st: page.hover(st["hover"], timeout=8000)
            elif "fill" in st: page.fill(st["fill"], st["value"], timeout=8000)
            elif "press" in st: page.keyboard.press(st["press"])
            elif "type" in st: page.keyboard.type(st["type"], delay=30)
            elif "eval" in st: page.evaluate(st["eval"])
            if "wait" in st: page.wait_for_timeout(st["wait"])
            else: page.wait_for_timeout(400)
        if hold:
            page.wait_for_timeout(hold * 1000)
        page.mouse.move(vp["width"] - 2, vp["height"] - 2)
        page.wait_for_timeout(300)
        page.screenshot(path=out)
        boxes = page.evaluate(DUMP_JS)
        pathlib.Path(out).with_suffix(".boxes.json").write_text(json.dumps(boxes, indent=0), encoding="utf-8")
        print(f"saved {out} ({len(boxes)} boxes) url={page.url}")
        ctx.close()


if __name__ == "__main__":
    main()
