#!/usr/bin/env python3
"""T1 UI budget arithmetic (WP-027). Run: python3 -I software/ui/tools/ui_budget.py

Every number printed here is quoted in docs/ui/ui-architecture.md. Inputs are tagged
(V) verified from a source opened for WP-027, or [A] assumption. The script exits
non-zero if a check fails, so a changed input cannot silently break the document.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
fails = []


def check(name, cond, detail=""):
    print(f"  CHECK {'PASS' if cond else 'FAIL'}: {name} {detail}")
    if not cond:
        fails.append(name)


# ---------------------------------------------------------------- inputs
W, H = 240, 320                 # px (V: Orient AFR240320A0-2.0INTM name; BOM)
ACTIVE_MM = (30.60, 40.80)      # (V: Orient datasheet via part-selection-t1 section 6.1)
BPP = 16                        # RGB565 (V: ST7789V 16 bit/pixel; Navi spec 9.3)
ST7789V_TSCYCW_NS = 66.0        # (V: ST7789V datasheet v1.3, Table 6, p44, 4-line write cycle min)
ST7789V_TSHW_NS = 15.0          # (V: same table, SCL high pulse min)
ST7789V_TSLW_NS = 15.0          # (V: same table, SCL low pulse min)
U585_SPI_FSCK_MAX_MHZ = 50.0    # (V: STM32U585 DS13086 Table 146 p288; 80 MHz, or 50 MHz on PA5, PA9, PC10, PB3, PB13)
KERNEL_CLK_MHZ = 160.0          # [A] SPI1 kernel clock choice not read (RM0456 not opened)
WINDOW_CMD_BYTES = 11           # CASET (1+4) + RASET (1+4) + RAMWR (1) command and parameter bytes [A: standard ST7789 usage]
WINDOW_SW_US = 20.0             # [A] CPU/DMA setup and D/C toggles per window
PANEL_SCAN_HZ = 60.0            # [A] ST7789V default frame rate; FRCTRL2 (datasheet 9.2.16, p284) not read
STRIP_ROWS = 16                 # firmware architecture section 11.2 (two 240 x 16 strips)

print("== 1. Pixel pitch and text size")
pitch_x = ACTIVE_MM[0] / W
pitch_y = ACTIVE_MM[1] / H
print(f"  pitch {pitch_x:.4f} x {pitch_y:.4f} mm  ({25.4 / pitch_x:.0f} ppi)")
check("square pixels", abs(pitch_x - pitch_y) < 0.001)
for name, hpx in (("6x12", 12), ("8x16", 16), ("12x24", 24)):
    print(f"  font cell {name}: height {hpx * pitch_y:.2f} mm")

print("\n== 2. SPI clock the panel allows")
fmax_panel = 1e3 / ST7789V_TSCYCW_NS          # MHz
print(f"  ST7789V write cycle {ST7789V_TSCYCW_NS:.0f} ns -> {fmax_panel:.2f} MHz max; MCU allows {U585_SPI_FSCK_MAX_MHZ:.0f} MHz")
check("panel is the limit, not the MCU", fmax_panel < U585_SPI_FSCK_MAX_MHZ)
print("  SPI prescalers from a 160 MHz kernel clock [A: /2 /4 /8 /16 /32]:")
for div in (2, 4, 8, 16, 32):
    f = KERNEL_CLK_MHZ / div
    ok = (1e3 / f) >= ST7789V_TSCYCW_NS
    print(f"    /{div:<3} = {f:6.2f} MHz  period {1e3 / f:6.1f} ns  {'within spec' if ok else 'OUT OF SPEC'}")
KERNEL_FOR_15 = 60.0
print(f"  kernel {KERNEL_FOR_15:.0f} MHz /4 = {KERNEL_FOR_15 / 4:.1f} MHz, period {1e3 / (KERNEL_FOR_15 / 4):.1f} ns "
      f"(margin {1e3 / (KERNEL_FOR_15 / 4) - ST7789V_TSCYCW_NS:.1f} ns): needs a 60 MHz SPI kernel clock [A]")
check("15 MHz is within the panel spec", 1e3 / 15.0 >= ST7789V_TSCYCW_NS)
check("20 MHz is NOT within the panel spec", 1e3 / 20.0 < ST7789V_TSCYCW_NS)
check("pulse widths allow 15 MHz (33 ns half period >= 15 ns)", 0.5e3 / 15.0 >= max(ST7789V_TSHW_NS, ST7789V_TSLW_NS))


def region_time_ms(w, h, f_mhz, strip_rows=STRIP_ROWS):
    """Time to push a w x h window as strips of strip_rows rows (one window command set per strip)."""
    bits = w * h * BPP
    strips = -(-h // strip_rows)
    cmd_bits = strips * WINDOW_CMD_BYTES * 8
    t = (bits + cmd_bits) / (f_mhz * 1e6) + strips * WINDOW_SW_US * 1e-6
    return t * 1e3, strips


print("\n== 3. Region cost per frame (RGB565, strips of 16 rows)")
regions = [("eyes 40x16", 40, 16), ("mouth 24x12", 24, 12), ("body bob 96x100", 96, 100),
           ("companion 120x120", 120, 120), ("160x160", 160, 160), ("240x120 graph", 240, 120),
           ("full 240x320", 240, 320)]
clocks = (10.0, 15.0, 20.0, 40.0)
print(f"  {'region':<20}{'pixels':>8}" + "".join(f"{f'ms@{c:.0f}':>10}" for c in clocks) + f"{'max fps@15':>12}")
for name, w, h in regions:
    row = f"  {name:<20}{w * h:>8}"
    for c in clocks:
        t, _ = region_time_ms(w, h, c)
        row += f"{t:>10.2f}"
    t15, _ = region_time_ms(w, h, 15.0)
    row += f"{1e3 / t15:>12.1f}"
    print(row)

t_comp15, n_strips = region_time_ms(120, 120, 15.0)
t_comp10, _ = region_time_ms(120, 120, 10.0)
t_full15, _ = region_time_ms(240, 320, 15.0)
frame_ms = 1e3 / 20.0
print(f"  frame period at 20 fps = {frame_ms:.1f} ms")
print(f"  companion 120x120: {t_comp15:.2f} ms at 15 MHz = {100 * t_comp15 / frame_ms:.0f}% of a frame; "
      f"{t_comp10:.2f} ms at 10 MHz = {100 * t_comp10 / frame_ms:.0f}%")
print(f"  bandwidth: 120x120 at 20 fps = {120 * 120 * BPP * 20 / 1e6:.2f} Mbit/s (Navi spec 9.3: 4.6)")
print(f"  full screen at 20 fps = {W * H * BPP * 20 / 1e6:.2f} Mbit/s (Navi spec 9.3: 24.6); full frame at 15 MHz = {t_full15:.1f} ms = {1e3 / t_full15:.1f} fps")
check("full 240x320 at 20 fps is impossible at the spec clock", t_full15 > frame_ms)
check("120x120 at 20 fps fits at 15 MHz with at most 35% duty", t_comp15 / frame_ms <= 0.35)
check("120x120 at 20 fps fits at 10 MHz with at most 55% duty", t_comp10 / frame_ms <= 0.55)
check("Navi spec 4.6 Mbit/s figure reproduced", abs(120 * 120 * BPP * 20 / 1e6 - 4.608) < 0.01)
check("Navi spec 24.6 Mbit/s figure reproduced", abs(W * H * BPP * 20 / 1e6 - 24.576) < 0.01)

print("\n== 4. Dirty-pixel budget per frame at 20 fps")
DUTY_CAP = 0.60                 # UI proposal: leave 40% of every frame for input redraws, the marker and a retry
for c in (10.0, 15.0):
    px = int((DUTY_CAP * frame_ms * 1e-3 * c * 1e6 - n_strips * WINDOW_CMD_BYTES * 8) / BPP)
    side = int(px ** 0.5)
    print(f"  at {c:.0f} MHz and {DUTY_CAP:.0%} duty: about {px} pixels per frame (a {side} x {side} square)")
    if c == 15.0:
        PX_BUDGET_15 = px
    else:
        PX_BUDGET_10 = px
check("120x120 is inside the 10 MHz budget", 120 * 120 <= PX_BUDGET_10)
check("96x100 body bob plus a 40x16 and a 24x12 part is inside the 10 MHz budget", 96 * 100 + 40 * 16 + 24 * 12 <= PX_BUDGET_10)

print("\n== 5. Tearing (write slower than panel scan)")
scan_row_us = 1e6 / PANEL_SCAN_HZ / H
write_row_us = 120 * BPP / 15e6 * 1e6
print(f"  panel scan {PANEL_SCAN_HZ:.0f} Hz [A]: {scan_row_us:.1f} us per row; writing 120 px per row at 15 MHz: {write_row_us:.1f} us per row "
      f"({write_row_us / scan_row_us:.1f}x slower than the scan)")
y0, y1 = 20, 140
frame_us = 1e6 / PANEL_SCAN_HZ
window_ms = ((H - y1) + y0) / H * frame_us / 1e3
print(f"  region rows {y0}..{y1}: quiet window between the scan leaving row {y1} and reaching row {y0} again = {window_ms:.1f} ms; "
      f"write needs {t_comp15:.1f} ms")
check("a full-region write does not fit the quiet window at a 60 Hz scan (tear is possible)", t_comp15 > window_ms)
window30 = ((H - y1) + y0) / H * (1e6 / 30.0) / 1e3
print(f"  at a 30 Hz scan [A] the window would be {window30:.1f} ms (fits); small dirty parts (eyes, mouth) fit at 60 Hz: "
      f"{region_time_ms(40, 16, 15.0)[0]:.2f} ms")
check("eyes and mouth updates fit the quiet window at 60 Hz", region_time_ms(40, 16, 15.0)[0] + region_time_ms(24, 12, 15.0)[0] < window_ms)
print(f"  body bob 96x100 takes {region_time_ms(96, 100, 15.0)[0]:.1f} ms against a {window_ms:.1f} ms window: marginal, bench test decides")

print("\n== 6. Input response (REQ-253, 100 ms)")
CHUNK_ROWS = 80                              # UI rule: a screen change is invalidated in chunks of at most 80 rows (240 x 80 = 19,200 px)
for clk in (15.0, 10.0):
    focus_flush_ms, _ = region_time_ms(160, 24, clk)
    comp_ms, _ = region_time_ms(120, 120, clk)
    chunk_ms, _ = region_time_ms(240, CHUNK_ROWS, clk)
    full_ms, _ = region_time_ms(240, 320, clk)
    fixed = [("debounce", 5.0), ("ISR to queue to UI task wake", 1.0), ("toolkit event, focus change, layout", 3.0),
             ("render focus area 160x24 into a strip (CPU, 160 MHz)", 1.5), (f"flush focus area at {clk:.0f} MHz", focus_flush_ms)]
    print(f"  SPI {clk:.0f} MHz")
    base = 0.0
    for n, v in fixed:
        base += v
        print(f"    {n:<58}{v:7.2f} ms")
    print(f"    {'sum without any wait':<58}{base:7.2f} ms")
    for label, wait in (("wait for a companion frame in flight (120x120)", comp_ms),
                        (f"wait for one {CHUNK_ROWS}-row screen-change chunk", chunk_ms),
                        ("wait for an UNCHUNKED full-screen redraw (rejected)", full_ms)):
        print(f"    {label:<58}{wait:7.2f} ms -> total {base + wait:6.1f} ms")
    check(f"{clk:.0f} MHz: companion frame in flight, response under 50 ms", base + comp_ms < 50.0)
    check(f"{clk:.0f} MHz: one {CHUNK_ROWS}-row chunk in flight, response under 50 ms", base + chunk_ms < 50.0)
    if clk == 15.0:
        check("15 MHz: an unchunked full-screen redraw would break the 50 ms budget", base + full_ms > 50.0)
        total = base + comp_ms
        t_chunk15 = chunk_ms
# wake from a gated-off panel
t_wake = {"debounce": 5.0, "LCD_EN rail up and panel reset (datasheet values not read)": 10.0,
          "SLPOUT wait (120 ms from memory; ST7789V p184 not in the extract)": 120.0,
          "init commands at 15 MHz": 2.0, "first frame (full 240x320)": t_full15}
tot_w = sum(t_wake.values())
print("  wake from a panel with the LCD_EN rail off [A]:")
for n, v in t_wake.items():
    print(f"    {n:<66}{v:7.1f} ms")
print(f"    {'total to first picture':<66}{tot_w:7.1f} ms")
check("a cold panel wake cannot meet 100 ms for a picture (the RGB LED must answer first)", tot_w > 100.0)

print("\n== 7. Memory (all [A] until WP-020 measures)")
strip_b = 2 * W * STRIP_ROWS * 2
secure_strip_b = 2 * W * 8 * 2
ui_heap = 48 * 1024                # LVGL heap, recommended > 48 KB for many widgets (V: LVGL requirements page)
ui_stack = 8 * 1024                # recommended > 8 KB (V: same page)
ui_static = 4 * 1024
text_cache = 0
ram_items = [("two 240x16 RGB565 strips (firmware 11.2)", strip_b), ("UI toolkit heap", ui_heap), ("UI task stack", ui_stack),
             ("UI static data, event queue, string-table index", ui_static), ("secure compositor strip buffers (two 240x8)", secure_strip_b)]
for n, v in ram_items:
    print(f"  {n:<52}{v:>8} B  {v / 1024:6.1f} KB")
ram_total = sum(v for _, v in ram_items)
strips_in_fw = strip_b
new_ram = ram_total - strips_in_fw
print(f"  total UI RAM {ram_total / 1024:.1f} KB; of which {strips_in_fw / 1024:.1f} KB is already in firmware 11.2; new ask {new_ram / 1024:.1f} KB")
fb = W * H * 2
print(f"  for comparison a full framebuffer is {fb} B = {fb / 1024:.1f} KB = {100 * fb / (786 * 1024):.1f}% of 786 KB SRAM")
check("new UI RAM ask fits the 328 KB left in firmware 11.2", new_ram < 328 * 1024)
check("UI RAM total stays under the 160 KB framebuffer cap firmware allows", ram_total < 160 * 1024)

print("\n== 8. Flash (all [A])")
chars = 191                               # Latin-1 printable subset incl. accents for REQ-174
asc = 95
f_6x12 = chars * 12                       # 1 byte per row, 6 px wide
f_8x16 = chars * 16                       # 1 byte per row
f_12x24 = asc * 24 * 2                    # 2 bytes per row, ASCII only
icons24 = 40 * 24 * 24 // 2               # 4 bpp
tiles32 = 12 * 32 * 32 // 2
strings = 450 * 38                        # about 450 strings, 38 bytes mean [A]
items = [("font 6x12, Latin-1", f_6x12), ("font 8x16, Latin-1", f_8x16), ("font 12x24, ASCII", f_12x24),
         ("40 UI icons 24x24 4bpp", icons24), ("12 home tiles 32x32 4bpp", tiles32), ("string tables, English", strings),
         ("toolkit core, trimmed", 120 * 1024), ("screens and glue code", 60 * 1024),
         ("secure compositor, mini renderer, 2 fonts, 40 secure strings", 12 * 1024)]
for n, v in items:
    print(f"  {n:<52}{v:>8} B  {v / 1024:6.1f} KB")
flash_total = sum(v for _, v in items)
secure_part = 12 * 1024
ns_part = flash_total - secure_part
print(f"  UI total {flash_total / 1024:.1f} KB: non-secure {ns_part / 1024:.1f} KB (of 672 KB), secure {secure_part / 1024:.1f} KB (of 192 KB)")
check("UI non-secure flash under 40% of the 672 KB non-secure image", ns_part < 0.40 * 672 * 1024)

print("\n== 9. Timing constants")
LP_MS, REPEAT_DELAY_MS, REPEAT_MS = 600, 400, 100
print(f"  long press {LP_MS} ms, key repeat after {REPEAT_DELAY_MS} ms then every {REPEAT_MS} ms [A]")
print(f"  toast time = max(2 s, 40 ms per character): 78 characters -> {max(2.0, 0.040 * 78):.2f} s (Navi spec section 3.3)")
print(f"  prompt countdown 15 s [A: REQ-159]; arming delay 400 ms [A: firmware 6.1]")
print(f"  prompt text rows: {256 // 16} rows of 8x16 in a 256 px body; {W // 8} columns")

print("\n== 10. Prompt render, CPU cost and contrast")
t_prompt15, _ = region_time_ms(240, 304, 15.0, strip_rows=8)
t_prompt10, _ = region_time_ms(240, 304, 10.0, strip_rows=8)
print(f"  full prompt (240 x 304 below the system bar, 8-row secure strips): {t_prompt15:.1f} ms at 15 MHz, {t_prompt10:.1f} ms at 10 MHz; "
      f"arming delay is 400 ms (firmware 6.1)")
check("the prompt is drawn well inside the 400 ms arming delay at 10 MHz", t_prompt10 < 200.0)
t_bar, _ = region_time_ms(240, 16, 15.0, strip_rows=8)
print(f"  system bar redraw (240 x 16): {t_bar:.2f} ms at 15 MHz; countdown digits (48 x 16): {region_time_ms(48, 16, 15.0, strip_rows=8)[0]:.2f} ms")
CYC_PER_PX, F_CPU = 12, 64e6           # [A] indexed 4 bpp to RGB565 blit with clipping, MCU at 64 MHz idle (power-budget)
cpu_ms = 120 * 120 * CYC_PER_PX / F_CPU * 1e3
print(f"  CPU to blit a full 120x120 companion frame at {CYC_PER_PX} cycles per pixel [A], {F_CPU / 1e6:.0f} MHz: {cpu_ms:.2f} ms "
      f"({100 * cpu_ms / frame_ms:.1f}% of a 50 ms frame)")
check("CPU render share of a full companion frame is under 10% at 64 MHz", cpu_ms / frame_ms < 0.10)

from palette import PALETTE as P, contrast
pairs = [("text on bg", "text", "bg", 4.5), ("text on surface", "text", "surface", 4.5), ("text on focused row", "text", "surface_hi", 4.5),
         ("dim text on bg", "text_dim", "bg", 4.5), ("dim text on surface", "text_dim", "surface", 4.5),
         ("accent on bg", "accent", "bg", 4.5), ("warn on bg", "warn", "bg", 4.5), ("danger on bg", "danger", "bg", 4.5),
         ("prompt ink on panel", "mcu_ink", "mcu_panel", 4.5), ("prompt ink on header band", "mcu_ink", "mcu_frame", 4.5),
         ("marker ink on active red", "mcu_ink", "mcu_tx_on", 4.5), ("focus ring (accent) on surface_hi", "accent", "surface_hi", 3.0),
         ("prompt frame on bg", "mcu_frame", "bg", 3.0)]
for n, a, b, need in pairs:
    c = contrast(P[a], P[b])
    check(f"{n}: {c:.2f}:1 (need {need}:1)", c >= need)
nsvals = {v.lower() for k, v in P.items() if not k.startswith("mcu_")}
check("no non-secure colour equals an MCU-only colour", not (nsvals & {v.lower() for k, v in P.items() if k.startswith("mcu_")}))

print()
if fails:
    print("FAILED:", ", ".join(fails))
    sys.exit(1)
print("ALL CHECKS PASSED")
