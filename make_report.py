"""Class report for the ESP32 weather app. One-off generator."""

from reportlab.lib.colors import Color, white
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (
    CondPageBreak,
    KeepTogether,
    ListFlowable,
    ListItem,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

pdfmetrics.registerFont(TTFont("Calibri", r"C:\Windows\Fonts\calibri.ttf"))
pdfmetrics.registerFont(TTFont("Calibri-Bold", r"C:\Windows\Fonts\calibrib.ttf"))
pdfmetrics.registerFont(TTFont("Calibri-Italic", r"C:\Windows\Fonts\calibrii.ttf"))
pdfmetrics.registerFont(TTFont("Georgia", r"C:\Windows\Fonts\georgia.ttf"))
pdfmetrics.registerFont(TTFont("Georgia-Bold", r"C:\Windows\Fonts\georgiab.ttf"))
pdfmetrics.registerFont(TTFont("Consolas", r"C:\Windows\Fonts\consola.ttf"))
pdfmetrics.registerFont(TTFont("Calibri-BoldItalic", r"C:\Windows\Fonts\calibriz.ttf"))
registerFontFamily(
    "Calibri",
    normal="Calibri",
    bold="Calibri-Bold",
    italic="Calibri-Italic",
    boldItalic="Calibri-BoldItalic",
)

INK = Color(0.11, 0.10, 0.09)
MUTED = Color(0.33, 0.31, 0.29)
RULE = Color(0.82, 0.80, 0.77)
NAVY = Color(0.12, 0.22, 0.36)
BAND = Color(0.95, 0.94, 0.92)
CODE_BG = Color(0.96, 0.95, 0.93)
ROW = Color(0.98, 0.97, 0.96)

OUT = r"C:\Users\saura\Downloads\Hackathon\ESP32_Weather_App_Report.pdf"


def S(name, **kw):
    base = dict(
        fontName="Calibri",
        fontSize=10.5,
        leading=14,
        textColor=INK,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    )
    base.update(kw)
    return ParagraphStyle(name, **base)


styles = {
    "kicker": S("kicker", fontName="Calibri-Bold", fontSize=9, leading=12, textColor=NAVY, alignment=TA_LEFT, spaceAfter=2, tracking=0.4),
    "title": S("title", fontName="Georgia-Bold", fontSize=20, leading=24, alignment=TA_LEFT, spaceAfter=2, textColor=INK),
    "sub": S("sub", fontName="Calibri", fontSize=11, leading=14, textColor=MUTED, alignment=TA_LEFT, spaceAfter=2),
    "meta": S("meta", fontName="Calibri", fontSize=10, leading=13, textColor=MUTED, alignment=TA_LEFT, spaceAfter=8),
    "h": S("h", fontName="Georgia-Bold", fontSize=13, leading=16, textColor=NAVY, alignment=TA_LEFT, spaceBefore=11, spaceAfter=4),
    "body": S("body"),
    "bullet": S("bullet", leftIndent=14, firstLineIndent=-12, spaceAfter=3, alignment=TA_LEFT),
    "cell": S("cell", fontSize=8.5, leading=11, alignment=TA_LEFT, spaceAfter=0),
    "cellh": S("cellh", fontName="Calibri-Bold", fontSize=8.5, leading=11, textColor=white, alignment=TA_LEFT, spaceAfter=0),
    "note": S("note", fontSize=9.5, leading=12.5, textColor=INK),
    "caption": S("caption", fontName="Calibri-Italic", fontSize=8.5, leading=11, textColor=MUTED, alignment=TA_LEFT, spaceBefore=1, spaceAfter=8),
    "code": ParagraphStyle(
        "code",
        fontName="Consolas",
        fontSize=8,
        leading=10.5,
        textColor=INK,
        alignment=TA_LEFT,
    ),
}


def P(text, style="body"):
    return Paragraph(text, styles[style])


def h(text):
    return Paragraph(text, styles["h"])


def bullets(items):
    return [Paragraph("\u2022\u00a0\u00a0" + item, styles["bullet"]) for item in items]


def numbered(items):
    flow = []
    for item in items:
        flow.append(ListItem(Paragraph(item, styles["bullet"]), leftIndent=16, bulletColor=NAVY))
    return ListFlowable(
        flow,
        bulletType="1",
        start="1",
        leftIndent=18,
        bulletFontName="Calibri",
        bulletFontSize=10,
        spaceBefore=0,
        spaceAfter=4,
    )


def table(headers, rows, widths):
    data = [[P(h, "cellh") for h in headers]]
    for row in rows:
        data.append([P(c, "cell") for c in row])
    t = Table(data, colWidths=widths, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("FONTNAME", (0, 0), (-1, 0), "Calibri-Bold"),
        ("BACKGROUND", (0, 1), (-1, -1), white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, 0), 0, NAVY),
        ("LINEBELOW", (0, 1), (-1, -2), 0.3, RULE),
        ("LINEBELOW", (0, -1), (-1, -1), 0.6, NAVY),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style_cmds.append(("BACKGROUND", (0, i), (-1, i), ROW))
    t.setStyle(TableStyle(style_cmds))
    return t


def code_block(text):
    pre = Preformatted(text, styles["code"])
    wrap = Table([[pre]], colWidths=[170 * mm])
    wrap.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("BOX", (0, 0), (-1, -1), 0.4, RULE),
            ]
        )
    )
    return wrap


