"""Exact top-down wiring diagram for the ESP32 weather kit.

Draws every label from coordinates (no image model) and writes
wiring-diagram.svg plus wiring-diagram.png.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(r"C:\Users\saura\Downloads\Hackathon")

WIDTH, HEIGHT = 1880, 1480
P = 36
ROW1 = 230

# Columns and rails, left to right.
BOARD_L = 250
RED = BOARD_L + 36
BLUE = RED + 38
A = BLUE + 70
B = A + P
C = B + P
D = C + P
E = D + P
CENTER = 84  # extra gap so e–f is ~0.3 in, wide enough to straddle
F = E + P + CENTER
G = F + P
H = G + P
I = H + P
J = I + P
RRED = J + 70
RBLUE = RRED + 38
BOARD_R = RBLUE + 36

COL = {
    "a": A, "b": B, "c": C, "d": D, "e": E,
    "f": F, "g": G, "h": H, "i": I, "j": J,
}

# Wire colors — one net, one color.
C_3V3 = "#DC2626"
C_GND = "#1F2937"
C_SCL = "#EA580C"
C_SDA = "#15803D"
C_NEXT = "#7E22CE"
C_RAND = "#0F766E"
C_PREV = "#1D4ED8"
C_BUZZ = "#DB2777"

INK = "#111827"
MUTED = "#4B5563"
HAIR = "#9CA3AF"
PAPER = "#F3F4F6"
BOARD = "#FBFBFA"


def Y(row: int) -> float:
    return ROW1 + (row - 1) * P


def X(col: str) -> float:
    return COL[col]


# Gutters between hole columns (wires travel here, not through unrelated holes).
G_DE = (D + E) / 2
G_FG = (F + G) / 2
G_GH = (G + H) / 2
G_HI = (H + I) / 2
G_IJ = (I + J) / 2
G_SCL = J + 30  # between column j and the right red rail


def svg_escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


parts: list[str] = []
image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
draw = ImageDraw.Draw(image)
_fonts: dict[tuple[int, int], ImageFont.FreeTypeFont] = {}


def font(size: int, weight: str) -> ImageFont.FreeTypeFont:
    key = (size, 1 if int(weight) >= 600 else 0)
    if key not in _fonts:
        path = r"C:\Windows\Fonts\segoeuib.ttf" if key[1] else r"C:\Windows\Fonts\segoeui.ttf"
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


def pil_anchor(anchor: str) -> str:
    return {"start": "lm", "middle": "mm", "end": "rm"}[anchor]


def add(fragment: str) -> None:
    parts.append(fragment)


def rect(x, y, w, h, fill, stroke="none", sw=0, rx=0, extra="") -> None:
    add(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
    )
    outline = None if stroke in ("none", "") else stroke
    pil_fill = None if fill in ("none", "") else fill
    kwargs = {"fill": pil_fill}
    if outline:
        kwargs["outline"] = outline
        kwargs["width"] = max(1, int(round(sw)))
    draw.rounded_rectangle([x, y, x + w, y + h], radius=rx, **kwargs)


def circle(cx, cy, r, fill, stroke="none", sw=0) -> None:
    add(
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}"/>'
    )
    outline = None if stroke in ("none", "") else stroke
    pil_fill = None if fill in ("none", "") else fill
    kwargs = {"fill": pil_fill}
    if outline:
        kwargs["outline"] = outline
        kwargs["width"] = max(1, int(round(sw)))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], **kwargs)


def line(x1, y1, x2, y2, stroke, sw, extra="") -> None:
    add(
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'
    )
    draw.line([(x1, y1), (x2, y2)], fill=stroke, width=max(1, int(round(sw))))


def poly(points, stroke, sw, fill="none", extra="") -> None:
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    add(
        f'<polyline points="{d}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
    )
    draw.line(points, fill=stroke, width=max(1, int(round(sw))), joint="curve")


def text(x, y, s, size, fill, anchor="start", weight="400", family="Segoe UI", extra="") -> None:
    anchor_map = {"start": "start", "middle": "middle", "end": "end"}
    add(
        f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" '
        f'font-family="{family}, Arial, sans-serif" font-weight="{weight}" '
        f'text-anchor="{anchor_map[anchor]}" dominant-baseline="middle" {extra}>'
        f'{svg_escape(s)}</text>'
    )
    stroke_width = 0
    stroke_fill = None
    if 'stroke="#ffffff"' in extra or "stroke='#ffffff'" in extra:
        stroke_width = 3
        stroke_fill = "#ffffff"
    draw.text(
        (x, y),
        s,
        font=font(size, weight),
        fill=fill,
        anchor=pil_anchor(anchor),
        stroke_width=stroke_width,
        stroke_fill=stroke_fill,
    )


def halo_text(x, y, s, size, fill, anchor="start", weight="700") -> None:
    # White stroke behind the glyphs so tags stay readable on wires and the ESP32.
    text(
        x, y, s, size, fill, anchor, weight,
        extra='stroke="#ffffff" stroke-width="3.5" paint-order="stroke" stroke-linejoin="round"',
    )


def wire(points, color) -> None:
    poly(points, "#ffffff", 10)
    poly(points, color, 4.25)


def endpoint(x, y, color) -> None:
    circle(x, y, 8, "#ffffff")
    circle(x, y, 5.6, color)
    circle(x, y, 2.2, "#ffffff")


def hole(cx, cy, plugged=False) -> None:
    circle(cx, cy, 6.2, "#E5E7EB")
    circle(cx, cy, 4.6, "#3F3F46")
    circle(cx + 1.1, cy - 1.3, 1.15, "#6B7280")


# ---------------------------------------------------------------------------
# Background, title
# ---------------------------------------------------------------------------

add(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">'
)
add(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="{PAPER}"/>')

text(
    WIDTH / 2, 40,
    "Weather kit wiring — unplug USB before moving a wire. Screen uses 3.3V, never 5V.",
    26, INK, "middle", "700",
)
text(
    WIDTH / 2, 74,
    "Hole name is column + row (i3 = column i, row 3).   a–e are one node.   f–j are the other.   The center gap breaks the row.   Power rails are separate.",
    15, MUTED, "middle", "400",
)

# ---------------------------------------------------------------------------
# Breadboard body
# ---------------------------------------------------------------------------

board_top = Y(1) - 96
board_bot = Y(30) + 46
rect(BOARD_L - 18, board_top + 5, BOARD_R - BOARD_L + 36, board_bot - board_top, "#E5E7EB", rx=18)
rect(BOARD_L - 18, board_top, BOARD_R - BOARD_L + 36, board_bot - board_top, BOARD, "#D1D5DB", 1.5, rx=16)

# Center trench
trench_x = E + 16
trench_w = F - E - 32
rect(trench_x, Y(1) - 28, trench_w, Y(30) - Y(1) + 56, "#EEF0F2", rx=8)

# Tie-point groups: a visual cue that five holes share a node.
for row in range(1, 31):
    y = Y(row)
    rect(A - 14, y - 13, E - A + 28, 26, "#F3F4F6", rx=6)
    rect(F - 14, y - 13, J - F + 28, 26, "#F3F4F6", rx=6)

# Rail stripes
def rail_stripe(x, color):
    rect(x - 3, Y(1) - 16, 6, Y(30) - Y(1) + 32, color, rx=3)

rail_stripe(RED - 16, "#FECACA")
rail_stripe(BLUE - 16, "#BFDBFE")
rail_stripe(RRED - 16, "#FECACA")
rail_stripe(RBLUE - 16, "#BFDBFE")
# Colored indicator lines, like the printed stripes on the real board.
line(RED - 16, Y(1) - 10, RED - 16, Y(30) + 10, "#EF4444", 3)
line(BLUE - 16, Y(1) - 10, BLUE - 16, Y(30) + 10, "#2563EB", 3)
line(RRED - 16, Y(1) - 10, RRED - 16, Y(30) + 10, "#F87171", 2)
line(RBLUE - 16, Y(1) - 10, RBLUE - 16, Y(30) + 10, "#60A5FA", 2)

# Holes
for row in range(1, 31):
    y = Y(row)
    for x in (RED, BLUE, RRED, RBLUE):
        hole(x, y)
    for x in COL.values():
        hole(x, y)

# Row numbers, in the gap between the left ground rail and column a.
for row in range(1, 31):
    bold = row % 5 == 0
    text((BLUE + A) / 2, Y(row), str(row), 13 if bold else 12,
         INK if bold else "#6B7280", "middle", "700" if bold else "500")

# Column letters
for col, x in COL.items():
    text(x, Y(1) - 112, col, 16, INK, "middle", "700")
    text(x, Y(30) + 36, col, 16, INK, "middle", "700")

# Rail names. Left rails are the only ones that are powered.
def pill(x, y, label, fill, fg="#ffffff"):
    # Approximate width: 0.62em per character + padding.
    pw = max(46, 12 + len(label) * 11)
    rect(x - pw / 2, y - 13, pw, 26, fill, rx=13)
    text(x, y, label, 14, fg, "middle", "700")

# Rails sit 38px apart, so the badges grow away from each other instead of overlapping.
pill(RED - 18, Y(1) - 112, "3.3V", C_3V3)
pill(BLUE + 16, Y(1) - 112, "GND", C_GND)
pill(RED - 18, Y(30) + 36, "3.3V", C_3V3)
pill(BLUE + 16, Y(30) + 36, "GND", C_GND)
text(RRED, Y(1) - 112, "+", 18, "#B91C1C", "middle", "700")
text(RBLUE, Y(1) - 112, "−", 18, "#1D4ED8", "middle", "700")
text(RRED, Y(30) + 36, "+", 18, "#B91C1C", "middle", "700")
text(RBLUE, Y(30) + 36, "−", 18, "#1D4ED8", "middle", "700")
text((RRED + RBLUE) / 2, Y(1) - 78, "not used", 11, "#6B7280", "middle", "600")

# ---------------------------------------------------------------------------
# ESP32 — dark rectangle over columns a–j, rows 1–19
# ---------------------------------------------------------------------------

esp_l = A - 20
esp_r = J + 20
esp_t = Y(1) - 78
esp_b = Y(19) + 8
rect(esp_l, esp_t, esp_r - esp_l, esp_b - esp_t, "#111827", rx=12)

# Antenna section above row 1 (gold meander, centered). Kept above the ground jumper.
ant_cx = (A + J) / 2
ant_top = esp_t + 6
for n, half in enumerate((54, 40, 28)):
    yy = ant_top + 6 + n * 7
    line(ant_cx - half, yy, ant_cx + half, yy, "#E8C56B", 2.4)
    if n < 2:
        side = ant_cx + half if n % 2 == 0 else ant_cx - half
        line(side, yy, side, yy + 7, "#E8C56B", 2.4)
text(ant_cx, ant_top + 34, "antenna", 13, "#F6D98A", "middle", "700")

# Metal module can.
can_l = B + 8
can_r = I - 8
can_t = Y(2) - 8
can_b = Y(8) + 10
rect(can_l, can_t, can_r - can_l, can_b - can_t, "#D7DBE0", "#9CA3AF", 1.5, rx=4)
text((can_l + can_r) / 2, (can_t + can_b) / 2 - 10, "ESP-WROOM-32", 16, "#374151", "middle", "700")
text((can_l + can_r) / 2, (can_t + can_b) / 2 + 12, "ESP32", 13, "#4B5563", "middle", "600")

# Kept in the clear pocket left of the buzzer jumper, which runs the height of the board.
text(A + 26, Y(11), "ESP32 DevKit", 15, "#E5E7EB", "start", "700")
text(A + 26, Y(13), "rows 1–19", 13, "#9CA3AF", "start", "600")

# USB receptacle just under the board, in the gap above the Previous button.
usb_w, usb_h = 46, 12
usb_cx = (A + J) / 2
usb_top = esp_b
rect(usb_cx - usb_w / 2, usb_top, usb_w, usb_h, "#D1D5DB", "#6B7280", 1.2, rx=2)
rect(usb_cx - 12, usb_top + usb_h - 4, 24, 5, "#4B5563", rx=1)
text(usb_cx + usb_w / 2 + 8, usb_top + usb_h / 2, "USB", 12, "#374151", "start", "700")

# All 38 header pins as gold pads so the rows line up. Labels come later, only for used pins.
for row in range(1, 20):
    circle(A, Y(row), 5.2, "#E8C56B", "#111827", 1.2)
    circle(J, Y(row), 5.2, "#E8C56B", "#111827", 1.2)

# 5V pin: prohibited. No wire lands here.
circle(A, Y(19), 9, "none", C_3V3, 2.2)
line(A - 6.5, Y(19) - 6.5, A + 6.5, Y(19) + 6.5, C_3V3, 2.2)

# ---------------------------------------------------------------------------
# Buttons straddling the center gap (legs on e and f)
# ---------------------------------------------------------------------------

def button(row_top, row_bot, name):
    x1 = E - 12
    x2 = F + 12
    y1 = Y(row_top) - 8
    y2 = Y(row_bot) + 8
    rect(x1, y1, x2 - x1, y2 - y1, "#4B5563", "#1F2937", 1.4, rx=8)
    cx = (E + F) / 2
    cy = (Y(row_top) + Y(row_bot)) / 2
    circle(cx, cy - 8, 14, "#1F2937", "#111827", 1)
    circle(cx, cy - 8, 9, "#374151")
    text(cx, cy + 16, name, 12, "#F9FAFB", "middle", "700")
    # Four legs, drawn on top of the body so the holes they occupy stay obvious.
    for col in ("e", "f"):
        for row in (row_top, row_bot):
            circle(X(col), Y(row), 5, "#D1D5DB", "#111827", 1)


button(20, 22, "Previous")
button(23, 25, "Next")
button(27, 29, "Random")

# ---------------------------------------------------------------------------
# Active buzzer. + leg is the upper pin (toward GPIO23).
# ---------------------------------------------------------------------------

bz_cx, bz_cy = C, (Y(28) + Y(30)) / 2
bz_r = 50
circle(bz_cx, bz_cy, bz_r + 2, "#111827")
circle(bz_cx, bz_cy, bz_r, "#1F2937")
circle(bz_cx, bz_cy - 16, 14, "#F9FAFB")  # sound port, toward GPIO23 / the + side
text(bz_cx, bz_cy - 16, "+", 16, C_BUZZ, "middle", "700")
text(bz_cx, bz_cy + 16, "TMB12A03", 11, "#F9FAFB", "middle", "700")
# Pins
circle(C, Y(28), 5, "#D1D5DB", "#111827", 1)
circle(C, Y(30), 5, "#D1D5DB", "#111827", 1)
halo_text(C - 16, Y(28), "+", 14, C_BUZZ, "end")
halo_text(C - 14, Y(30), "−", 14, C_GND, "end")

# ---------------------------------------------------------------------------
# OLED. Header in column f; the glass hangs off the right edge of the board.
# ---------------------------------------------------------------------------

neck_l = F + 8
neck_r = BOARD_R + 8
neck_t = Y(26) - 18
neck_b = Y(29) + 18
rect(neck_l, neck_t, neck_r - neck_l, neck_b - neck_t, "#111827", rx=4)

screen_w, screen_h = 292, 268
screen_l = neck_r - 10
screen_cy = (Y(26) + Y(29)) / 2
screen_t = screen_cy - screen_h / 2
rect(screen_l, screen_t, screen_w, screen_h, "#111827", rx=8)
# Glass
rect(screen_l + 16, screen_t + 46, screen_w - 32, screen_h - 78, "#0B1220", "#1F2937", 1, rx=2)
text(screen_l + screen_w / 2, screen_t + 24, "0.96 inch OLED", 14, "#E5E7EB", "middle", "700")
text(screen_l + screen_w / 2, screen_t + screen_h / 2 - 8, "SSD1306", 13, "#6B7280", "middle", "600")
text(screen_l + screen_w / 2, screen_t + screen_h / 2 + 14, "I2C", 13, "#6B7280", "middle", "600")

# Pin names on the glass bezel, one per header hole. Leaders run along the neck.
oled_pins = [
    (26, "GND    f26", C_GND),
    (27, "VCC  3.3V    f27", C_3V3),
    (28, "SCL    f28", C_SCL),
    (29, "SDA    f29", C_SDA),
]
for row, name, color in oled_pins:
    circle(F, Y(row), 5.4, color, "#111827", 1)
    # Leader from the hole, across the neck, to the screen's left edge.
    line(F + 8, Y(row), screen_l + 8, Y(row), color, 1.6)
    text(screen_l + 22, Y(row), name, 13, color, "start", "700")

# The random-button legs and the OLED header were both specified on f27 and f29.
# Say so on the diagram so the shared holes are not mistaken for a drawing error.
text(
    screen_l, screen_t + screen_h + 20,
    "f27 and f29: OLED pin and Random leg share the hole.",
    12, C_3V3, "start", "700",
)

# ---------------------------------------------------------------------------
# Wires
# ---------------------------------------------------------------------------

wires = []

# 3.3V: b1 (same node as the 3V3 pin) to the left red rail.
wires.append((C_3V3, [(B, Y(1)), (RED, Y(1))]))

# 3.3V: OLED VCC f27 to the left red rail, in the gutter between rows 26 and 27
# so it does not land in the button-ground holes on row 27.
ch_vcc = Y(26) + 16
wires.append((C_3V3, [(F, Y(27)), (F, ch_vcc), (RED, ch_vcc), (RED, Y(27))]))

# GND: i1 (same node as j1 GND) up and across the top of the DevKit, then down
# to the left blue rail. It must not run along row 1 — that row's a–e side is 3.3V.
gnd_top = Y(1) - 18
wires.append((C_GND, [(I, Y(1)), (I, gnd_top), (BLUE, gnd_top), (BLUE, Y(1))]))

# GND: second ground, e14 (same node as a14 GND) to the left blue rail.
ch_e14 = Y(14) - 12
wires.append((C_GND, [(E, Y(14)), (E, ch_e14), (BLUE, ch_e14), (BLUE, Y(14))]))

# GND: OLED GND f26 to the left blue rail, gutter between rows 25 and 26.
ch_og = Y(26) - 16
wires.append((C_GND, [(F, Y(26)), (F, ch_og), (BLUE, ch_og), (BLUE, Y(26))]))

# Button grounds, e-side leg to the left blue rail (same node along a–e).
for row in (20, 23, 27):
    wires.append((C_GND, [(E, Y(row)), (BLUE, Y(row))]))

# Buzzer − pin, c30, to the left blue rail.
wires.append((C_GND, [(C, Y(30)), (BLUE, Y(30))]))

# SCL: f28 to i3 (GPIO22). Vertical run just right of column j.
wires.append((C_SCL, [(F, Y(28)), (G_SCL, Y(28)), (G_SCL, Y(3)), (I, Y(3))]))

# SDA: f29 to i6 (GPIO21).
wires.append((C_SDA, [(F, Y(29)), (G_IJ, Y(29)), (G_IJ, Y(6)), (I, Y(6))]))

# Previous, GPIO17: f20 to i11.
wires.append((C_PREV, [(F, Y(20)), (G_FG, Y(20)), (G_FG, Y(11)), (I, Y(11))]))

# Next, GPIO4: f23 to i13.
wires.append((C_NEXT, [(F, Y(23)), (G_GH, Y(23)), (G_GH, Y(13)), (I, Y(13))]))

# Random, GPIO16: f27 to i12.
wires.append((C_RAND, [(F, Y(27)), (G_HI, Y(27)), (G_HI, Y(12)), (I, Y(12))]))

# Buzzer +, d28 (same node as c28) to i2 (GPIO23). Vertical in the d–e gutter,
# then across row 2, which is clear of the other vertical runs.
wires.append((C_BUZZ, [(D, Y(28)), (G_DE, Y(28)), (G_DE, Y(2)), (I, Y(2))]))

for color, pts in wires:
    wire(pts, color)

# Endpoints — the holes a wire is actually plugged into.
ends = [
    (B, 1, C_3V3), (RED, Y(1), C_3V3),
    (F, Y(27), C_3V3), (RED, Y(27), C_3V3),
    (I, Y(1), C_GND), (BLUE, Y(1), C_GND),
    (E, Y(14), C_GND), (BLUE, Y(14), C_GND),
    (F, Y(26), C_GND), (BLUE, Y(26), C_GND),
    (E, Y(20), C_GND), (BLUE, Y(20), C_GND),
    (E, Y(23), C_GND), (BLUE, Y(23), C_GND),
    (E, Y(27), C_GND), (BLUE, Y(27), C_GND),
    (C, Y(30), C_GND), (BLUE, Y(30), C_GND),
    (F, Y(28), C_SCL), (I, Y(3), C_SCL),
    (F, Y(29), C_SDA), (I, Y(6), C_SDA),
    (F, Y(20), C_PREV), (I, Y(11), C_PREV),
    (F, Y(23), C_NEXT), (I, Y(13), C_NEXT),
    (F, Y(27), C_RAND), (I, Y(12), C_RAND),
    (D, Y(28), C_BUZZ), (I, Y(2), C_BUZZ),
]
for x, y, color in ends:
    endpoint(x, y, color)

# f27 is one hole with two wires: OLED VCC (red) and Random / GPIO16 (teal).
circle(F, Y(27), 8, "#ffffff")
circle(F, Y(27), 5.6, C_3V3)
circle(F, Y(27), 2.6, C_RAND)

# ---------------------------------------------------------------------------
# Pin labels (only pins that have a wire, plus 3V3, GND, and 5V DO NOT USE)
# Dashed leaders are labels, not jumpers.
# ---------------------------------------------------------------------------

def leader(x1, y1, x2, y2, color):
    add(
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="2 3"/>'
    )
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist == 0:
        return
    ux, uy = (x2 - x1) / dist, (y2 - y1) / dist
    pos = 0.0
    on = True
    while pos < dist:
        nxt = min(dist, pos + 3.0)
        if on:
            draw.line(
                [(x1 + ux * pos, y1 + uy * pos), (x1 + ux * nxt, y1 + uy * nxt)],
                fill=color,
                width=1,
            )
        pos = nxt
        on = not on


left_labels = [
    (1, "3V3", C_3V3),
    (14, "GND", C_GND),
    (19, "5V   DO NOT USE", C_3V3),
]
for row, name, color in left_labels:
    text(BOARD_L - 28, Y(row), name, 16, color, "end", "700")
    leader(BOARD_L - 24, Y(row), A - 12, Y(row), color)

right_labels = [
    (1, "GND", C_GND),
    (2, "GPIO23   Buzzer", C_BUZZ),
    (3, "GPIO22   SCL", C_SCL),
    (6, "GPIO21   SDA", C_SDA),
    (11, "GPIO17   Previous", C_PREV),
    (12, "GPIO16   Random", C_RAND),
    (13, "GPIO4   Next", C_NEXT),
]
for row, name, color in right_labels:
    text(BOARD_R + 28, Y(row), name, 16, color, "start", "700")
    leader(J + 12, Y(row), BOARD_R + 22, Y(row), color)

# Hole tags at the landing spots a builder has to find by counting.
tags = [
    ("b1", B - 2, Y(1) + 15, C_3V3, "end"),
    ("i1", I - 14, gnd_top - 12, C_GND, "end"),
    ("e14", E + 16, Y(14) + 14, C_GND, "start"),
    ("i2", I - 14, Y(2) - 13, C_BUZZ, "end"),
    ("i3", I - 14, Y(3) - 13, C_SCL, "end"),
    ("i6", I - 14, Y(6) - 13, C_SDA, "end"),
    ("i11", I - 16, Y(11) - 13, C_PREV, "end"),
    ("i12", I - 16, Y(12) - 13, C_RAND, "end"),
    ("i13", I - 16, Y(13) - 13, C_NEXT, "end"),
    ("f20", F + 12, Y(20) - 13, C_PREV, "start"),
    ("e20", E - 12, Y(20) - 13, C_GND, "end"),
    ("f23", F + 12, Y(23) - 13, C_NEXT, "start"),
    ("e23", E - 12, Y(23) - 13, C_GND, "end"),
    ("d28", C + 8, Y(28) - 38, C_BUZZ, "start"),
    ("c28 +", C - 58, Y(28) - 8, C_BUZZ, "end"),
    ("e27", B, Y(27) - 14, C_GND, "middle"),
    ("c30", BLUE - 8, Y(30) - 15, C_GND, "end"),
]
for s, x, y, color, anchor in tags:
    halo_text(x, y, s, 12, color, anchor)

# ---------------------------------------------------------------------------
# Legend and a short reading card
# ---------------------------------------------------------------------------

legend = [
    (C_3V3, "3.3V"),
    (C_GND, "GND"),
    (C_SCL, "SCL"),
    (C_SDA, "SDA"),
    (C_NEXT, "Next (GPIO4)"),
    (C_RAND, "Random (GPIO16)"),
    (C_PREV, "Previous (GPIO17)"),
    (C_BUZZ, "Buzzer (GPIO23)"),
]

card_x, card_y = 1320, 150
card_w, card_h = 520, 430
rect(card_x, card_y, card_w, card_h, "#FFFFFF", "#E5E7EB", 1.2, rx=12)
text(card_x + 24, card_y + 32, "Wires", 18, INK, "start", "700")
for i, (color, name) in enumerate(legend):
    yy = card_y + 72 + i * 36
    line(card_x + 28, yy, card_x + 78, yy, "#ffffff", 10)
    line(card_x + 28, yy, card_x + 78, yy, color, 5)
    circle(card_x + 28, yy, 5, color)
    circle(card_x + 78, yy, 5, color)
    text(card_x + 98, yy, name, 16, INK, "start", "600")

read_y = card_y + card_h + 28
rect(card_x, read_y, card_w, 250, "#FFFFFF", "#E5E7EB", 1.2, rx=12)
text(card_x + 24, read_y + 32, "Before you move a wire", 18, INK, "start", "700")
notes = [
    "Unplug USB first.",
    "Screen VCC goes to the left red rail only.",
    "That rail is 3.3V. Never use the 5V pin.",
    "Left red and left blue are not tied to the right rails.",
    "A button press shorts its e leg to its f leg.",
    "Buzzer + (c28) faces GPIO23. Other leg is GND.",
]
for i, note in enumerate(notes):
    text(card_x + 24, read_y + 68 + i * 28, note, 14, MUTED, "start", "400")

add("</svg>")

svg_path = OUT / "wiring-diagram.svg"
svg_path.write_text("".join(parts), encoding="utf-8")
png_path = OUT / "wiring-diagram.png"
image.save(png_path, "PNG")
print(f"wrote {svg_path} ({svg_path.stat().st_size} bytes)")
print(f"wrote {png_path} ({png_path.stat().st_size} bytes) {image.size}")
