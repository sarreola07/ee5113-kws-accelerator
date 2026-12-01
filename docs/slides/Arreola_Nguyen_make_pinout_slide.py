#!/usr/bin/env python3
"""Pin diagram slide (slide 6, "Chip Interface and Pins") for the presentation deck.

    python docs/slides/Arreola_Nguyen_make_pinout_slide.py pinout.html   # writes the slide's HTML

The output is one deck slide (<section id="pinout">): an inline SVG of the die with its pins, plus
positioned labels. Upload it to the online deck as project/slides/pinout.html, after "architecture" in
project/deck.json. The facts are written in by hand from these files; update them if a port changes:
- ports, directions and widths: rtl/kws_top.v (kws_int8, kws_int4); memory depths: rtl/kws_accel.v
- pin sides: flow/tsmc18/kws_int8.io and kws_int4.io (top = weight memory, bottom = input memory,
  left = control, right = bias memory). With io_order = default, Innovus fills the top and bottom edges left
  to right and the left and right edges bottom to top, in .io order; the drawing follows that (checked
  against results/int8/layout/1_floorplan.png)
- die sizes: final report section 4.3 (286.4 x 277.2 um INT8, 221.1 x 211.7 um INT4)
INT8 has 74 pins, INT4 58; the 16 INT8-only data pins (x_data[7:4], w_data[7:4], b_data[22:15]) are blue.
"""
import sys
out = sys.argv[1]
INK, BLUE, ORANGE, MUTED, LINE, BG2, PAPER = "#14213D", "#2A78D6", "#EB6834", "#5B6577", "#D9DEE6", "#EEF1F5", "#FFFFFF"
W, H = 1080, 636                       # host = svg size
X0, X1, Y0, Y1 = 300, 680, 143, 493   # die
ST = 16                                # pin stub length
svg = []
def line(x1, y1, x2, y2, color, w=4, head=None):
    m = f' marker-end="url(#pin-h-{head})"' if head else ""
    svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{m}/>')
def rect(x, y, w, h, fill, stroke, sw, r):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

# external memories (drawn first) and the die
rect(260, 2, 460, 54, BG2, LINE, 2, 12)          # weight memory (top)
rect(260, 580, 460, 54, BG2, LINE, 2, 12)        # input memory (bottom)
rect(930, 150, 148, 336, BG2, LINE, 2, 12)       # bias memory (right)
rect(X0, Y0, X1 - X0, Y1 - Y0, PAPER, INK, 3, 10)

def side_slots(n_slots, a, b):
    step = (b - a) / (n_slots - 1)
    return [a + i * step for i in range(n_slots)]

# top: w_addr[12:0] out, gap, w_data[7:0] in (bits 7..4 only on INT8)
xs = side_slots(22, X0 + 20, X1 - 20)
top = [("w_addr", INK)] * 13 + [None] + [("w_data", BLUE)] * 4 + [("w_data", INK)] * 4
for x, p in zip(xs, top):
    if p: line(x, Y0, x, Y0 - ST, p[1])
wa = [x for x, p in zip(xs, top) if p and p[0] == "w_addr"]; wd = [x for x, p in zip(xs, top) if p and p[0] == "w_data"]
line(wa[0], Y0 - ST, wa[-1], Y0 - ST, INK, 3); line(wd[0], Y0 - ST, wd[-1], Y0 - ST, INK, 3)
wa_c, wd_c = (wa[0] + wa[-1]) / 2, (wd[0] + wd[-1]) / 2
line(wa_c, Y0 - ST - 2, wa_c, 66, MUTED, 3, "m")          # address out, up to the memory
line(wd_c, 58, wd_c, Y0 - ST - 10, MUTED, 3, "m")         # data in, down to the chip

# bottom: x_addr[7:0] out, gap, x_data[7:0] in (bits 7..4 only on INT8)
xs = side_slots(17, X0 + 20, X1 - 20)
bot = [("x_addr", INK)] * 8 + [None] + [("x_data", BLUE)] * 4 + [("x_data", INK)] * 4
for x, p in zip(xs, bot):
    if p: line(x, Y1, x, Y1 + ST, p[1])