def header_footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 10 * mm, w, 10 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Calibri", 8.5)
    canvas.drawString(18 * mm, h - 6.4 * mm, "ESP32 Weather App")
    canvas.drawRightString(w - 18 * mm, h - 6.4 * mm, "Technion  ·  AI class")
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, w, 8 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Calibri", 8.5)
    canvas.drawString(18 * mm, 3.1 * mm, "Sranya  ·  30 November 2026")
    canvas.drawRightString(w - 18 * mm, 3.1 * mm, str(doc.page))
    canvas.restoreState()


def build():
    doc = SimpleDocTemplate(
        OUT,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=14 * mm,
        title="ESP32 Weather App",
        author="Sranya",
        subject="Technion AI class project report",
    )
    usable = A4[0] - 36 * mm
    story = []

    story.append(Spacer(1, 2 * mm))
    story.append(P("PROJECT REPORT", "kicker"))
    story.append(P("ESP32 Weather App", "title"))
    story.append(P("A weather display for the Single Button Kit, submitted for the Technion AI class.", "sub"))
    story.append(P("Sranya  ·  Assignment: build an ESP32 weather app  ·  30 November 2026", "meta"))

    story.append(h("1.  Summary"))
    story.append(P(
        "The board is an ESP32 DevKit with a 0.96 inch OLED. On startup it joins the open Wi-Fi network TechPublic, asks Open-Meteo for the weather in Haifa, and shows the city name, a weather icon, and the temperature. Three buttons refresh the city on screen, jump to a random city, or return to Haifa. This is the first working version of the software, saved as git commit 6af03d0."
    ))

    story.append(h("2.  What the app does"))
    story.append(P(
        "Haifa is the default (32.7940 N, 34.9896 E). The request uses Open-Meteo with no API key and reads two fields: temperature_2m and weather_code. Eighteen cities are built in. A button press shows its name on the screen, beeps, and slides the new reading in from the right."
    ))
    story.append(table(
        ["Button", "Pin", "What it does"],
        [
            ["Refresh", "GPIO 4", "Fetches the city already on screen again."],
            ["Random", "GPIO 16", "Shuffles city names, then loads a different city."],
            ["Haifa", "GPIO 17", "Returns to Haifa, the original default."],
        ],
        [32 * mm, 28 * mm, usable - 60 * mm],
    ))
    story.append(P("The kit button on GPIO 4 is the one confirmed on the breadboard. Random and Haifa work once GPIO 16 and GPIO 17 are wired the same way.", "caption"))
    story.append(P("The icon follows the weather code from the API:"))
    story.append(table(
        ["Code", "Icon"],
        [
            ["0", "Filled sun with eight rays."],
            ["1 to 3", "Sun behind a cloud."],
            ["45 and 48", "Three fog bars."],
            ["71 to 77", "Cloud with snowflakes."],
            ["95 and above", "Cloud with a lightning bolt."],
            ["51 and above, other than those", "Cloud with raindrops."],
            ["Anything else", "A solid cloud."],
        ],
        [52 * mm, usable - 52 * mm],
    ))
    story.append(Spacer(1, 2 * mm))
    story.append(P(
        "If Wi-Fi does not join within 20 seconds the screen shows No WiFi. If the request fails it shows API error. The city name stays on screen either way."
    ))

    story.append(h("3.  Steps"))
    story.append(numbered([
        "The parts were identified from the kit photos: an ESP-WROOM-32 DevKit, a JMDO.96D-1 OLED (SSD1306, 128 by 64, I2C), tactile buttons, a buzzer, jumpers, and a 30-row breadboard.",
        "The Single Button Kit (avisalmon/SingleButtonKitBKM) was cloned and used as the base, so the screen, the kit button, and the buzzer share one library and one pinout.",
        "Python 3.11, PlatformIO, and the Silicon Labs CP210x driver were installed. The board then appeared as COM6.",
        "The kit’s Flappy image was flashed first. That proved the OLED and the GPIO 4 button before any weather code was written.",
        "The screen was wired at 3.3 V and a sketch was written that loads Haifa from Open-Meteo.",
        "The campus network TechSec could not be used: the laptop sees it only as 5 GHz enterprise Wi-Fi, and this ESP32 radio is 2.4 GHz only. The board uses the open network TechPublic instead.",
        "A parser off-by-one showed 1.2 °C when the API said 21.2 °C. The offset was corrected and the serial line then matched the API.",
        "Two more buttons, the slide-in transition, and the filled icons were added. That firmware is what is on the board.",
    ]))

    story.append(h("4.  Layout and wiring"))
    story.append(P(
        "The breadboard has columns a–e on the left of the center gap and f–j on the right. Holes in one row on the same side are connected. The two sides of a row are not. Power rails on the left are separate from the rails on the right. Hole names below are column plus row, so i3 is column i, row 3. The ESP32 sits with its antenna at row 1. Its left header is toward column a and its right header is in column j."
    ))
    story.append(table(
        ["Signal", "From", "To"],
        [
            ["3.3 V", "b1, same node as the 3V3 pin", "Left red rail"],
            ["Ground", "i1 and e14", "Left blue rail"],
            ["OLED ground", "f26", "Blue rail"],
            ["OLED power", "f27", "Red rail. 3.3 V only."],
            ["OLED clock, SCL", "f28", "i3, GPIO 22"],
            ["OLED data, SDA", "f29", "i6, GPIO 21"],
            ["Refresh", "Button across e23 and f23", "f23 to i13 (GPIO 4). e23 to the blue rail."],
            ["Random", "Button on a free row, e24 and f24", "f24 to i12 (GPIO 16). e24 to the blue rail."],
            ["Haifa", "Button across e20 and f20", "f20 to i11 (GPIO 17). e20 to the blue rail."],
            ["Buzzer, optional", "Leg marked +", "i2, GPIO 23. Other leg to the blue rail."],
            ["GPIO 0", "j14", "Leave empty. No ground and no power."],
            ["5 V", "Left header, row 19", "Do not use."],
        ],
        [34 * mm, 58 * mm, usable - 92 * mm],
    ))
    story.append(P("Screen pins, on the module, are GND, VCC, SCL, SDA. The library uses I2C address 0x3C and also tries 0x3D.", "caption"))
    story.append(P(
        "A tactile switch ties the two legs on each side, and bridges the center gap when it is pressed. The OLED already uses f27 (3.3 V) and f29 (SDA). A button in either of those holes shorts power into the data line. GPIO 0 is a boot strap pin. A wire on it blocks ordinary uploads and can leave the previous program running."
    ))
    story.append(P("Unplug USB before moving any wire. Nothing on the board should get warm. If it does, unplug and look for 3.3 V or 5 V tied straight to ground."))

    story.append(h("5.  The program"))
    story.append(P(
        "The project lives at SingleButtonKitBKM/my_projects/weather_cities. Its platformio.ini extends the kit settings and adds the local pin header the framework package was missing. All of the app is in src/main.cpp."
    ))
    story.append(bullets([
        "<b>Cities.</b> A fixed table of name, latitude, and longitude. Index 0 is Haifa.",
        "<b>Buttons.</b> GPIO 4 is the kit button. GPIO 16 and GPIO 17 use a small edge detector: input pull-up, 30 ms debounce, one event per press. A press reads LOW.",
        "<b>Network.</b> WiFi.begin with the name TechPublic and no password. The HTTPS client is set to skip certificate checks, because this sketch stores no CA list.",
        "<b>Reading the answer.</b> The body is plain text. temperature_2m is taken 17 characters after its key, and weather_code 15 characters after its key. Those counts include the quotes and the colon.",
        "<b>Screen.</b> A white bar names the last action. The icon sits on the left, around x = 22. The city name and the temperature start at x = 52. The card slides in from x = 36.",
        "<b>Icons.</b> Drawn with filled circles, rounded bars, teardrops, and two triangles for the bolt. The panel is one bit per pixel, so the symbols are solid white on black.",
    ]))
    story.append(P(
        "A successful fetch prints one serial line, for example Haifa 21.2 C code 0. Code 0 is clear sky. That reading was checked against Open-Meteo on 30 November 2026."
    ))

    story.append(h("6.  Tools"))
    story.append(table(
        ["Tool", "Role"],
        [
            ["Single Button Kit", "Pinout, kitBegin(), the OLED, the GPIO 4 button, and beep()."],
            ["PlatformIO 6.2.0, espressif32 7.1.3", "Build. Arduino core 2.0.17, board esp32dev."],
            ["Adafruit SSD1306 2.5.17 and Adafruit GFX 1.12.6", "The display."],
            ["esptool 5.4.0", "The upload that actually worked. See the appendix."],
            ["CP210x Universal Windows Driver", "USB serial. The chip is a CP2102, port COM6."],
            ["Open-Meteo", "Weather, no key. Current temperature and weather code only."],
            ["Python 3.11 venv (folder env)", "PlatformIO and esptool. The kit forbids a folder named .venv."],
        ],
        [62 * mm, usable - 62 * mm],
    ))
    story.append(Spacer(1, 3 * mm))

    story.append(h("7.  Notes from the build"))
    story.append(bullets([
        "<b>The campus network is the wrong radio.</b> TechSec is 5 GHz and enterprise. The ESP-WROOM-32 joins 2.4 GHz networks only, so an open 2.4 GHz network was required. TechPublic worked, including the HTTPS fetch.",
        "<b>One skipped character changed the temperature.</b> Reading temperature_2m at offset 18 dropped the tens digit, so 21.2 °C appeared as 1.2 °C. Offset 17 is the start of the number.",
        "<b>GPIO 0 has to stay empty.</b> Holding BOOT after the program is already running does not enter download mode. The pin is sampled at reset. With a wire on GPIO 0 the board kept booting Flappy. Once the wire was removed, auto-reset worked.",
        "<b>The uploader that ships with PlatformIO misread the boot mode.</b> Its esptool 4.11.0 reported boot mode 0x13. The venv’s esptool 5.4.0, with the normal reset, wrote the flash.",
        "<b>The framework package was missing pins_arduino.h.</b> The header from Arduino-ESP32 2.0.17 was placed in the framework’s ESP32 variant folder. The project also keeps a copy under include/variant.",
        "<b>This screen cannot be colored in software.</b> The SSD1306 stores one bit per pixel. Yellow or blue, if the glass has them, are fixed in the panel.",
    ]))

    story.append(CondPageBreak(70 * mm))
    story.append(h("8.  User manual"))
    story.append(P("Plug the ESP32 into USB. The screen is blank for a few seconds while the board joins TechPublic and asks for Haifa. Then the top bar says Haifa and the icon and temperature slide in."))
    story.append(table(
        ["You want", "Press", "What you should see"],
        [
            ["A new reading for this city", "Refresh, GPIO 4", "The bar says Refresh, then the same city returns with a new temperature."],
            ["Some other city", "Random, GPIO 16", "City names cycle quickly, then one city, its icon, and its temperature."],
            ["Back to the start", "Haifa, GPIO 17", "The bar says Haifa, then Haifa’s icon and temperature."],
        ],
        [40 * mm, 36 * mm, usable - 76 * mm],
    ))
    story.append(Spacer(1, 2 * mm))
    story.append(bullets([
        "The temperature is Celsius, one decimal place, from Open-Meteo at the moment of the press. It does not update by itself.",
        "No WiFi means TechPublic was not found in 20 seconds. Move closer to that network and press Refresh.",
        "API error means the board was online but the weather request failed. Press Refresh.",
        "A short beep marks each press. If there is no beep, the buzzer wire is off GPIO 23, and the screen is still the thing to trust.",
        "Unplug USB before changing a wire. Do not put a wire on GPIO 0, and do not power the screen from 5 V.",
        "The two onboard buttons are not the app buttons. The one to the right of the USB socket is BOOT. The one to the left is reset. Leave both alone during normal use.",
    ]))

    story.append(CondPageBreak(90 * mm))
    story.append(h("Appendix.  How to program the board"))
    story.append(P(
        "Work from SingleButtonKitBKM, with the virtual environment in env. Set PYTHONIOENCODING to utf-8 in PowerShell so the tools print cleanly. The sketch is my_projects/weather_cities. Do not commit include/secrets.h; the open network name already lives in src/main.cpp."
    ))
    story.append(P("Build:", "note"))
    story.append(code_block(
        "cd SingleButtonKitBKM\n"
        "$env:PYTHONIOENCODING = \"utf-8\"\n"
        ".\\env\\Scripts\\pio.exe run -d my_projects\\weather_cities"
    ))
    story.append(Spacer(1, 2 * mm))
    story.append(P(
        "Upload with the venv’s esptool, not pio run -t upload. GPIO 0 must be empty so the automatic reset can enter the bootloader. On this laptop the port is COM6. Run the command from my_projects/weather_cities, after the build. The four files and addresses are:"
    ))
    story.append(table(
        ["Address", "File"],
        [
            ["0x1000", "my_projects/weather_cities/.pio/build/kit/bootloader.bin"],
            ["0x8000", "my_projects/weather_cities/.pio/build/kit/partitions.bin"],
            ["0xe000", "boot_app0.bin, in the Arduino-ESP32 package under tools/partitions"],
            ["0x10000", "my_projects/weather_cities/.pio/build/kit/firmware.bin"],
        ],
        [24 * mm, usable - 24 * mm],
    ))
    story.append(Spacer(1, 2 * mm))
    story.append(code_block(
        ".\\env\\Scripts\\python.exe -m esptool `\n"
        "    --chip esp32 --port COM6 --baud 460800 `\n"
        "    write-flash --flash-mode dio `\n"
        "    --flash-freq 40m --flash-size 4MB `\n"
        "    0x1000  .pio\\build\\kit\\bootloader.bin `\n"
        "    0x8000  .pio\\build\\kit\\partitions.bin `\n"
        "    0xe000  $env:USERPROFILE\\.platformio\\packages\\`\n"
        "            framework-arduinoespressif32\\tools\\`\n"
        "            partitions\\boot_app0.bin `\n"
        "    0x10000 .pio\\build\\kit\\firmware.bin"
    ))
    story.append(Spacer(1, 2 * mm))
    story.append(P(
        "esptool should print Connecting...., write each image, verify the hash, and reset the chip. Open a serial monitor at 115200 baud. A good boot prints a line like Haifa 21.2 C code 0, with today’s temperature. If the upload says the wrong boot mode, check that nothing is plugged into GPIO 0 and run the same command again. There is no need to hold BOOT when that pin is free."
    ))
    story.append(P(
        "The source of this version is the git repository in my_projects/weather_cities, commit 6af03d0, message “First working version of our weather software.”"
    ))

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
