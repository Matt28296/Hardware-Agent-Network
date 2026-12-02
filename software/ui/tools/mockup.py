#!/usr/bin/env python3
"""Layout mock-ups for docs/ui (WP-027). Run: python3 -I software/ui/tools/mockup.py <out_dir>
Checks that every string fits its 8x16 grid cell row (30 columns) and draws 240 x 320 PNGs at 3x.
The typeface is a stand-in (DejaVu Sans Mono, only for this check, not shipped); the product fonts are
original pixel fonts (ui-architecture.md section 9). The companion box is a placeholder: its art is open."""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from palette import PALETTE as P

W, H, CW, CH, SCALE = 240, 320, 8, 16, 3
COLS = W // CW
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 13)
SMALL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 10)
problems = []


def new():
    img = Image.new("RGB", (W, H), P["bg"])
    return img, ImageDraw.Draw(img)


def text(d, col, row_px, s, fill, maxcols=None, font=FONT, cw=CW):
    limit = (maxcols if maxcols is not None else COLS - col)
    if len(s) > limit:
        problems.append(f"too long ({len(s)} > {limit}): {s!r}")
        s = s[:limit]
    for i, ch in enumerate(s):
        d.text(((col + i) * cw, row_px), ch, font=font, fill=fill)


def wrap(s, width):
    """Greedy word wrap, as the speech box and the prompt hint do (Navi spec 3.3)."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]


def system_bar(d, tx=False, batt="87%", charging=True):
    d.rectangle([0, 0, W - 1, 15], fill=P["surface"])
    text(d, 1, 1, "SD", P["text_dim"], font=SMALL, cw=6, maxcols=3)
    text(d, 9, 1, "CHG" if charging else "", P["accent"], font=SMALL, cw=6, maxcols=4)
    text(d, 20, 1, batt, P["text"], font=SMALL, cw=6, maxcols=5)
    # MCU-owned marker slot, top right, 40 x 16
    if tx:
        d.rectangle([200, 0, 239, 15], fill=P["mcu_tx_on"])
        text(d, 211, 1, "TX", P["mcu_ink"], font=FONT, maxcols=3)
    else:
        d.rectangle([200, 0, 239, 15], fill=P["surface"])
        d.ellipse([216, 4, 223, 11], outline=P["text_dim"])


def home():
    img, d = new()
    system_bar(d)
    d.rectangle([60, 22, 179, 141], outline=P["surface_hi"], fill=P["surface"])   # companion region 120 x 120
    text(d, 0, 0, "", P["text"], maxcols=0) if False else None
    text(d, 8, 76, "COMPANION", P["text_dim"], maxcols=15)
    text(d, 8, 94, "120 x 120", P["text_dim"], maxcols=15)
    d.rectangle([0, 146, 239, 195], fill=P["surface"])                            # speech box, 3 lines of 26 characters
    for i, line in enumerate(wrap("Online. I'm with you. Pick a tool when you're ready.", 26)):
        text(d, 2, 148 + 16 * i, line, P["text"], maxcols=26)
    tiles = ["Sub-GHz", "NFC", "125 kHz", "iButton", "IR", "GPIO", "USB script", "Chips", "Settings"]
    for i, name in enumerate(tiles):
        r, c = divmod(i, 3)
        x0, y0 = 1 + c * 80, 198 + r * 41
        focus = (r, c) == (1, 1)
        d.rectangle([x0, y0, x0 + 77, y0 + 38], fill=P["surface_hi"] if focus else P["surface"],
                    outline=P["accent"] if focus else P["surface"], width=2 if focus else 1)
        d.rectangle([x0 + 27, y0 + 3, x0 + 50, y0 + 26], outline=P["text_dim"])  # 24 x 24 icon slot
        text(d, 0, y0 + 26, "", P["text"], maxcols=0) if False else None
        label = name[:12]
        cw = 6
        text(d, 0, 0, "", P["text"], maxcols=0) if False else None
        lx = x0 + (78 - len(label) * cw) // 2
        for k, ch in enumerate(label):
            d.text((lx + k * cw, y0 + 26), ch, font=SMALL, fill=P["text"])
    return img


PCOLS = 29          # 240 px less a 4 px frame each side = 232 px = 29 columns of 8 px
PROW0 = 16          # first prompt row sits under the 16 px system bar


def ptext(d, col, row, s, fill, maxcols=None):
    """Prompt text on the 29-column grid inside the 4 px frame; strings that do not fit are reported."""
    text(d, 0, 0, "", fill, maxcols=0)
    limit = PCOLS - col if maxcols is None else min(maxcols, PCOLS - col)
    if len(s) > limit:
        problems.append(f"prompt string too long ({len(s)} > {limit}): {s!r}")
        s = s[:limit]
    for i, ch in enumerate(s):
        d.text((4 + (col + i) * CW, PROW0 + row * CH), ch, font=FONT, fill=fill)


def prompt():
    img = Image.new("RGB", (W, H), P["mcu_panel"])
    d = ImageDraw.Draw(img)
    d.rectangle([0, PROW0, W - 1, PROW0 + CH - 1], fill=P["mcu_frame"])
    ptext(d, 0, 0, "CONFIRM ACTION", P["mcu_ink"])
    ptext(d, 24, 0, "12 s", P["mcu_ink"])
    rows = [(1, "Action", "Send IR code"), (2, "Target", "TV power  #3F2A"), (3, "Via", "IR 38 kHz, NEC"),
            (4, "Data", "NEC 0x20DF10EF"), (5, "", "remote: Living room"), (6, "Amount", "1 send, about 0.1 s"),
            (7, "From", "Companion"), (8, "Origin", "own capture"), (9, "Label", "mine"), (10, "Outside", "no outside content")]
    for r, k, v in rows:
        ptext(d, 0, r, k, "#555555", maxcols=7)
        ptext(d, 8, r, v, P["mcu_ink"], maxcols=21)
    d.rectangle([4, PROW0 + 11 * CH, W - 5, PROW0 + 15 * CH - 1], outline=P["mcu_frame"])
    ptext(d, 0, 11, "Text from COMPANION:", "#555555")
    for i, line in enumerate(wrap("Turn off the living-room TV.", PCOLS)):
        ptext(d, 0, 12 + i, line, P["mcu_ink"])
    ptext(d, 0, 15, "Confirm only if it's right.", P["mcu_ink"])
    d.rectangle([4, PROW0 + 16 * CH + 4, W - 5, PROW0 + 16 * CH + 11], outline="#555555")
    d.rectangle([4, PROW0 + 16 * CH + 4, 4 + int((W - 8) * 12 / 15), PROW0 + 16 * CH + 11], fill=P["mcu_frame"])
    ptext(d, 0, 17, "[CONFIRM] go   [BACK] cancel", P["mcu_ink"])
    d.rectangle([0, 0, W - 1, H - 1], outline=P["mcu_frame"], width=4)
    system_bar(d, tx=False)
    return img


out = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(out, exist_ok=True)
for name, fn in (("home", home), ("confirm-prompt", prompt)):
    im = fn().resize((W * SCALE, H * SCALE), Image.NEAREST)
    im.save(os.path.join(out, f"{name}.png"))
    print("wrote", os.path.join(out, f"{name}.png"))
print("layout problems:", problems if problems else "none")
sys.exit(1 if problems else 0)
