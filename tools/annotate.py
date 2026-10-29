"""Greenshot-style annotations: red arrows, rounded boxes, numbered circles, blur.

usage: annotate.py shots.json <raw_dir> <out_dir> [name ...]

shots.json: {"<name>": {"src": "x.png", "crop": [x,y,w,h]?, "items": [
    {"box": [x,y,w,h]},
    {"arrow": [x1,y1,x2,y2]},              tail -> head (head points at x2,y2)
    {"num": 1, "at": [x,y]},               numbered circle centred at x,y
    {"blur": [x,y,w,h]},
    {"label": "text", "at": [x,y]}         red text on a white pill
]}}
Coordinates are in raw-screenshot pixels (before crop).
"""
import json, math, sys, pathlib
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RED = (232, 38, 28, 255)
WHITE = (255, 255, 255, 255)
S = 3  # supersample factor


def font(size):
    for f in ("C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def arrow(d, x1, y1, x2, y2, width, color):
    ang = math.atan2(y2 - y1, x2 - x1)
    head_len, head_w = width * 3.6, width * 2.4
    bx, by = x2 - head_len * math.cos(ang), y2 - head_len * math.sin(ang)
    d.line([(x1, y1), (bx, by)], fill=color, width=int(width))
    r = width / 2
    d.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=color)
    px, py = -math.sin(ang), math.cos(ang)
    d.polygon([(x2, y2), (bx + px * head_w, by + py * head_w), (bx - px * head_w, by - py * head_w)], fill=color)


def render(spec, raw_dir, out_path):
    base = Image.open(raw_dir / spec["src"]).convert("RGBA")
    for it in spec.get("items", []):
        if "blur" in it:
            x, y, w, h = it["blur"]
            region = base.crop((x, y, x + w, y + h)).filter(ImageFilter.GaussianBlur(8))
            base.paste(region, (x, y))
    W, H = base.size
    ov = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    sc = lambda v: [c * S for c in v]
    # two passes: white halo first, then red, so annotations read on dark UIs
    for halo in (True, False):
        col = WHITE if halo else RED
        extra = 2.5 * S if halo else 0
        for it in spec.get("items", []):
            if "box" in it and not halo:
                x, y, w, h = sc(it["box"])
                pad = 4 * S
                d.rounded_rectangle([x - pad, y - pad, x + w + pad, y + h + pad], radius=6 * S,
                                    outline=col, width=int(3 * S))
            elif "arrow" in it:
                x1, y1, x2, y2 = sc(it["arrow"])
                if halo:
                    arrow(d, x1, y1, x2, y2, 5 * S + extra * 2, col)
                else:
                    arrow(d, x1, y1, x2, y2, 5 * S, col)
            elif "num" in it:
                cx, cy = sc(it["at"])
                r = 15 * S + extra
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
                if not halo:
                    t = str(it["num"])
                    f = font(18 * S)
                    d.text((cx, cy), t, font=f, fill=WHITE, anchor="mm")
            elif "label" in it and not halo:
                f = font(15 * S)
                x, y = sc(it["at"])
                l, t, r_, b = d.textbbox((x, y), it["label"], font=f, anchor="lm")
                p = 7 * S
                d.rounded_rectangle([l - p, t - p, r_ + p, b + p], radius=8 * S, fill=WHITE, outline=RED, width=2 * S)
                d.text((x, y), it["label"], font=f, fill=RED, anchor="lm")
    ov = ov.resize((W, H), Image.LANCZOS)
    img = Image.alpha_composite(base, ov)
    if "crop" in spec:
        x, y, w, h = spec["crop"]
        img = img.crop((x, y, x + w, y + h))
    # thin border + soft drop shadow, like a pasted Greenshot capture
    bw, sh = 1, 10
    W, H = img.size
    canvas = Image.new("RGBA", (W + sh * 2, H + sh * 2), (0, 0, 0, 0))
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([sh, sh + 3, sh + W, sh + H + 3], fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(5))
    canvas = Image.alpha_composite(canvas, shadow)
    canvas.paste(img, (sh, sh))
    ImageDraw.Draw(canvas).rectangle([sh - bw, sh - bw, sh + W, sh + H], outline=(150, 150, 150, 255), width=bw)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, optimize=True)
    print("wrote", out_path)


def main():
    shots = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    raw, out = pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
    only = set(sys.argv[4:])
    for name, spec in shots.items():
        if only and name not in only:
            continue
        render(spec, raw, out / f"{name}.png")


if __name__ == "__main__":
    main()
