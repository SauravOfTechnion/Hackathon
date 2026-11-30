"""Publication-grade PDF generator for the ESP32 Wi-Fi Weather Station report.

Technion — Israel Institute of Technology
Course: Selected Topics: Generative AI Tools — Winter — 00360714
Authors: Saurav Ramachandra Rao, Liza Zaritsky, Gal Goldstein
"""

import shutil
from pathlib import Path

from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    CondPageBreak,
    HRFlowable,
    Image,
    KeepTogether,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(r"C:\Users\saura\Downloads\Hackathon")
OUT = ROOT / "ESP32_Weather_App_Report.pdf"
OUT_REPORT_DIR = ROOT / "report" / "ESP32_Weather_App_Report.pdf"

# Register Windows TrueType fonts with full Unicode glyph coverage
pdfmetrics.registerFont(TTFont("Segoe", r"C:\Windows\Fonts\segoeui.ttf"))
pdfmetrics.registerFont(TTFont("Segoe-Bold", r"C:\Windows\Fonts\segoeuib.ttf"))
pdfmetrics.registerFont(TTFont("Segoe-Italic", r"C:\Windows\Fonts\segoeuii.ttf"))
pdfmetrics.registerFont(TTFont("Segoe-BoldItalic", r"C:\Windows\Fonts\segoeuiz.ttf"))
registerFontFamily(
    "Segoe",
    normal="Segoe",
    bold="Segoe-Bold",
    italic="Segoe-Italic",
    boldItalic="Segoe-BoldItalic",
)

pdfmetrics.registerFont(TTFont("Georgia", r"C:\Windows\Fonts\georgia.ttf"))
pdfmetrics.registerFont(TTFont("Georgia-Bold", r"C:\Windows\Fonts\georgiab.ttf"))
pdfmetrics.registerFont(TTFont("Georgia-Italic", r"C:\Windows\Fonts\georgiai.ttf"))
pdfmetrics.registerFont(TTFont("Georgia-BoldItalic", r"C:\Windows\Fonts\georgiaz.ttf"))
registerFontFamily(
    "Georgia",
    normal="Georgia",
    bold="Georgia-Bold",
    italic="Georgia-Italic",
    boldItalic="Georgia-BoldItalic",
)

pdfmetrics.registerFont(TTFont("Consolas", r"C:\Windows\Fonts\consola.ttf"))
pdfmetrics.registerFont(TTFont("Consolas-Bold", r"C:\Windows\Fonts\consolab.ttf"))

NAVY = HexColor("#0F4C81")
INK = HexColor("#0F172A")
MUTED = HexColor("#475569")
SURFACE = HexColor("#F8FAFC")
ROW_ALT = HexColor("#F1F5F9")
CODE_BG = HexColor("#F8FAFC")
RULE = HexColor("#CBD5E1")
WARN_BG = HexColor("#FEF2F2")
WARN_BORDER = HexColor("#DC2626")
WARN_INK = HexColor("#7F1D1D")


def S(name, **kw):
    base = dict(
        fontName="Georgia",
        fontSize=9.8,
        leading=14.2,
        textColor=INK,
        alignment=TA_JUSTIFY,
        spaceAfter=5,
    )
    base.update(kw)
    return ParagraphStyle(name, **base)


