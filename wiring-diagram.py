"""Exact top-down wiring diagram for the ESP32 weather station kit.

Draws every label from coordinates and writes wiring-diagram.svg + wiring-diagram.png
and copies to assets/. Matches the verified firmware (Haifa GPIO17, Refresh GPIO4,
Random GPIO16) with zero shared/shorted OLED holes.
"""

import math
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(r"C:\Users\saura\Downloads\Hackathon")
ASSETS = OUT / "assets"
ASSETS.mkdir(exist_ok=True)

WIDTH, HEIGHT = 1920, 1500
P = 36
ROW1 = 230

BOARD_L = 260
RED = BOARD_L + 36
BLUE = RED + 38
A = BLUE + 70
B = A + P
C = B + P
D = C + P
E = D + P
CENTER = 84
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
C_REFR = "#7E22CE"   # GPIO4  Refresh
C_RAND = "#0F766E"   # GPIO16 Random
C_HOME = "#1D4ED8"   # GPIO17 Haifa (Home)
C_BUZZ = "#DB2777"   # GPIO23 Buzzer

INK = "#0F172A"
MUTED = "#475569"
PAPER = "#F8FAFC"
BOARD = "#FFFFFF"


def Y(row: int) -> float:
    return ROW1 + (row - 1) * P


def X(col: str) -> float:
    return COL[col]


G_DE = (D + E) / 2
G_FG = (F + G) / 2
G_GH = (G + H) / 2
G_HI = (H + I) / 2
G_IJ = (I + J) / 2
G_SCL = J + 30


