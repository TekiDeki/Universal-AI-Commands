#!/usr/bin/env python3
"""
Generate exact browser-extension icons (16/32/48/128), zero-cost store graphics
(Firefox AMO & Microsoft Edge Add-ons: 300x300 icon, 440x280 promo tile, 1280x800 screenshot),
and ready-to-upload .zip packages for Firefox AMO ($0) and Edge Add-ons ($0).
"""

import json
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
EXT_DIR = ROOT / "extension"
ICONS_DIR = EXT_DIR / "icons"
OUT_DIR = Path("/home/user/store-kit-free")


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
            return ImageFont.truetype(path, max(8, size))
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


def make_ext_icon(size: int) -> Image.Image:
    base = draw_gradient(size, size)
    overlay = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    if size >= 48:
        pad = max(3, int(size * 0.085))
        draw.rounded_rectangle(
            [pad, pad, size - pad - 1, size - pad - 1],
            radius=max(4, int(size * 0.16)),
            outline=(255, 255, 255, 80),
            width=max(1, size // 48),
        )

    if size >= 128:
        f_main = load_font(int(size * 0.34), bold=True)
        f_sub = load_font(int(size * 0.095), bold=True, mono=True)
        bbox = draw.textbbox((0, 0), "/AI", font=f_main)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text(((size - tw) / 2, size * 0.40 - th / 2), "/AI", fill=(255, 255, 255, 255), font=f_main)
        sub = "1060 CMD"
        sb = draw.textbbox((0, 0), sub, font=f_sub)
        sw = sb[2] - sb[0]
        draw.text(((size - sw) / 2, size * 0.69), sub, fill=(238, 242, 255, 235), font=f_sub)
    else:
        f_main = load_font(int(size * 0.48), bold=True)
        bbox = draw.textbbox((0, 0), "/AI", font=f_main)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text(((size - tw) / 2, (size - th) / 2 - bbox[1] * 0.6), "/AI", fill=(255, 255, 255, 255), font=f_main)

    composed = Image.alpha_composite(base, overlay)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=max(3, int(size * 0.22)), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(composed, (0, 0), mask)
    return out


def make_promo_tile() -> Image.Image:
    w, h = 440, 280
    img = draw_gradient(w, h, c1=(15, 23, 42), c2=(49, 46, 129))
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle([18, 18, w - 18, h - 18], radius=20, fill=(255, 255, 255, 20), outline=(165, 180, 252, 95), width=2)
    f_t = load_font(26, bold=True)
    f_s = load_font(14, bold=False)
    f_p = load_font(13, bold=True, mono=True)
    d.text((104, 38), "Universal AI", fill=(255, 255, 255, 255), font=f_t)
    d.text((104, 68), "Commands", fill=(165, 180, 252, 255), font=f_t)
    d.text((34, 122), "1,060 Offline Commands + 102 Native Flags", fill=(226, 232, 240, 255), font=f_s)
    pills = ["Alt+K Palette", "100% Offline", "Zero Tracking"]
    px = 34
    for lbl in pills:
        bb = d.textbbox((0, 0), lbl, font=f_p)
        pw = (bb[2] - bb[0]) + 18
        d.rounded_rectangle([px, 162, px + pw, 192], radius=8, fill=(79, 70, 229, 220))
        d.text((px + 9, 169), lbl, fill=(255, 255, 255, 255), font=f_p)
        px += pw + 8
    d.text((34, 218), "ChatGPT · Claude · Gemini · Perplexity · Suno", fill=(148, 163, 184, 255), font=f_s)
    comp = Image.alpha_composite(img, ov)
    comp.alpha_composite(make_ext_icon(58), (34, 38))
    return comp.convert("RGB")


def make_screenshot() -> Image.Image:
    w, h = 1280, 800
    img = draw_gradient(w, h, c1=(11, 17, 32), c2=(30, 27, 75))
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Top browser header bar
    d.rectangle([0, 0, w, 58], fill=(15, 23, 42, 240))
    d.line([(0, 58), (w, 58)], fill=(51, 65, 85, 255), width=2)
    f_h = load_font(20, bold=True)
    f_sub = load_font(16, bold=False)
    f_code = load_font(18, bold=True, mono=True)
    f_desc = load_font(15, bold=False)
    f_pill = load_font(14, bold=True, mono=True)

    d.text((92, 16), "Universal AI Commands v2.0.0 - Offline Browser Extension (Alt+K)", fill=(241, 245, 249, 255), font=f_h)
    d.rounded_rectangle([w - 230, 14, w - 24, 44], radius=12, fill=(16, 185, 129, 45), outline=(16, 185, 129, 180), width=1)
    d.text((w - 214, 21), "100% OFFLINE · $0", fill=(110, 231, 183, 255), font=f_pill)

    # Background simulated AI chat prompt box
    d.rounded_rectangle([80, 650, w - 80, 766], radius=18, fill=(30, 41, 59, 215), outline=(71, 85, 105, 200), width=2)
    d.text((112, 672), "AI Chat Prompt Input (ChatGPT / Claude / Gemini / Perplexity / Suno / Midjourney):", fill=(148, 163, 184, 255), font=f_desc)
    d.text((112, 708), "/securityaudit /noassumptions Audit OAuth2 token refresh flow for race conditions --ar 16:9", fill=(226, 232, 240, 255), font=f_code)

    # Central floating Alt+K Shadow-DOM command palette
    bx1, by1, bx2, by2 = 210, 84, 1070, 620
    d.rounded_rectangle([bx1, by1, bx2, by2], radius=18, fill=(15, 23, 42, 252), outline=(99, 102, 241, 220), width=2)
    # Search box
    d.rounded_rectangle([bx1 + 22, by1 + 20, bx2 - 22, by1 + 68], radius=11, fill=(30, 41, 59, 255), outline=(129, 140, 248, 255), width=2)
    d.text((bx1 + 40, by1 + 35), "Search 1,060 commands & 102 verified native flags...  (fuzzy typo-tolerant)", fill=(203, 213, 225, 255), font=f_sub)

    rows = [
        ("/securityaudit", "Security & OWASP Audit", "Identify injection, auth bypass, secrets leakage, and race conditions.", "D16 UNIVERSAL"),
        ("/noassumptions", "No Assumptions Guard", "Ask clarifying questions instead of fabricating missing constraints.", "D28 CONTROL"),
        ("--ar 16:9", "Midjourney Aspect Ratio", "Verified native Midjourney flag for widescreen cinematic output.", "D30 NATIVE"),
        ("/compact", "Claude Code Compact Context", "Verified native slash command to summarize & compact active session.", "D30 NATIVE"),
        ("@codebase", "Cursor Codebase Context", "Verified native @ mention injecting full repository semantic index.", "D30 NATIVE"),
    ]
    ry = by1 + 86
    for idx, (cmd, name, desc, tag) in enumerate(rows):
        sel = idx == 0
        fill = (38, 52, 77, 255) if sel else (30, 41, 59, 230)
        outline = (129, 140, 248, 255) if sel else (51, 65, 85, 220)
        d.rounded_rectangle([bx1 + 22, ry, bx2 - 22, ry + 70], radius=11, fill=fill, outline=outline, width=2 if sel else 1)
        d.text((bx1 + 40, ry + 11), cmd, fill=(165, 180, 252, 255), font=f_code)
        cb = d.textbbox((0, 0), cmd, font=f_code)
        d.text((bx1 + 56 + (cb[2] - cb[0]), ry + 13), name, fill=(248, 250, 252, 255), font=f_sub)
        d.text((bx1 + 40, ry + 41), desc, fill=(148, 163, 184, 255), font=f_desc)
        tb = d.textbbox((0, 0), tag, font=f_pill)
        tw = (tb[2] - tb[0]) + 20
        d.rounded_rectangle([bx2 - 40 - tw, ry + 20, bx2 - 40, ry + 48], radius=8, fill=(79, 70, 229, 210) if "NATIVE" in tag else (15, 23, 42, 230), outline=(99, 102, 241, 140), width=1)
        d.text((bx2 - 30 - tw, ry + 26), tag, fill=(224, 231, 255, 255), font=f_pill)
        ry += 80

    d.line([(bx1 + 22, by2 - 44), (bx2 - 22, by2 - 44)], fill=(30, 41, 59, 255), width=1)
    d.text((bx1 + 26, by2 - 30), "Enter: Insert into active chat  ·  Click Copy: Clipboard  ·  Esc: Close  ·  Zero network calls", fill=(148, 163, 184, 255), font=f_desc)

    comp = Image.alpha_composite(img, ov)
    comp.alpha_composite(make_ext_icon(40), (34, 9))
    return comp.convert("RGB")


def package_extension(manifest_path: Path, out_zip: Path) -> None:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    desc = manifest.get("description", "")
    assert len(desc) <= 132, f"Description exceeds 132 chars ({len(desc)}): {desc}"
    for sz, rel in manifest.get("icons", {}).items():
        icon_p = EXT_DIR / rel
        assert icon_p.exists(), f"Missing icon {icon_p}"
        im = Image.open(icon_p)
        assert im.size == (int(sz), int(sz)), f"Icon {rel} size {im.size} != ({sz},{sz})"

    include_files = [
        "popup.html",
        "popup.js",
        "content.js",
        "commands-mini.json",
        "icons/icon-16.png",
        "icons/icon-32.png",
        "icons/icon-48.png",
        "icons/icon-128.png",
    ]
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        zf.writestr("manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        for rel in include_files:
            zf.write(EXT_DIR / rel, rel)
    print(f"PACKAGED: {out_zip} ({out_zip.stat().st_size} bytes, desc={len(desc)} chars)")


def main() -> None:
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    for sz in (16, 32, 48, 128):
        make_ext_icon(sz).save(ICONS_DIR / f"icon-{sz}.png")
    print("Generated extension/icons/icon-{16,32,48,128}.png")

    make_ext_icon(300).save(OUT_DIR / "edge-icon-300x300.png")
    make_promo_tile().save(OUT_DIR / "promo-tile-440x280.png", optimize=True)
    make_screenshot().save(OUT_DIR / "screenshot-1-1280x800.png", optimize=True)
    print("Generated store graphics (300x300, 440x280, 1280x800)")

    package_extension(EXT_DIR / "manifest.json", OUT_DIR / "Universal-AI-Commands-v2.0.0-edge.zip")
    package_extension(EXT_DIR / "manifest.firefox.json", OUT_DIR / "Universal-AI-Commands-v2.0.0-firefox.zip")


if __name__ == "__main__":
    main()