styles = {
    "kicker": S(
        "kicker",
        fontName="Segoe-Bold",
        fontSize=8.5,
        leading=11,
        textColor=NAVY,
        alignment=TA_LEFT,
        spaceAfter=2,
    ),
    "title": S(
        "title",
        fontName="Segoe-Bold",
        fontSize=21,
        leading=25,
        textColor=INK,
        alignment=TA_LEFT,
        spaceAfter=3,
    ),
    "sub": S(
        "sub",
        fontName="Segoe",
        fontSize=10.5,
        leading=14,
        textColor=MUTED,
        alignment=TA_LEFT,
        spaceAfter=3,
    ),
    "course": S(
        "course",
        fontName="Segoe",
        fontSize=9,
        leading=12.5,
        textColor=MUTED,
        alignment=TA_LEFT,
        spaceAfter=7,
    ),
    "author_head": S(
        "author_head",
        fontName="Segoe-Bold",
        fontSize=7.8,
        leading=10,
        textColor=NAVY,
        alignment=TA_LEFT,
        spaceAfter=2,
    ),
    "author_cell": S(
        "author_cell",
        fontName="Segoe",
        fontSize=8.6,
        leading=11.8,
        textColor=INK,
        alignment=TA_LEFT,
        spaceAfter=0,
    ),
    "h1": S(
        "h1",
        fontName="Segoe-Bold",
        fontSize=12.5,
        leading=16,
        textColor=NAVY,
        alignment=TA_LEFT,
        spaceBefore=11,
        spaceAfter=4,
        keepWithNext=True,
    ),
    "body": S("body"),
    "item_text": S(
        "item_text",
        alignment=TA_LEFT,
        spaceAfter=0,
        fontSize=9.6,
        leading=13.6,
    ),
    "marker": S(
        "marker",
        fontName="Segoe-Bold",
        fontSize=9.5,
        leading=13.6,
        textColor=NAVY,
        alignment=TA_LEFT,
        spaceAfter=0,
    ),
    "cell": S(
        "cell",
        fontName="Segoe",
        fontSize=8.5,
        leading=11.8,
        alignment=TA_LEFT,
        spaceAfter=0,
    ),
    "cell_mono": S(
        "cell_mono",
        fontName="Consolas",
        fontSize=8.2,
        leading=11.4,
        alignment=TA_LEFT,
        spaceAfter=0,
    ),
    "cellh": S(
        "cellh",
        fontName="Segoe-Bold",
        fontSize=8.5,
        leading=11.5,
        textColor=white,
        alignment=TA_LEFT,
        spaceAfter=0,
    ),
    "caption": S(
        "caption",
        fontName="Segoe-Italic",
        fontSize=8.3,
        leading=11.5,
        textColor=MUTED,
        alignment=TA_CENTER,
        spaceBefore=3,
        spaceAfter=7,
    ),
    "warn_title": S(
        "warn_title",
        fontName="Segoe-Bold",
        fontSize=8.8,
        leading=12,
        textColor=WARN_BORDER,
        alignment=TA_LEFT,
        spaceAfter=2,
    ),
    "warn_body": S(
        "warn_body",
        fontName="Segoe",
        fontSize=8.6,
        leading=12.2,
        textColor=WARN_INK,
        alignment=TA_LEFT,
        spaceAfter=0,
    ),
    "code": ParagraphStyle(
        "code",
        fontName="Consolas",
        fontSize=7.8,
        leading=10.8,
        textColor=INK,
        alignment=TA_LEFT,
    ),
}


def P(text, style="body"):
    return Paragraph(text, styles[style])


def H(num, title):
    return Paragraph(f"{num}.&nbsp;&nbsp;{title}", styles["h1"])


def bullet_table(items, usable_w, numbered=False):
    """Renders clean, properly hung bullet or numbered lists using a 2-column layout
    so ReportLab never substitutes its broken ZapfDingbats 'bullet' word."""
    rows = []
    for idx, item in enumerate(items, 1):
        mark = f"{idx}." if numbered else "&ndash;"
        rows.append([P(mark, "marker"), P(item, "item_text")])
    t = Table(rows, colWidths=[6.5 * mm, usable_w - 6.5 * mm])
    t.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 1.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
            ]
        )
    )
    return t


def data_table(headers, rows, widths, mono_cols=()):
    data = [[P(h, "cellh") for h in headers]]
    for row in rows:
        r = []
        for ci, c in enumerate(row):
            r.append(P(c, "cell_mono" if ci in mono_cols else "cell"))
        data.append(r)
    t = Table(data, colWidths=widths, repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5.5),
        ("TOPPADDING", (0, 0), (0, 0), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 4.5),
        ("TOPPADDING", (0, 1), (-1, -1), 3.8),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 3.8),
        ("LINEBELOW", (0, 1), (-1, -2), 0.35, RULE),
        ("LINEBELOW", (0, -1), (-1, -1), 0.8, NAVY),
    ]
    for i in range(1, len(data)):
        bg = ROW_ALT if i % 2 == 0 else white
        cmds.append(("BACKGROUND", (0, i), (-1, i), bg))
    t.setStyle(TableStyle(cmds))
    return t