def svg_escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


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
    add(
        f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" '
        f'font-family="{family}, Arial, sans-serif" font-weight="{weight}" '
        f'text-anchor="{anchor}" dominant-baseline="middle" {extra}>'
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


def hole(cx, cy) -> None:
    circle(cx, cy, 6.2, "#E2E8F0")
    circle(cx, cy, 4.6, "#334155")
    circle(cx + 1.1, cy - 1.3, 1.15, "#64748B")


add(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">'
)
add(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="{PAPER}"/>')

text(
    WIDTH / 2, 40,
    "ESP32 Weather Station Breadboard Wiring — 3.3V Logic & Display (Never Use 5V or GPIO0)",
    25, INK, "middle", "700",
)
text(
    WIDTH / 2, 74,
    "Coordinates are column + row (e.g., i3 = column i, row 3). Columns a–e share one node per row; f–j share another across the center trench.",
    15, MUTED, "middle", "400",
)

# Breadboard body
board_top = Y(1) - 96
board_bot = Y(30) + 52
rect(BOARD_L - 18, board_top + 5, BOARD_R - BOARD_L + 36, board_bot - board_top, "#E2E8F0", rx=18)
rect(BOARD_L - 18, board_top, BOARD_R - BOARD_L + 36, board_bot - board_top, BOARD, "#CBD5E1", 1.5, rx=16)

trench_x = E + 16
trench_w = F - E - 32
rect(trench_x, Y(1) - 28, trench_w, Y(30) - Y(1) + 56, "#EEF2F6", rx=8)

for row in range(1, 31):
    y = Y(row)
    rect(A - 14, y - 13, E - A + 28, 26, "#F1F5F9", rx=6)
    rect(F - 14, y - 13, J - F + 28, 26, "#F1F5F9", rx=6)


def rail_stripe(x, color):
    rect(x - 3, Y(1) - 16, 6, Y(30) - Y(1) + 32, color, rx=3)


rail_stripe(RED - 16, "#FECACA")
rail_stripe(BLUE - 16, "#BFDBFE")
rail_stripe(RRED - 16, "#FECACA")
rail_stripe(RBLUE - 16, "#BFDBFE")
line(RED - 16, Y(1) - 10, RED - 16, Y(30) + 10, "#EF4444", 3)
line(BLUE - 16, Y(1) - 10, BLUE - 16, Y(30) + 10, "#2563EB", 3)
line(RRED - 16, Y(1) - 10, RRED - 16, Y(30) + 10, "#FCA5A5", 2)
line(RBLUE - 16, Y(1) - 10, RBLUE - 16, Y(30) + 10, "#93C5FD", 2)

for row in range(1, 31):
    y = Y(row)
    for x in (RED, BLUE, RRED, RBLUE):
        hole(x, y)
    for x in COL.values():
        hole(x, y)

for row in range(1, 31):
    bold = row % 5 == 0
    text((BLUE + A) / 2, Y(row), str(row), 13 if bold else 12,
         INK if bold else "#64748B", "middle", "700" if bold else "500")

for col, x in COL.items():
    text(x, Y(1) - 112, col, 16, INK, "middle", "700")
    text(x, Y(30) + 38, col, 16, INK, "middle", "700")


def pill(x, y, label, fill, fg="#ffffff"):
    pw = max(46, 12 + len(label) * 11)
    rect(x - pw / 2, y - 13, pw, 26, fill, rx=13)
    text(x, y, label, 14, fg, "middle", "700")


pill(RED - 18, Y(1) - 112, "3.3V", C_3V3)
pill(BLUE + 16, Y(1) - 112, "GND", C_GND)
pill(RED - 18, Y(30) + 38, "3.3V", C_3V3)
pill(BLUE + 16, Y(30) + 38, "GND", C_GND)
text(RRED, Y(1) - 112, "+", 18, "#B91C1C", "middle", "700")
text(RBLUE, Y(1) - 112, "−", 18, "#1D4ED8", "middle", "700")
text((RRED + RBLUE) / 2, Y(1) - 78, "isolated", 11, "#64748B", "middle", "600")

# ESP32 — 38-pin DevKit over columns a–j, rows 1–19
esp_l = A - 20
esp_r = J + 20
esp_t = Y(1) - 78
esp_b = Y(19) + 8
rect(esp_l, esp_t, esp_r - esp_l, esp_b - esp_t, "#0F172A", rx=12)

ant_cx = (A + J) / 2
ant_top = esp_t + 6
for n, half in enumerate((54, 40, 28)):
    yy = ant_top + 6 + n * 7
    line(ant_cx - half, yy, ant_cx + half, yy, "#E8C56B", 2.4)
    if n < 2:
        side = ant_cx + half if n % 2 == 0 else ant_cx - half
        line(side, yy, side, yy + 7, "#E8C56B", 2.4)
text(ant_cx, ant_top + 34, "2.4 GHz antenna", 12, "#F6D98A", "middle", "700")

can_l = B + 8
can_r = I - 8
can_t = Y(2) - 8
can_b = Y(8) + 10
rect(can_l, can_t, can_r - can_l, can_b - can_t, "#D7DBE0", "#94A3B8", 1.5, rx=4)
text((can_l + can_r) / 2, (can_t + can_b) / 2 - 10, "ESP-WROOM-32", 16, "#1E293B", "middle", "700")
text((can_l + can_r) / 2, (can_t + can_b) / 2 + 12, "38-Pin DevKitC", 13, "#475569", "middle", "600")

text(A + 26, Y(11), "ESP32 DevKit", 15, "#E2E8F0", "start", "700")
text(A + 26, Y(12) + 8, "rows 1–19", 13, "#94A3B8", "start", "600")

usb_w, usb_h = 46, 12
usb_cx = (A + J) / 2
usb_top = esp_b
rect(usb_cx - usb_w / 2, usb_top, usb_w, usb_h, "#CBD5E1", "#64748B", 1.2, rx=2)
text(usb_cx + usb_w / 2 + 8, usb_top + usb_h / 2, "USB", 11, "#334155", "start", "700")

for row in range(1, 20):
    circle(A, Y(row), 5.2, "#E8C56B", "#0F172A", 1.2)
    circle(J, Y(row), 5.2, "#E8C56B", "#0F172A", 1.2)

# Prohibited pins: 5V (a19) and GPIO0 (j14)
for px, py in ((A, Y(19)), (J, Y(14))):
    circle(px, py, 9, "none", C_3V3, 2.2)
    line(px - 6.5, py - 6.5, px + 6.5, py + 6.5, C_3V3, 2.2)


# Three tactile buttons across e–f on non-overlapping rows:
# Haifa: row 20–21 (wired at row 20), Refresh: row 22–23 (wired at row 23), Random: row 24–25 (wired at row 24)
def button(row_top, row_bot, name, accent):
    x1 = E - 12
    x2 = F + 12
    y1 = Y(row_top) - 7
    y2 = Y(row_bot) + 7
    rect(x1, y1, x2 - x1, y2 - y1, "#334155", "#0F172A", 1.4, rx=7)
    cx = (E + F) / 2
    cy = (Y(row_top) + Y(row_bot)) / 2
    circle(cx, cy - 6, 10, "#0F172A", accent, 1.8)
    text(cx, cy + 12, name, 11, "#F8FAFC", "middle", "700")
    for col in ("e", "f"):
        for row in (row_top, row_bot):
            circle(X(col), Y(row), 4.8, "#CBD5E1", "#0F172A", 1)


button(20, 21, "Haifa", C_HOME)
button(22, 23, "Refresh", C_REFR)
button(24, 25, "Random", C_RAND)

# Active/Piezo buzzer TMB12A03 at c28 (+) and c30 (-)
bz_cx, bz_cy = C, (Y(28) + Y(30)) / 2
bz_r = 46
circle(bz_cx, bz_cy, bz_r + 2, "#0F172A")
circle(bz_cx, bz_cy, bz_r, "#1E293B")
circle(bz_cx, bz_cy - 14, 12, "#F8FAFC")
text(bz_cx, bz_cy - 14, "+", 15, C_BUZZ, "middle", "700")
text(bz_cx, bz_cy + 15, "TMB12A03", 11, "#F8FAFC", "middle", "700")
circle(C, Y(28), 5, "#CBD5E1", "#0F172A", 1)
circle(C, Y(30), 5, "#CBD5E1", "#0F172A", 1)
halo_text(C - 16, Y(28), "+", 14, C_BUZZ, "end")
halo_text(C - 14, Y(30), "−", 14, C_GND, "end")

# OLED JMD0.96D-1 (SSD1306 I2C) on dedicated rows f26–f29 (zero overlap with buttons!)
neck_l = F + 8
neck_r = BOARD_R + 18
neck_t = Y(26) - 18
neck_b = Y(29) + 18
rect(neck_l, neck_t, neck_r - neck_l, neck_b - neck_t, "#0F172A", rx=4)

screen_w, screen_h = 300, 258
screen_l = neck_r - 10
screen_cy = (Y(26) + Y(29)) / 2
screen_t = screen_cy - screen_h / 2
rect(screen_l, screen_t, screen_w, screen_h, "#0F172A", rx=8)
rect(screen_l + 16, screen_t + 44, screen_w - 32, screen_h - 72, "#060B14", "#1E293B", 1.2, rx=3)
# Simulated OLED readout preview inside glass
rect(screen_l + 20, screen_t + 48, screen_w - 40, 18, "#E0F2FE", rx=1)
text(screen_l + 28, screen_t + 57, "Haifa", 11, "#060B14", "start", "700")
text(screen_l + 145, screen_t + 108, "Haifa", 13, "#BAE6FD", "start", "600")
text(screen_l + 145, screen_t + 142, "21.8 C", 24, "#E0F2FE", "start", "700")
circle(screen_l + 82, screen_t + 128, 13, "#E0F2FE")

text(screen_l + screen_w / 2, screen_t + 22, "0.96\" OLED · JMD0.96D-1 (SSD1306)", 13, "#E2E8F0", "middle", "700")
text(screen_l + screen_w / 2, screen_t + screen_h - 14, "I2C 0x3C · 128×64 monochrome", 11, "#94A3B8", "middle", "600")

oled_pins = [
    (26, "GND  (f26)", C_GND),
    (27, "VCC 3.3V  (f27)", C_3V3),
    (28, "SCL  (f28)", C_SCL),
    (29, "SDA  (f29)", C_SDA),
]
for row, name, color in oled_pins:
    circle(F, Y(row), 5.4, color, "#0F172A", 1)
    line(F + 8, Y(row), screen_l - 8, Y(row), color, 1.8)
    halo_text((BOARD_R + screen_l) / 2 - 42, Y(row) - 10, name, 11, color, "start")

# Wires
wires = []
# 3.3V: b1 to left red rail
wires.append((C_3V3, [(B, Y(1)), (RED, Y(1))]))
# OLED VCC: f27 to left red rail via gutter between rows 26 and 27
ch_vcc = Y(26) + 18
wires.append((C_3V3, [(F, Y(27)), (F, ch_vcc), (RED, ch_vcc), (RED, Y(27))]))
# GND: i1 around top to left blue rail
gnd_top = Y(1) - 18
wires.append((C_GND, [(I, Y(1)), (I, gnd_top), (BLUE, gnd_top), (BLUE, Y(1))]))
# GND: e14 to left blue rail
ch_e14 = Y(14) - 12
wires.append((C_GND, [(E, Y(14)), (E, ch_e14), (BLUE, ch_e14), (BLUE, Y(14))]))
# OLED GND: f26 to left blue rail via gutter between rows 25 and 26
ch_og = Y(26) - 16
wires.append((C_GND, [(F, Y(26)), (F, ch_og), (BLUE, ch_og), (BLUE, Y(26))]))
# Button grounds: e20 (Haifa), e23 (Refresh), e24 (Random) to left blue rail
for row in (20, 23, 24):
    wires.append((C_GND, [(E, Y(row)), (BLUE, Y(row))]))
# Buzzer - pin: c30 to left blue rail
wires.append((C_GND, [(C, Y(30)), (BLUE, Y(30))]))
# SCL: f28 to i3 (GPIO22)
wires.append((C_SCL, [(F, Y(28)), (G_SCL, Y(28)), (G_SCL, Y(3)), (I, Y(3))]))
# SDA: f29 to i6 (GPIO21)
wires.append((C_SDA, [(F, Y(29)), (G_IJ, Y(29)), (G_IJ, Y(6)), (I, Y(6))]))
# Haifa (Home), GPIO17: f20 to i11
wires.append((C_HOME, [(F, Y(20)), (G_FG, Y(20)), (G_FG, Y(11)), (I, Y(11))]))
# Refresh, GPIO4: f23 to i13
wires.append((C_REFR, [(F, Y(23)), (G_GH, Y(23)), (G_GH, Y(13)), (I, Y(13))]))
# Random, GPIO16: f24 to i12
wires.append((C_RAND, [(F, Y(24)), (G_HI, Y(24)), (G_HI, Y(12)), (I, Y(12))]))
# Buzzer +, d28 to i2 (GPIO23)
wires.append((C_BUZZ, [(D, Y(28)), (G_DE, Y(28)), (G_DE, Y(2)), (I, Y(2))]))

for color, pts in wires:
    wire(pts, color)

ends = [
    (B, Y(1), C_3V3), (RED, Y(1), C_3V3),
    (F, Y(27), C_3V3), (RED, Y(27), C_3V3),
    (I, Y(1), C_GND), (BLUE, Y(1), C_GND),
    (E, Y(14), C_GND), (BLUE, Y(14), C_GND),
    (F, Y(26), C_GND), (BLUE, Y(26), C_GND),
    (E, Y(20), C_GND), (BLUE, Y(20), C_GND),
    (E, Y(23), C_GND), (BLUE, Y(23), C_GND),
    (E, Y(24), C_GND), (BLUE, Y(24), C_GND),
    (C, Y(30), C_GND), (BLUE, Y(30), C_GND),
    (F, Y(28), C_SCL), (I, Y(3), C_SCL),
    (F, Y(29), C_SDA), (I, Y(6), C_SDA),
    (F, Y(20), C_HOME), (I, Y(11), C_HOME),
    (F, Y(23), C_REFR), (I, Y(13), C_REFR),
    (F, Y(24), C_RAND), (I, Y(12), C_RAND),
    (D, Y(28), C_BUZZ), (I, Y(2), C_BUZZ),
]
for x, y, color in ends:
    endpoint(x, y, color)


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
            draw.line([(x1 + ux * pos, y1 + uy * pos), (x1 + ux * nxt, y1 + uy * nxt)], fill=color, width=1)
        pos = nxt
        on = not on


left_labels = [
    (1, "3V3", C_3V3),
    (14, "GND", C_GND),
    (19, "5V (DO NOT USE)", C_3V3),
]
for row, name, color in left_labels:
    text(BOARD_L - 26, Y(row), name, 15, color, "end", "700")
    leader(BOARD_L - 22, Y(row), A - 12, Y(row), color)

right_labels = [
    (1, "GND", C_GND),
    (2, "GPIO23 · Buzzer (+)", C_BUZZ),
    (3, "GPIO22 · OLED SCL", C_SCL),
    (6, "GPIO21 · OLED SDA", C_SDA),
    (11, "GPIO17 · Haifa (Home)", C_HOME),
    (12, "GPIO16 · Random City", C_RAND),
    (13, "GPIO4 · Refresh", C_REFR),
    (14, "GPIO0 · LEAVE EMPTY", C_3V3),
]
for row, name, color in right_labels:
    text(BOARD_R + 28, Y(row), name, 15, color, "start", "700")
    leader(J + 12, Y(row), BOARD_R + 22, Y(row), color)

tags = [
    ("b1", B - 2, Y(1) + 15, C_3V3, "end"),
    ("i1", I - 14, gnd_top - 12, C_GND, "end"),
    ("e14", E + 16, Y(14) + 14, C_GND, "start"),
    ("i2", I - 14, Y(2) - 13, C_BUZZ, "end"),
    ("i3", I - 14, Y(3) - 13, C_SCL, "end"),
    ("i6", I - 14, Y(6) - 13, C_SDA, "end"),
    ("i11", I - 16, Y(11) - 13, C_HOME, "end"),
    ("i12", I - 16, Y(12) - 13, C_RAND, "end"),
    ("i13", I - 16, Y(13) - 13, C_REFR, "end"),
    ("f20", F + 14, Y(20) - 12, C_HOME, "start"),
    ("e20", E - 14, Y(20) - 12, C_GND, "end"),
    ("f23", F + 14, Y(23) + 13, C_REFR, "start"),
    ("e23", E - 14, Y(23) + 13, C_GND, "end"),
    ("f24", F + 14, Y(24) - 12, C_RAND, "start"),
    ("e24", E - 14, Y(24) - 12, C_GND, "end"),
    ("d28", D + 8, Y(28) - 14, C_BUZZ, "start"),
    ("c30", BLUE + 10, Y(30) - 14, C_GND, "start"),
]
for s, x, y, color, anchor in tags:
    halo_text(x, y, s, 12, color, anchor)

# Legend & Safety Card
legend = [
    (C_3V3, "3.3V Power Rail"),
    (C_GND, "Ground (GND)"),
    (C_SCL, "I2C Clock — SCL (GPIO 22)"),
    (C_SDA, "I2C Data — SDA (GPIO 21)"),
    (C_REFR, "Refresh Button (GPIO 4)"),
    (C_RAND, "Random Button (GPIO 16)"),
    (C_HOME, "Haifa / Home Button (GPIO 17)"),
    (C_BUZZ, "Buzzer + (GPIO 23)"),
]

card_x, card_y = 1340, 145
card_w, card_h = 540, 420
rect(card_x, card_y, card_w, card_h, "#FFFFFF", "#CBD5E1", 1.2, rx=12)
text(card_x + 24, card_y + 32, "Signal Legend", 18, INK, "start", "700")
for i, (color, name) in enumerate(legend):
    yy = card_y + 72 + i * 38
    line(card_x + 28, yy, card_x + 78, yy, "#ffffff", 10)
    line(card_x + 28, yy, card_x + 78, yy, color, 5)
    circle(card_x + 28, yy, 5, color)
    circle(card_x + 78, yy, 5, color)
    text(card_x + 98, yy, name, 15, INK, "start", "600")

read_y = card_y + card_h + 26
rect(card_x, read_y, card_w, 275, "#FFFFFF", "#CBD5E1", 1.2, rx=12)
text(card_x + 24, read_y + 32, "Hardware Safety & Strap Rules", 18, INK, "start", "700")
notes = [
    "1. Unplug Micro-USB before inserting or moving any jumper.",
    "2. Power OLED VCC from 3.3V (left red rail) — never 5V.",
    "3. Keep buttons on rows 20–25 clear of OLED header f26–f29.",
    "4. Leave GPIO 0 (j14) unconnected so auto-reset flashing works.",
    "5. Pressing a tactile switch bridges its e-column leg to f-column.",
    "6. Left and right power rails are electrically independent.",
]
for i, note in enumerate(notes):
    text(card_x + 24, read_y + 70 + i * 31, note, 14, MUTED, "start", "400")

add("</svg>")

svg_path = OUT / "wiring-diagram.svg"
svg_path.write_text("".join(parts), encoding="utf-8")
png_path = OUT / "wiring-diagram.png"
image.save(png_path, "PNG")
shutil.copy2(svg_path, ASSETS / "wiring-diagram.svg")
shutil.copy2(png_path, ASSETS / "wiring-diagram.png")
print(f"wrote {svg_path} and {png_path}")
