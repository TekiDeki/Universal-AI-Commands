#!/usr/bin/env python3
"""Generate PWA icons, Apple touch icon, and Open Graph card for Universal AI Commands."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent


def load_font(size: int, bold: bool = True, mono: bool = False):
    candidates = []
    if mono:
        candidates += [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        ]
    elif bold:
        candidates += [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        ]
    else:
        candidates += [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_gradient(width: int, height: int, c1=(79, 70, 229), c2=(124, 58, 237)) -> Image.Image:
    img = Image.new("RGBA", (width, height))
    px = img.load()
    for y in range(height):
        for x in range(width):
            t = (x / max(width - 1, 1) + y / max(height - 1, 1)) * 0.5
            r = int(c1[0] + (c2[0] - c1[0]) * t)
            g = int(c1[1] + (c2[1] - c1[1]) * t)
            b = int(c1[2] + (c2[2] - c1[2]) * t)
            px[x, y] = (r, g, b, 255)
    return img


def make_icon(size: int, maskable: bool = False) -> Image.Image:
    base = draw_gradient(size, size)
    overlay = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    pad = int(size * (0.14 if maskable else 0.085))
    odraw.rounded_rectangle(
        [pad, pad, size - pad - 1, size - pad - 1],
        radius=int(size * 0.16),
        outline=(255, 255, 255, 72),
        width=max(2, size // 56),
    )

    scale = 0.78 if maskable else 1.0
    f_main = load_font(int(size * 0.34 * scale), bold=True)
    f_sub = load_font(int(size * 0.082 * scale), bold=True, mono=True)

    main_text = "/AI"
    bbox = odraw.textbbox((0, 0), main_text, font=f_main)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    odraw.text(((size - tw) / 2, size * 0.41 - th / 2), main_text, fill=(255, 255, 255, 255), font=f_main)

    sub_text = "1034 CMD"
    sbbox = odraw.textbbox((0, 0), sub_text, font=f_sub)
    sw = sbbox[2] - sbbox[0]
    odraw.text(((size - sw) / 2, size * 0.69), sub_text, fill=(238, 242, 255, 230), font=f_sub)

    composed = Image.alpha_composite(base, overlay)
    if not maskable:
        mask = Image.new("L", (size, size), 0)
        mdraw = ImageDraw.Draw(mask)
        mdraw.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.22), fill=255)
        out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        out.paste(composed, (0, 0), mask)
        return out
    return composed


def make_og() -> Image.Image:
    w, h = 1200, 630
    img = draw_gradient(w, h, c1=(15, 23, 42), c2=(49, 46, 129))
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Glassmorphic card via true alpha compositing
    draw.rounded_rectangle(
        [56, 56, w - 56, h - 56],
        radius=32,
        fill=(255, 255, 255, 22),
        outline=(165, 180, 252, 90),
        width=2,
    )

    f_title = load_font(54, bold=True)
    f_sub = load_font(25, bold=False)
    f_pill = load_font(22, bold=True, mono=True)
    f_desc = load_font(24, bold=False)
    f_foot = load_font(21, bold=False, mono=True)

    draw.text((256, 110), "Universal AI Commands", fill=(255, 255, 255, 255), font=f_title)
    draw.text((256, 184), "Master Catalog v1.7.0 - Offline Prompt Studio, SDK/MCP & CLI", fill=(203, 213, 225, 255), font=f_sub)

    pills = ["1,034 Commands", "Optimizer + Linter", "SDK & MCP Export", "8 AI Configs + CLI", "Fuzzy Search + History"]
    px = 100
    py = 294
    for label in pills:
        bb = draw.textbbox((0, 0), label, font=f_pill)
        pw = (bb[2] - bb[0]) + 34
        ph = 48
        if px + pw > w - 100:
            px = 100
            py += 64
        draw.rounded_rectangle(
            [px, py, px + pw, py + ph],
            radius=14,
            fill=(79, 70, 229, 215),
            outline=(165, 180, 252, 160),
            width=2,
        )
        draw.text((px + 17, py + 11), label, fill=(255, 255, 255, 255), font=f_pill)
        px += pw + 16

    draw.text(
        (100, 456),
        "Prompt Builder  |  Verified Native Platform Syntax  |  JSON / CSV / Markdown",
        fill=(226, 232, 240, 255),
        font=f_desc,
    )
    draw.text(
        (100, 514),
        "tekideki.github.io/Universal-AI-Commands  |  freehtml.dev  |  Apache-2.0",
        fill=(165, 180, 252, 255),
        font=f_foot,
    )

    composed = Image.alpha_composite(img, overlay)
    badge = make_icon(124, maskable=False)
    composed.alpha_composite(badge, (100, 108))
    return composed.convert("RGB")


def main() -> None:
    make_icon(192, maskable=False).save(ROOT / "icon-192.png")
    make_icon(512, maskable=False).save(ROOT / "icon-512.png")
    make_icon(512, maskable=True).save(ROOT / "icon-maskable-512.png")
    make_icon(180, maskable=True).convert("RGB").save(ROOT / "apple-touch-icon.png")
    make_og().save(ROOT / "og.png", optimize=True)
    print("Generated icon-192.png, icon-512.png, icon-maskable-512.png, apple-touch-icon.png, og.png")


if __name__ == "__main__":
    main()