def code_block(text, usable_w):
    pre = Preformatted(text, styles["code"])
    wrap = Table([[pre]], colWidths=[usable_w])
    wrap.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                ("LINEBEFORE", (0, 0), (0, -1), 2.2, NAVY),
            ]
        )
    )
    return wrap


def header_footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    # Top bar
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 9.5 * mm, w, 9.5 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Segoe-Bold", 8.2)
    canvas.drawString(18 * mm, h - 6.2 * mm, "ESP32 Wi-Fi Weather Station")
    canvas.setFont("Segoe", 8.2)
    canvas.drawRightString(
        w - 18 * mm,
        h - 6.2 * mm,
        "Technion  |  Selected Topics: Generative AI Tools (00360714)",
    )
    # Bottom bar
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 11.5 * mm, w - 18 * mm, 11.5 * mm)
    canvas.setFillColor(MUTED)
    canvas.setFont("Segoe", 8)
    canvas.drawString(
        18 * mm,
        6.8 * mm,
        "Saurav Ramachandra Rao  |  Liza Zaritsky  |  Gal Goldstein",
    )
    canvas.setFillColor(NAVY)
    canvas.setFont("Segoe-Bold", 8.2)
    canvas.drawRightString(w - 18 * mm, 6.8 * mm, f"Page {doc.page}")
    canvas.restoreState()