xa = [x for x, p in zip(xs, bot) if p and p[0] == "x_addr"]; xd = [x for x, p in zip(xs, bot) if p and p[0] == "x_data"]
line(xa[0], Y1 + ST, xa[-1], Y1 + ST, INK, 3); line(xd[0], Y1 + ST, xd[-1], Y1 + ST, INK, 3)
xa_c, xd_c = (xa[0] + xa[-1]) / 2, (xd[0] + xd[-1]) / 2
line(xa_c, Y1 + ST + 2, xa_c, 570, MUTED, 3, "m")         # address out, down to the memory
line(xd_c, 578, xd_c, Y1 + ST + 10, MUTED, 3, "m")        # data in, up to the chip

# right: b_addr[5:0] out, gap, b_data[22:0] in (bits 22..15 only on INT8)
ys = side_slots(30, Y0 + 20, Y1 - 20)
# top to bottom: Innovus fills the left and right edges bottom to top in .io order (io_order = default)
rgt = [("b_data", INK)] * 15 + [("b_data", BLUE)] * 8 + [None] + [("b_addr", INK)] * 6
for y, p in zip(ys, rgt):
    if p: line(X1, y, X1 + ST, y, p[1], 3.5)
ba = [y for y, p in zip(ys, rgt) if p and p[0] == "b_addr"]; bd = [y for y, p in zip(ys, rgt) if p and p[0] == "b_data"]
line(X1 + ST, ba[0], X1 + ST, ba[-1], INK, 3); line(X1 + ST, bd[0], X1 + ST, bd[-1], INK, 3)
ba_c, bd_c = (ba[0] + ba[-1]) / 2, (bd[0] + bd[-1]) / 2
line(X1 + ST + 2, ba_c, 920, ba_c, MUTED, 3, "m")         # address out, right to the memory
line(928, bd_c, X1 + ST + 10, bd_c, MUTED, 3, "m")        # data in, left to the chip

# left: control pins, each an arrow (in: toward the die, out: away from it)
ys_l = side_slots(8, Y0 + 35, Y1 - 35)
left = [("class_out", "out")] * 3 + [("done", "out"), ("busy", "out"), ("start", "in"), ("rst_n", "in"), ("clk", "in")]
for y, (n, d) in zip(ys_l, left):
    if n == "class_out": line(X0, y, X0 - ST, y, INK, 3.5)
    elif d == "in": line(262, y, X0 - 8, y, INK, 3, "i")
    else:           line(X0, y, 270, y, INK, 3, "i")
co = [y for y, (n, d) in zip(ys_l, left) if n == "class_out"]
line(X0 - ST, co[0], X0 - ST, co[-1], INK, 3)
line(X0 - ST - 2, (co[0] + co[-1]) / 2, 262, (co[0] + co[-1]) / 2, MUTED, 3, "m")

defs = (f'<defs><marker id="pin-h-m" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible">'
        f'<path d="M0 0 L4 2 L0 4 Z" fill="{MUTED}" stroke="none"/></marker>'
        f'<marker id="pin-h-i" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible">'
        f'<path d="M0 0 L4 2 L0 4 Z" fill="{INK}" stroke="none"/></marker></defs>')
