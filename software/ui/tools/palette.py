"""Placeholder palette for the T1 UI (WP-027). Visual direction belongs to industrial-designer
(WP-009); the lime accent echoes the concept's bumper band and may change. Values are sRGB hex."""

PALETTE = {
    "bg":        "#0D1117",   # screen background
    "surface":   "#161B22",   # list rows, tiles
    "surface_hi": "#232B36",  # focused row or tile fill
    "text":      "#E6EDF3",
    "text_dim":  "#9BA7B4",
    "accent":    "#B8F23C",   # focus ring, success (placeholder, lime from the concept)
    "warn":      "#FFB020",   # NS warnings
    "danger":    "#FF5C57",   # NS errors and refusals
    # MCU-only colours: the non-secure theme must never use these values (build lint)
    "mcu_frame": "#FF3FA4",   # 4 px frame and header band while a prompt is open
    "mcu_panel": "#FFFFFF",   # prompt body
    "mcu_ink":   "#000000",   # prompt text
    "mcu_tx_on": "#FF3B30",   # tool-activity marker, active
}


def _lin(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hexcol):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)