def build():
    usable = A4[0] - 36 * mm
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=15.5 * mm,
        bottomMargin=16 * mm,
        title="ESP32 Wi-Fi Weather Station — Technical Report",
        author="Saurav Ramachandra Rao, Liza Zaritsky, Gal Goldstein",
        subject="Technion Course 00360714 — Selected Topics: Generative AI Tools (Winter)",
    )

    story = []
    story.append(
        P(
            "TECHNION &mdash; ISRAEL INSTITUTE OF TECHNOLOGY &nbsp;|&nbsp; COURSE 00360714 (WINTER)",
            "kicker",
        )
    )
    story.append(P("ESP32 Wi-Fi Weather Station", "title"))
    story.append(
        P(
            "End-to-End Hardware Interfacing, Breadboard Layout, and Embedded Firmware for Real-Time City Weather",
            "sub",
        )
    )
    story.append(
        P(
            "<b>Course:</b> Selected Topics: Generative AI Tools &mdash; Winter &mdash; 00360714 &nbsp;&nbsp;|&nbsp;&nbsp; <b>Date:</b> 30 November 2026",
            "course",
        )
    )

    # Authors attribution card
    col_w = (usable - 12) / 3.0
    authors_inner = Table(
        [
            [
                P(
                    "<b>Saurav Ramachandra Rao</b><br/><font name='Consolas' size='7.8' color='#0F4C81'>saurav.rao@campus.technion.ac.il</font>",
                    "author_cell",
                ),
                P(
                    "<b>Liza Zaritsky</b><br/><font name='Consolas' size='7.8' color='#0F4C81'>liza@campus.technion.ac.il</font>",
                    "author_cell",
                ),
                P(
                    "<b>Gal Goldstein</b><br/><font name='Consolas' size='7.8' color='#0F4C81'>g-gal@campus.technion.ac.il</font>",
                    "author_cell",
                ),
            ]
        ],
        colWidths=[col_w, col_w, col_w],
    )
    authors_inner.setStyle(
        TableStyle(
            [
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    author_box = Table(
        [[P("PROJECT TEAM &amp; ATTRIBUTION", "author_head")], [authors_inner]],
        colWidths=[usable],
    )
    author_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), SURFACE),
                ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                ("LINEBEFORE", (0, 0), (0, -1), 2.5, NAVY),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (0, 0), 5),
                ("BOTTOMPADDING", (0, 0), (0, 0), 1),
                ("TOPPADDING", (0, 1), (0, 1), 1),
                ("BOTTOMPADDING", (0, 1), (0, 1), 6),
            ]
        )
    )
    story.append(author_box)
    story.append(Spacer(1, 3 * mm))

    # 1. Executive Summary
    story.append(H(1, "Executive Summary"))
    story.append(
        P(
            "This project designs, wires, and programs a standalone Wi-Fi desktop weather station built around a 38-pin "
            "<b>ESP-WROOM-32 DevKitC</b> microcontroller, a 0.96-inch monochrome I<super>2</super>C OLED display "
            "(<font name='Consolas' size='8.8'>JMD0.96D-1</font>, SSD1306 controller, 128&times;64 pixels), three tactile "
            "push-buttons, and an electromagnetic buzzer (<font name='Consolas' size='8.8'>TMB12A03</font>) assembled without "
            "soldering on a 30-row breadboard."
        )
    )
    story.append(
        P(
            "On startup over Micro-USB, the ESP32 joins the open 2.4 GHz campus network "
            "(<font name='Consolas' size='8.8'>TechPublic</font>), sends an HTTPS GET request to the keyless "
            "<b>Open-Meteo Forecast API</b> for <b>Haifa</b> (32.7940&deg; N, 34.9896&deg; E), and slides a weather card onto "
            "the OLED showing the city name, a custom-drawn 1-bit weather icon, and the live temperature in degrees Celsius. "
            "Three buttons let the user refresh the active city (<font name='Consolas' size='8.8'>GPIO 4</font>), shuffle "
            "randomly across 18 global cities (<font name='Consolas' size='8.8'>GPIO 16</font>), or return immediately to "
            "Haifa (<font name='Consolas' size='8.8'>GPIO 17</font>), confirmed by a crisp 1400 Hz tone burst on the buzzer "
            "(<font name='Consolas' size='8.8'>GPIO 23</font>)."
        )
    )

    # 2. Bill of Materials
    story.append(H(2, "Hardware Components (Bill of Materials)"))
    story.append(
        P(
            "Every component from the hardware kit was photographed, inspected for pin polarity and voltage ratings, and "
            "verified individually prior to full assembly:"
        )
    )
    story.append(
        data_table(
            ["Component", "Model / Specifications", "System Function"],
            [
                [
                    "<b>ESP32 DevKit Board</b>",
                    "ESP-WROOM-32 (38-pin, CP2102 USB-UART)",
                    "Dual-core 240 MHz MCU with 2.4 GHz 802.11b/g/n Wi-Fi, 4 MB flash, and onboard 3.3 V AMS1117 regulator.",
                ],
                [
                    "<b>0.96\" OLED Screen</b>",
                    "JMD0.96D-1 (SSD1306, 128&times;64, I<super>2</super>C)",
                    "Monochrome 1-bit-per-pixel display (GND, VCC, SCL, SDA) powered strictly at 3.3 V on I<super>2</super>C address 0x3C (400 kHz).",
                ],
                [
                    "<b>Tactile Switches (&times;3)</b>",
                    "6&times;6 mm 4-pin momentary SPST",
                    "Straddle the breadboard center trench to pull GPIO 4 (Refresh), GPIO 16 (Random), and GPIO 17 (Haifa) LOW on press.",
                ],
                [
                    "<b>Sound Buzzer</b>",
                    "TMB12A03 (2-pin, marked +)",
                    "Produces a 1400 Hz, 30 ms acoustic confirmation chirp via PWM on GPIO 23 whenever an action starts.",
                ],
                [
                    "<b>Solderless Breadboard</b>",
                    "400-point, 30 rows (a&ndash;e / f&ndash;j)",
                    "Hosts the ESP32 across rows 1&ndash;19, three switches on rows 20&ndash;25, OLED on f26&ndash;f29, and isolated left 3.3 V / GND rails.",
                ],
                [
                    "<b>Jumpers &amp; Data USB</b>",
                    "DuPont M-M / M-F wires + Micro-USB",
                    "Color-coded signal jumpers plus a data-capable Micro-USB cable for 5 V USB input and 460,800-baud flashing on COM6.",
                ],
            ],
            [38 * mm, 44 * mm, usable - 82 * mm],
        )
    )
    story.append(Spacer(1, 2 * mm))

    # 3. Functional Behavior & Weather Icons
    story.append(H(3, "User Controls, API Fields &amp; Weather Icon Engine"))
    story.append(
        P(
            "Eighteen cities are compiled into firmware (<font name='Consolas' size='8.8'>CITIES[]</font>): Haifa (default, "
            "index 0), Reykjavik, London, Paris, Cairo, Nairobi, Mumbai, Singapore, Tokyo, Sydney, Honolulu, New York, "
            "Mexico City, Rio, Cape Town, Dubai, Berlin, and Vancouver. Open-Meteo requires no API key and returns "
            "<font name='Consolas' size='8.8'>temperature_2m</font> (&deg;C, one decimal place) and WMO "
            "<font name='Consolas' size='8.8'>weather_code</font>:"
        )
    )
    story.append(
        data_table(
            ["Control", "ESP32 Pin", "Interactive Screen &amp; Network Behavior"],
            [
                [
                    "<b>Refresh</b>",
                    "GPIO 4",
                    "Shows inverted 'Refresh' banner, emits 1400 Hz beep, re-queries Open-Meteo for the active city, and slides card in.",
                ],
                [
                    "<b>Random City</b>",
                    "GPIO 16",
                    "Shows 'Random', rapidly cycles 10 city names (70 ms each, never repeating the current city), and fetches live weather.",
                ],
                [
                    "<b>Haifa (Home)</b>",
                    "GPIO 17",
                    "Resets index to 0, flashes 'Haifa' banner, fetches live Haifa conditions, and slides the home card in from x = 36 to 0.",
                ],
            ],
            [30 * mm, 24 * mm, usable - 54 * mm],
            mono_cols=(1,),
        )
    )
    story.append(Spacer(1, 3 * mm))
    story.append(
        data_table(
            ["WMO Weather Code", "Procedural 1-Bit Vector Icon Drawn on SSD1306"],
            [
                ["0 (Clear sky)", "Filled sun disk (radius 6 px) surrounded by eight 2-pixel-thick radial rays."],
                ["1 to 3 (Partly cloudy)", "Offset sun disk tucked behind a multi-circle rounded cloud silhouette."],
                ["45, 48 (Fog / rime fog)", "Three staggered horizontal rounded fog bars."],
                ["51&ndash;67, 80&ndash;82 (Drizzle / rain)", "Solid cloud silhouette above three pointed teardrop raindrops."],
                ["71 to 77 (Snowfall)", "Solid cloud silhouette above three 8-spoke asterisk snowflakes."],
                ["95 and above (Thunderstorm)", "Solid cloud silhouette above a two-triangle jagged lightning bolt."],
                ["All other codes", "Solid rounded cloud silhouette fallback."],
            ],
            [48 * mm, usable - 48 * mm],
        )
    )
    story.append(Spacer(1, 2 * mm))
    story.append(
        P(
            "If Wi-Fi fails to connect within 20 seconds, the OLED displays <font name='Consolas' size='8.8'>No WiFi</font>; "
            "if the HTTPS request or response check fails, it displays <font name='Consolas' size='8.8'>API error</font> while "
            "keeping the city name visible so the user can retry immediately with Refresh."
        )
    )

    # 4. Breadboard Layout & Wiring Diagram
    story.append(H(4, "Breadboard Layout, Pin Mapping &amp; Electrical Safety"))
    story.append(
        P(
            "Within each row 1&ndash;30 of the breadboard, columns <font name='Consolas' size='8.8'>a&ndash;e</font> share one "
            "node on the left of the center trench and columns <font name='Consolas' size='8.8'>f&ndash;j</font> share an "
            "independent node on the right. Left and right vertical power rails are electrically isolated; only the <b>left "
            "red rail (3.3 V)</b> and <b>left blue rail (GND)</b> are energized. The 38-pin ESP32 DevKit sits across rows "
            "<b>1&ndash;19</b> with its PCB antenna at row 1 (left pins in column <font name='Consolas' size='8.8'>a</font>, "
            "right pins in column <font name='Consolas' size='8.8'>j</font>, Micro-USB facing row 30)."
        )
    )

    diag_path = ROOT / "wiring-diagram.png"
    if diag_path.exists():
        img_w = usable * 0.78
        img_h = img_w * (1500.0 / 1920.0)
        img = Image(str(diag_path), width=img_w, height=img_h)
        img.hAlign = "CENTER"
        story.append(
            KeepTogether(
                [
                    img,
                    P(
                        "Figure 1: Verified top-down breadboard wiring diagram showing row/column coordinates, color-coded "
                        "signal nets, dedicated OLED header rows (f26&ndash;f29), isolated switch rows (20&ndash;25), and prohibited pins.",
                        "caption",
                    ),
                ]
            )
        )

    story.append(
        data_table(
            ["Signal Net", "Breadboard Source", "Destination &amp; Electrical Notes"],
            [
                ["<b>3.3 V Supply</b>", "b1 (ESP32 3V3, row 1)", "Left red rail. Supplies regulated 3.3 V to the OLED module."],
                ["<b>Ground (GND)</b>", "i1 and e14 (ESP32 GND)", "Left blue rail. Dual ground jumpers establish a low-impedance reference."],
                ["<b>OLED GND</b>", "f26", "Left blue rail (GND)."],
                ["<b>OLED VCC</b>", "f27", "Left red rail (<b>3.3 V only &mdash; never 5 V</b>)."],
                ["<b>OLED SCL</b>", "f28", "i3 (ESP32 GPIO 22, hardware I<super>2</super>C clock at 400 kHz)."],
                ["<b>OLED SDA</b>", "f29", "i6 (ESP32 GPIO 21, hardware I<super>2</super>C data)."],
                ["<b>Haifa Button</b>", "Switch across e20&ndash;f20", "f20 &rarr; i11 (GPIO 17, INPUT_PULLUP); e20 &rarr; left blue rail (GND)."],
                ["<b>Refresh Button</b>", "Switch across e23&ndash;f23", "f23 &rarr; i13 (GPIO 4, INPUT_PULLUP); e23 &rarr; left blue rail (GND)."],
                ["<b>Random Button</b>", "Switch across e24&ndash;f24", "f24 &rarr; i12 (GPIO 16, INPUT_PULLUP); e24 &rarr; left blue rail (GND)."],
                ["<b>Buzzer (+ / &minus;)</b>", "c28 (+) and c30 (&minus;)", "d28 &rarr; i2 (GPIO 23 PWM tone output); c30 &rarr; left blue rail (GND)."],
                ["<b>GPIO 0 (Strap)</b>", "j14", "<b>Leave empty.</b> Boot-mode strap pin sampled on reset; wiring blocks uploads."],
                ["<b>5 V USB Rail</b>", "a19 (printed V5)", "<b>Do not use.</b> Avoids over-voltaging 3.3 V peripherals."],
            ],
            [33 * mm, 42 * mm, usable - 75 * mm],
        )
    )
    story.append(Spacer(1, 3 * mm))

    warn_box = Table(
        [
            [P("CRITICAL HARDWARE SAFETY &amp; PIN ISOLATION RULES", "warn_title")],
            [
                P(
                    "1. <b>Unplug Micro-USB before moving any wire.</b> Nothing on the kit should ever feel warm; if it does, disconnect USB immediately.<br/>"
                    "2. <b>Never share rows 26&ndash;29 between buttons and the OLED.</b> Tactile switches internally tie their two same-side legs; placing a switch leg in f27 (3.3 V) or f29 (SDA) shorts power into the data line.<br/>"
                    "3. <b>Keep GPIO 0 (j14) completely unconnected</b> so CP2102 DTR/RTS auto-reset can enter the serial bootloader.",
                    "warn_body",
                )
            ],
        ],
        colWidths=[usable],
    )
    warn_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), WARN_BG),
                ("BOX", (0, 0), (-1, -1), 0.5, WARN_BORDER),
                ("LINEBEFORE", (0, 0), (0, -1), 2.5, WARN_BORDER),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (0, 0), 5),
                ("BOTTOMPADDING", (0, 0), (0, 0), 1),
                ("TOPPADDING", (0, 1), (0, 1), 1),
                ("BOTTOMPADDING", (0, 1), (0, 1), 5),
            ]
        )
    )
    story.append(KeepTogether([warn_box]))

    # 5. Firmware Architecture
    story.append(H(5, "Firmware Architecture (src/main.cpp)"))
    story.append(
        P(
            "The firmware is built on the <font name='Consolas' size='8.8'>SingleButtonKit</font> library in PlatformIO "
            "(Arduino core 2.0.17, <font name='Consolas' size='8.8'>espressif32@7.1.3</font>) and structured into five cohesive modules:"
        )
    )
    story.append(
        bullet_table(
            [
                "<b>Board Initialization (kitBegin):</b> Starts Serial at 115,200 baud, configures GPIO 23 for non-blocking tone output, initializes I<super>2</super>C on SDA = 21 / SCL = 22 at 400 kHz, auto-detects the SSD1306 at 0x3C (or 0x3D), and seeds <font name='Consolas' size='8.6'>randomSeed(esp_random())</font> from hardware entropy.",
                "<b>30 ms Edge Debouncer (EdgeButton):</b> Configures GPIO 16 and GPIO 17 with internal pull-up resistors (<font name='Consolas' size='8.6'>INPUT_PULLUP</font>). A press pulls the pin LOW; state transitions must remain stable for 30 ms before firing a single clean press event.",
                "<b>Open-Meteo HTTPS Client:</b> Associates with <font name='Consolas' size='8.6'>TechPublic</font> in station mode (<font name='Consolas' size='8.6'>WIFI_STA</font>) and queries <font name='Consolas' size='8.6'>https://api.open-meteo.com/v1/forecast</font> over TLS via <font name='Consolas' size='8.6'>WiFiClientSecure::setInsecure()</font> so no CA bundle needs to be maintained in flash.",
                "<b>Lightweight Offset Parser:</b> Uses <font name='Consolas' size='8.6'>body.lastIndexOf(\"\\\"temperature_2m\\\":\")</font> to jump past the <font name='Consolas' size='8.6'>current_units</font> block straight to the live measurement object, slicing at <font name='Consolas' size='8.6'>+17</font> characters for Celsius float and <font name='Consolas' size='8.6'>+15</font> after <font name='Consolas' size='8.6'>\"weather_code\":</font>.",
                "<b>Animated Card Renderer:</b> Draws a 14 px inverted white status bar at top, renders the procedural weather icon at x = 22, prints city and 2&times; temperature at x = 52, and animates 7 slide-in frames from x = 36 down to 0 (18 ms/frame).",
            ],
            usable,
        )
    )

    # 6. Engineering Build Notes
    story.append(H(6, "Engineering Build Log &amp; Debugging Insights"))
    story.append(
        bullet_table(
            [
                "<b>2.4 GHz Radio vs. Campus Enterprise Wi-Fi:</b> The campus <font name='Consolas' size='8.6'>TechSec</font> network operates on 5 GHz WPA2-Enterprise, whereas the ESP-WROOM-32 supports 2.4 GHz 802.11b/g/n only. Switching to the open 2.4 GHz <font name='Consolas' size='8.6'>TechPublic</font> network enabled reliable association and HTTPS fetches.",
                "<b>Off-by-One JSON Offset Bug:</b> Slicing <font name='Consolas' size='8.6'>temperature_2m</font> at offset +18 truncated the tens digit, turning 21.2 &deg;C in Haifa into 1.2 &deg;C! Counting the exact 17 characters of <font name='Consolas' size='8.6'>\"temperature_2m\":</font> restored exact readings matching Serial logs.",
                "<b>GPIO 0 Boot-Strap Contention:</b> Leaving a wire on GPIO 0 prevented automatic entry into serial download mode and caused the board to boot its previous Flappy image. Freeing j14 restored hands-free USB flashing.",
                "<b>esptool 5.4.0 vs. Bundled 4.11.0:</b> PlatformIO's default esptool 4.11.0 misread boot mode 0x13 on reset, whereas invoking <font name='Consolas' size='8.6'>esptool 5.4.0</font> directly wrote and hash-verified all four flash regions cleanly.",
                "<b>Self-Contained Variant Header:</b> Bundling <font name='Consolas' size='8.6'>include/variant/pins_arduino.h</font> via <font name='Consolas' size='8.6'>build_flags</font> fixed a missing header in the local framework package.",
            ],
            usable,
            numbered=True,
        )
    )

    # 7. Build, Flash & Live Verification
    story.append(CondPageBreak(95 * mm))
    story.append(H(7, "Build, Flashing Procedure &amp; Live Hardware Verification"))
    story.append(
        P(
            "Compile the project with PlatformIO and flash all four partitions over USB (CP2102 port "
            "<font name='Consolas' size='8.8'>COM6</font>, 460,800 baud, GPIO 0 unconnected):"
        )
    )
    story.append(
        code_block(
            "# 1. Build firmware binary\n"
            "cd SingleButtonKitBKM\n"
            '$env:PYTHONIOENCODING = "utf-8"\n'
            ".\\env\\Scripts\\pio.exe run -d my_projects\\weather_cities\n\n"
            "# 2. Flash bootloader, partition table, boot_app0, and application firmware\n"
            ".\\env\\Scripts\\python.exe -m esptool --chip esp32 --port COM6 --baud 460800 `\n"
            "    write-flash --flash-mode dio --flash-freq 40m --flash-size 4MB `\n"
            "    0x1000  my_projects\\weather_cities\\.pio\\build\\kit\\bootloader.bin `\n"
            "    0x8000  my_projects\\weather_cities\\.pio\\build\\kit\\partitions.bin `\n"
            "    0xe000  $env:USERPROFILE\\.platformio\\packages\\framework-arduinoespressif32"
            "\\tools\\partitions\\boot_app0.bin `\n"
            "    0x10000 my_projects\\weather_cities\\.pio\\build\\kit\\firmware.bin",
            usable,
        )
    )
    story.append(Spacer(1, 2 * mm))
    story.append(
        data_table(
            ["Flash Offset", "Binary Artifact", "Role"],
            [
                ["0x1000", "bootloader.bin (17.5 KB)", "Second-stage ESP32 ROM bootloader"],
                ["0x8000", "partitions.bin (3.0 KB)", "4 MB flash partition table"],
                ["0xe000", "boot_app0.bin (8.0 KB)", "Arduino OTA application partition selector"],
                ["0x10000", "firmware.bin (970.0 KB)", "Compiled ESP32 Weather Station application (commit 6af03d0)"],
            ],
            [24 * mm, 46 * mm, usable - 70 * mm],
            mono_cols=(0, 1),
        )
    )
    story.append(Spacer(1, 2.5 * mm))
    story.append(
        P(
            "<b>Live Demonstration Results (<font name='Consolas' size='8.8'>Videos/Video1.mp4</font>):</b> Pressing onboard "
            "<b>RST</b> joins <font name='Consolas' size='8.8'>TechPublic</font> and slides in <b>Haifa &mdash; 21.8 &deg;C</b> "
            "(clear sky sun icon). Pressing the middle button (<b>Refresh, GPIO 4</b>) chirps the buzzer and re-fetches "
            "<b>Haifa &mdash; 21.8 &deg;C</b>. Pressing the right button (<b>Random, GPIO 16</b>) shuffles through global "
            "cities and displays live readings for <b>Reykjavik &mdash; 1.3 &deg;C</b>, <b>Mumbai &mdash; 32.0 &deg;C</b> "
            "(partly cloudy), and <b>Honolulu &mdash; 21.0 &deg;C</b>. Finally, pressing the left button "
            "(<b>Haifa, GPIO 17</b>) returns immediately to <b>Haifa &mdash; 21.8 &deg;C</b>."
        )
    )

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    shutil.copy2(OUT, OUT_REPORT_DIR)
    print(f"Built {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