svg_txt = (f'<svg aria-label="Pin diagram of the kws_int8 and kws_int4 chips: weight-memory pins on top, input-memory pins at the bottom, '
           f'bias-memory pins on the right, control pins on the left; the 16 blue pins exist only on the INT8 chip" '
           f'style="position:absolute; left:0; top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + defs + "".join(svg) + "</svg>")

def p(x, y, w, text, align="left", size=24, color=INK, weight=400, family=None):
    fam = f" font-family:'Space Grotesk', Arial, sans-serif;" if family else ""
    return (f'<p style="position:absolute; left:{x:.0f}px; top:{y:.0f}px; width:{w}px; font-size:{size}px; line-height:32px;'
            f' color:{color}; font-weight:{weight}; text-align:{align};{fam}">{text}</p>')
b8 = f'<span style="color:{BLUE}">8</span>'; b4 = f'<span style="color:{ORANGE}">4</span>'
labels = [
    p(260, 13, 460, "Weight memory · 8,192 weights", "center"),
    p(260, 591, 460, "Input memory · 250 inputs", "center"),
    p(938, (ba_c + bd_c) / 2 - 48, 132, "Bias<br>memory<br>38 biases", "center"),
    p(wa_c - 12 - 220, 76, 220, "w_addr 13", "right"),
    p(wd_c + 12, 76, 220, f"w_data {b8} | {b4}"),
    p(xa_c - 12 - 220, 526, 220, "x_addr 8", "right"),
    p(xd_c + 12, 526, 220, f"x_data {b8} | {b4}"),
    p(X1 + ST + 12, ba_c - 44, 216, "b_addr 6"),
    p(X1 + ST + 12, bd_c - 44, 216, f'b_data <span style="color:{BLUE}">23</span> | <span style="color:{ORANGE}">15</span>'),
    p(X0 + 20, 238, X1 - X0 - 40, "kws_int8 · kws_int4", "center", 32, INK, 600, True),
    p(X0 + 20, 292, X1 - X0 - 40, f'<span style="color:{BLUE}">INT8</span> 286.4 × 277.2 µm', "center"),
    p(X0 + 20, 328, X1 - X0 - 40, f'<span style="color:{ORANGE}">INT4</span> 221.1 × 211.7 µm', "center"),
]
for (n, d), y in zip(left, ys_l):
    if n != "class_out": labels.append(p(20, y - 16, 230, n, "right"))
labels.append(p(10, (co[0] + co[-1]) / 2 - 16, 240, "class_out 3", "right"))
assert len(labels) + 1 <= 24, len(labels)

facts = f'''<div class="facts col" style="flex:1">
<div class="fact"><p class="k">Pins</p><p class="v"><span style="color:{BLUE}">74</span> INT8 · <span style="color:{ORANGE}">58</span> INT4</p></div>
<div class="fact"><p class="k">Blue pins</p><p class="v">INT8 only: 16 data bits</p></div>
<div class="fact"><p class="k">Memories</p><p class="v">Off chip, read in the same cycle</p></div>
<div class="fact"><p class="k">Pin sides</p><p class="v">As placed in Innovus</p></div>
</div>'''
html = f'''<section id="pinout" data-transition="fade">
<div class="head">
<p class="eyebrow">Project design</p>
<h2>Chip Interface and Pins</h2>
</div>
<div style="display:flex; gap:48px; align-items:flex-start">
<div style="position:relative; width:{W}px; height:{H}px">
{svg_txt}
{chr(10).join(labels)}
</div>
{facts}
</div>
<div class="foot"><p>Source: rtl/kws_top.v, kws_accel.v; flow/tsmc18/kws_int8.io, kws_int4.io; final report Tables 2 and 4, §4.3</p><div class="pg"></div></div>
<aside>This is the pinout of our chip. Both versions have the same pins except for the data widths. On the left are the control pins: clock, reset and start come in, and busy, done and the 3-bit word number go out. The three memories stay outside the chip. The weight memory is on top, with a 13-bit address and an 8- or 4-bit data bus. The input memory is at the bottom, and the bias memory is on the right. The blue pins exist only on the INT8 chip: going to 4 bits removes 16 data pins, so the INT8 chip has 74 pins and the INT4 chip 58. These are the sides we gave Innovus in the pin files, so they match the layouts.</aside>
</section>
'''
open(out, "w", encoding="utf-8").write(html)
print("svg bytes", len(svg_txt.encode()), "| pinned in host", len(labels) + 1, "| html bytes", len(html.encode()))
