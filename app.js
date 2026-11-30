/* ==========================================================================
   ESP32 Wi-Fi Weather Station — Interactive Hardware Console, Bilingual
   (English / Hebrew) Content Engine, Video Sync & Firmware Inspector
   Technion Course 00360714 — Selected Topics: Generative AI Tools (Winter)
   Authors: Saurav Ramachandra Rao, Liza Zaritsky, Gal Goldstein
   ========================================================================== */

(() => {
  "use strict";

  // --- 1. Exact 18 Cities from src/main.cpp --------------------------------
  const CITIES = [
    { name: "Haifa", lat: 32.7940, lon: 34.9896, fallbackTemp: 21.8, fallbackCode: 0 },
    { name: "Reykjavik", lat: 64.1466, lon: -21.9426, fallbackTemp: 1.3, fallbackCode: 0 },
    { name: "London", lat: 51.5072, lon: -0.1276, fallbackTemp: 9.4, fallbackCode: 3 },
    { name: "Paris", lat: 48.8566, lon: 2.3522, fallbackTemp: 11.2, fallbackCode: 2 },
    { name: "Cairo", lat: 30.0444, lon: 31.2357, fallbackTemp: 24.5, fallbackCode: 0 },
    { name: "Nairobi", lat: -1.2921, lon: 36.8219, fallbackTemp: 22.1, fallbackCode: 2 },
    { name: "Mumbai", lat: 19.0760, lon: 72.8777, fallbackTemp: 32.0, fallbackCode: 1 },
    { name: "Singapore", lat: 1.3521, lon: 103.8198, fallbackTemp: 29.6, fallbackCode: 61 },
    { name: "Tokyo", lat: 35.6762, lon: 139.6503, fallbackTemp: 14.3, fallbackCode: 1 },
    { name: "Sydney", lat: -33.8688, lon: 151.2093, fallbackTemp: 23.7, fallbackCode: 0 },
    { name: "Honolulu", lat: 21.3069, lon: -157.8583, fallbackTemp: 21.0, fallbackCode: 2 },
    { name: "New York", lat: 40.7128, lon: -74.0060, fallbackTemp: 7.8, fallbackCode: 3 },
    { name: "Mexico City", lat: 19.4326, lon: -99.1332, fallbackTemp: 19.4, fallbackCode: 1 },
    { name: "Rio", lat: -22.9068, lon: -43.1729, fallbackTemp: 27.9, fallbackCode: 2 },
    { name: "Cape Town", lat: -33.9249, lon: 18.4241, fallbackTemp: 20.5, fallbackCode: 0 },
    { name: "Dubai", lat: 25.2048, lon: 55.2708, fallbackTemp: 28.4, fallbackCode: 0 },
    { name: "Berlin", lat: 52.5200, lon: 13.4050, fallbackTemp: 6.2, fallbackCode: 45 },
    { name: "Vancouver", lat: 49.2827, lon: -123.1207, fallbackTemp: 8.5, fallbackCode: 61 }
  ];

  // --- 2. Bilingual Dictionary (English LTR & Hebrew RTL) ------------------
  const I18N = {
    en: {
      pageTitle: "ESP32 Wi-Fi Weather Station — Technion 00360714",
      brandTitle: "ESP32 Wi-Fi Weather Station",
      brandCourse: "Technion — Selected Topics: Generative AI Tools (00360714)",
      navVideo: "Live Demo",
      navComponents: "Components",
      navWiring: "Wiring",
      navFirmware: "Firmware",
      navNotes: "Build Log",

      courseCodePill: "Technion — Course 00360714 (Winter)",
      courseSubtitle: "Selected Topics: Generative AI Tools | נושאים נבחרים: כלי AI גנרטיביים - חורף",
      heroTitle: "ESP32 Wi-Fi Weather Station",
      heroLead: "A standalone breadboard meteorological instrument built around a 38-pin ESP-WROOM-32, a 0.96-inch SSD1306 OLED display, three momentary switches, and an acoustic buzzer. Over campus Wi-Fi and the Open-Meteo HTTPS API, it renders live temperatures and procedural 1-bit weather icons for 18 global cities.",
      ctaVideo: "Watch Hardware Demo",
      ctaFirmware: "Download Firmware & Code",
      ctaReport: "Technical Report (PDF)",
      authorsHeading: "Project Authors",
      simCaption: "Pixel-accurate 128×64 SSD1306 replica executing the exact C++ icon geometry and fetching live Open-Meteo readings. Press Haifa, Refresh, or Random.",

      videoTitle: "Final Hardware Demonstration",
      videoSubtitle: "Recorded live on the Technion campus over the open 2.4 GHz TechPublic wireless network. Unmute the player to hear the spoken walkthrough and the 1400 Hz buzzer confirmation chirps on each button press.",
      videoMetaLeft: "Videos/Video1.mp4 · 1280×720 · 30 fps · Stereo AAC",
      videoMetaRight: "Wi-Fi: TechPublic (2.4 GHz) · Open-Meteo HTTPS",
      chaptersTitle: "Timestamped Sequence",
      chaptersHint: "Click any step to seek directly to that test on the breadboard:",
      chap1: "Hardware RST press — joins TechPublic and slides in Haifa (21.8 °C)",
      chap2: "Middle button (GPIO 4 · Refresh) — 1400 Hz chirp and live Haifa re-fetch",
      chap3: "Right button (GPIO 16 · Random) — 10-city shuffle lands on Reykjavik (1.3 °C)",
      chap4: "Right button (GPIO 16 · Random) — shuffles and fetches Mumbai (32.0 °C)",
      chap5: "Right button (GPIO 16 · Random) — shuffles and fetches Honolulu (21.0 °C)",
      chap6: "Left button (GPIO 17 · Haifa) — returns home immediately to Haifa (21.8 °C)",
      snapHaifa: "Boot / Home: Haifa",
      snapReyk: "Random #1: Reykjavik",
      snapMumbai: "Random #2: Mumbai",
      snapHonolulu: "Random #3: Honolulu",

      bomTitle: "Hardware Components Used",
      bomSubtitle: "Every module in the kit was photographed, checked for voltage tolerance and pin polarity, and verified individually on the breadboard prior to full assembly.",
      bomColPart: "Component",
      bomColSpec: "Model & Electrical Specs",
      bomColRole: "Role in Weather Station",
      bom1Part: "ESP32 DevKit Board",
      bom1Spec: "ESP-WROOM-32 (38-pin, CP2102 USB-UART)",
      bom1Role: "Dual-core 240 MHz MCU with 2.4 GHz 802.11b/g/n Wi-Fi, 4 MB flash, hardware RNG, and 3.3 V AMS1117 regulator.",
      bom2Part: "0.96\" OLED Display",
      bom2Spec: "JMD0.96D-1 (SSD1306, 128×64 px, I²C 0x3C)",
      bom2Role: "4-pin monochrome 1-bit display (GND, VCC, SCL, SDA) powered strictly at 3.3 V over 400 kHz hardware I²C.",
      bom3Part: "Tactile Push-Buttons (×3)",
      bom3Spec: "6×6 mm 4-pin momentary SPST switches",
      bom3Role: "Straddle the breadboard center trench on rows 20–25 to pull GPIO 17 (Haifa), GPIO 4 (Refresh), and GPIO 16 (Random) LOW.",
      bom4Part: "Sound Buzzer",
      bom4Spec: "TMB12A03 (2-pin, positive lead marked +)",
      bom4Role: "Driven by a non-blocking 1400 Hz, 30 ms PWM tone on GPIO 23 to confirm each button press.",
      bom5Part: "Solderless Breadboard",
      bom5Spec: "400 tie-points, 30 rows (columns a–e / f–j)",
      bom5Role: "Seats the 38-pin ESP32 across rows 1–19, switches on rows 20–25, OLED header on f26–f29, and left 3.3 V / GND rails.",
      bom6Part: "DuPont Jumpers & USB Cable",
      bom6Spec: "M-M / M-F jumper wires + data Micro-USB",
      bom6Role: "Routes power, I²C, and GPIO nets without soldering; links CP2102 UART to the host PC at 460,800 baud (COM6).",

      ph2Title: "ESP-WROOM-32 (Top Pinout)",
      ph2Desc: "38-pin silkscreen showing 3V3, GND, GPIO 4/16/17/21/22/23, CP2102 UART, and RST/BOOT buttons.",
      ph1Title: "ESP32 DevKit (Bottom Headers)",
      ph1Desc: "Dual 19-pin 2.54 mm male headers that seat into columns a and j across breadboard rows 1–19.",
      ph7Title: "JMD0.96D-1 OLED (Front Panel)",
      ph7Desc: "128×64 monochrome panel with top 4-pin header: GND, VCC (3.3 V), SCL, SDA.",
      ph6Title: "OLED Module (Back PCB)",
      ph6Desc: "I²C address strapping pads (0x7A/0x7B 8-bit = 0x3D/0x3C 7-bit) and NFP1315/SSD1306 ribbon.",
      ph3Title: "TMB12A03 Sound Buzzer",
      ph3Desc: "2-pin acoustic transducer with molded (+) polarity mark and longer anode lead for GPIO 23.",
      ph4Title: "Three 6×6 mm Tactile Switches",
      ph4Desc: "Four-leg momentary switches used for Haifa (GPIO 17), Refresh (GPIO 4), and Random (GPIO 16).",
      ph5Title: "DuPont Jumper Leads",
      ph5Desc: "Male-to-male and male-to-female jumpers for breadboard routing and off-board OLED placement.",
      ph9Title: "30-Row Solderless Breadboard",
      ph9Desc: "Split a–e and f–j tie-point strips across the center trench with independent left/right power rails.",

      wiringTitle: "ESP32 Connections & Breadboard Wiring",
      wiringSubtitle: "The 38-pin ESP32 straddles the center trench across rows 1–19 (antenna at row 1, USB facing row 30). Only the left power rails (red = 3.3 V, blue = GND) are energized.",
      diagramNote: "Click the diagram to inspect full-resolution coordinates, or open the vector SVG directly.",
      diagramSvgLink: "Open Vector SVG",
      filterAll: "All Connections (12)",
      filterPower: "Power & Ground",
      filterOled: "OLED (I²C)",
      filterButtons: "3 Buttons",
      filterBuzzer: "Buzzer",
      filterGuard: "Do Not Wire",
      wColNet: "Signal Net",
      wColFrom: "Breadboard Source",
      wColTo: "ESP32 Pin / Destination",
      wColNotes: "Electrical Role & Notes",
      safetyTitle: "Hardware Protection & Boot-Strap Rules",
      safety1: "Unplug Micro-USB before moving any jumper wire. If any chip feels warm, disconnect power immediately and check for a 3.3 V-to-GND short.",
      safety2: "Power the OLED strictly from 3.3 V (left red rail) — never wire the 5 V pin (a19).",
      safety3: "Keep tactile buttons on rows 20–25 clear of OLED rows f26–f29. A switch permanently ties its two same-side legs; sharing f27 (3.3 V) or f29 (SDA) shorts power into the data line.",
      safety4: "Leave GPIO 0 (j14) completely unconnected. GPIO 0 is sampled on reset to choose flash download mode; a wire on it blocks uploads.",

      fwTitle: "Firmware & End-to-End Flashing Guide",
      fwSubtitle: "Written in C++ for Arduino-ESP32 with PlatformIO (commit 6af03d0). Download individual source files, grab the standalone PlatformIO project archive, or flash the compiled binary directly onto an ESP32.",
      dlMainTitle: "main.cpp",
      dlMainDesc: "Complete 337-line ESP32 weather firmware source code.",
      dlBinTitle: "firmware.bin",
      dlBinDesc: "Compiled application binary ready to flash at 0x10000.",
      dlZipTitle: "weather_cities_project.zip",
      dlZipDesc: "Standalone PlatformIO project bundling SingleButtonKit.",
      dlPdfTitle: "ESP32_Weather_App_Report.pdf",
      dlPdfDesc: "Formatted 5-page Technion engineering report with diagrams.",

      arch1Title: "Debounced 3-Button Input",
      arch1Body: "GPIO 4 uses SingleButtonKit::button; GPIO 16 and GPIO 17 run a non-blocking EdgeButton state machine with INPUT_PULLUP and a 30 ms debounce window.",
      arch2Title: "Keyless Open-Meteo HTTPS",
      arch2Body: "Associates with TechPublic (2.4 GHz) and queries api.open-meteo.com over TLS for temperature_2m and weather_code, parsing exact key offsets (+17 and +15 chars) with zero heap churn.",
      arch3Title: "1-Bit Vector Icons & Slide UI",
      arch3Body: "Maps WMO codes (0 clear sun, 1–3 cloudy, 45/48 fog, 51+ rain, 71–77 snow, 95+ storm) into crisp Adafruit GFX primitives that slide in from x = 36 to 0.",
      copyBtn: "Copy code",
      copiedBtn: "Copied!",

      notesTitle: "Engineering Build Log & Debugging Lessons",
      notesSubtitle: "Key hardware and embedded software issues diagnosed and solved while bringing up the prototype on campus.",
      note1Title: "1. Campus Wi-Fi Radio Band (2.4 GHz vs. 5 GHz)",
      note1Body: "Technion's encrypted TechSec network appeared only on 5 GHz WPA2-Enterprise in the lab, whereas ESP-WROOM-32 supports 2.4 GHz 802.11b/g/n only. Switching to the open 2.4 GHz TechPublic SSID solved connectivity and TLS routing.",
      note2Title: "2. Off-by-One Offset Turned 21.2 °C into 1.2 °C",
      note2Body: "Reading temperature_2m at character offset +18 after its JSON key skipped the tens digit, displaying 1.2 °C when Haifa was 21.2 °C. Measuring the exact 17-character key literal (\"temperature_2m\":) aligned Serial and OLED output with the API.",
      note3Title: "3. GPIO 0 Boot-Strap Contention",
      note3Body: "An early jumper on GPIO 0 prevented the CP2102 DTR/RTS auto-reset circuit from entering UART download mode, leaving the board booting its factory Flappy demo. Leaving j14 empty restored hands-free USB uploads.",
      note4Title: "4. esptool 5.4.0 vs. Bundled Uploader",
      note4Body: "PlatformIO's bundled esptool 4.11.0 intermittently misread boot mode 0x13 on reset. Invoking esptool 5.4.0 directly from the Python 3.11 env flashed all four partitions cleanly at 460,800 baud with SHA-256 verification.",

      footerCourse: "Technion Course 00360714 — Selected Topics: Generative AI Tools (Winter) | נושאים נבחרים: כלי AI גנרטיביים - חורף",
      footerAuthors: "Saurav Ramachandra Rao (saurav.rao@campus.technion.ac.il) · Liza Zaritsky (liza@campus.technion.ac.il) · Gal Goldstein (g-gal@campus.technion.ac.il)",
      closeModal: "Close"
    },

    he: {
      pageTitle: "תחנת מזג אוויר אלחוטית ESP32 — טכניון 00360714",
      brandTitle: "תחנת מזג אוויר ESP32",
      brandCourse: "הטכניון — נושאים נבחרים: כלי AI גנרטיביים - חורף - 00360714",
      navVideo: "הדגמה חיה",
      navComponents: "רכיבים",
      navWiring: "חיווט",
      navFirmware: "קושחה וקוד",
      navNotes: "יומן הנדסי",

      courseCodePill: "הטכניון — קורס 00360714 (סמסטר חורף)",
      courseSubtitle: "נושאים נבחרים: כלי AI גנרטיביים - חורף | Selected Topics: Generative AI Tools",
      heroTitle: "תחנת מזג אוויר אלחוטית מבוססת ESP32",
      heroLead: "מכשיר מדידה מטאורולוגי עצמאי על מטריצה (Breadboard) המבוסס על בקר ESP-WROOM-32 בעל 38 פינים, צג OLED בגודל 0.96 אינץ' (SSD1306), שלושה לחצנים טקטיליים וזמזם אקוסטי. המערכת מתחברת לרשת ה-Wi-Fi בקמפוס, מתשאלת את שירות Open-Meteo בזמן אמת ומציגה טמפרטורות ואייקונים וקטוריים עבור 18 ערים בעולם.",
      ctaVideo: "צפייה בהדגמת החומרה",
      ctaFirmware: "הורדת קושחה וקוד מקור",
      ctaReport: "דו\"ח טכני מלא (PDF)",
      authorsHeading: "מגישי הפרויקט",
      simCaption: "סימולטור נאמן למקור ברזולוציית 128×64 פיקסלים המריץ את פונקציות הציור המדויקות מהקושחה ומושך נתוני אמת מ-Open-Meteo. לחצו על Haifa,‏ Refresh או Random.",

      videoTitle: "תוצאה סופית — הדגמת חומרה חיה",
      videoSubtitle: "צולם בקמפוס הטכניון בחיבור לרשת האלחוטית הפתוחה TechPublic בתדר 2.4GHz. הפעילו שמע בנגן להאזנה להסבר הקולי ולצפצופי הזמזם בתדר 1400Hz בכל לחיצה.",
      videoMetaLeft: "Videos/Video1.mp4 · 1280×720 · 30fps · שמע סטריאו",
      videoMetaRight: "Wi-Fi: TechPublic (2.4GHz) · Open-Meteo HTTPS",
      chaptersTitle: "ניווט לפי נקודות זמן בסרטון",
      chaptersHint: "לחצו על כל שלב לדילוג ישיר לבדיקת החומרה המתאימה בווידאו:",
      chap1: "לחיצה על RST בבקר — התחברות ל-TechPublic והחלקת כרטיס חיפה (21.8°C)",
      chap2: "לחצן אמצעי (GPIO 4 · Refresh) — צפצוף 1400Hz ורענון קריאה חיה לחיפה",
      chap3: "לחצן ימני (GPIO 16 · Random) — הגרלת 10 ערים ועצירה ברייקיאוויק (1.3°C)",
      chap4: "לחצן ימני (GPIO 16 · Random) — הגרלה נוספת והצגת מומבאי (32.0°C)",
      chap5: "לחצן ימני (GPIO 16 · Random) — הגרלה נוספת והצגת הונולולו (21.0°C)",
      chap6: "לחצן שמאלי (GPIO 17 · Haifa) — חזרה מיידית לעיר הבית חיפה (21.8°C)",
      snapHaifa: "אתחול / בית: חיפה",
      snapReyk: "הגרלה 1: רייקיאוויק",
      snapMumbai: "הגרלה 2: מומבאי",
      snapHonolulu: "הגרלה 3: הונולולו",

      bomTitle: "רכיבי החומרה בפרויקט",
      bomSubtitle: "כל רכיב בערכה צולם, נבדק להתאמת מתחים וקוטביות פינים, ואומת בנפרד על המטריצה לפני ההרכבה המלאה.",
      bomColPart: "רכיב",
      bomColSpec: "דגם ומפרט חשמלי",
      bomColRole: "תפקיד במערכת",
      bom1Part: "לוח פיתוח ESP32",
      bom1Spec: "ESP-WROOM-32 (38 פינים, CP2102 USB-UART)",
      bom1Role: "מיקרו-בקר דו-ליבתי ב-240MHz עם רדיו Wi-Fi בתדר 2.4GHz, זיכרון פלאש 4MB ומייצב מתח 3.3V.",
      bom2Part: "צג OLED בגודל 0.96 אינץ'",
      bom2Spec: "JMD0.96D-1 (בקר SSD1306, רזולוציה 128×64, I²C 0x3C)",
      bom2Role: "צג מונוכרום חד-סיביות בעל 4 פינים (GND, VCC, SCL, SDA) הפועל במתח 3.3V בלבד באפיק I²C מהיר (400kHz).",
      bom3Part: "שלושה לחצנים טקטיליים (×3)",
      bom3Spec: "מפסקי לחיצה רגעיים 6×6 מ\"מ בעלי 4 רגליים",
      bom3Role: "מגשרים מעל התעלה המרכזית בשורות 20–25 ומחברים את הפינים GPIO 17 (חיפה), GPIO 4 (רענון) ו-GPIO 16 (אקראי) לאדמה בעת לחיצה.",
      bom4Part: "זמזם קולי (Buzzer)",
      bom4Spec: "TMB12A03 (2 רגליים, סימון קוטביות +)",
      bom4Role: "מופעל באמצעות אות PWM בתדר 1400Hz למשך 30 אלפיות שנייה בפין GPIO 23 לחיווי קולי מיידי בכל לחיצה.",
      bom5Part: "מטריצה ללא הלחמה (Breadboard)",
      bom5Spec: "400 נקודות חיבור, 30 שורות (עמודות a–e / f–j)",
      bom5Role: "נושאת את ה-ESP32 בשורות 1–19, את שלושת הלחצנים בשורות 20–25, את צג ה-OLED ב-f26–f29 ואת פסי המתח השמאליים.",
      bom6Part: "חוטי גישור וכבל USB לנתונים",
      bom6Spec: "ג'מפרים DuPont (זכר-זכר / זכר-נקבה) + כבל Micro-USB",
      bom6Role: "מנתבים מתחים, אפיק I²C ואותות בקרה ללא הלחמה; מאפשרים צריבת קושחה במהירות 460,800 באוד בפורט COM6.",

      ph2Title: "ESP-WROOM-32 (מבט עילי ופינים)",
      ph2Desc: "לוח 38 פינים עם סימון מלא של 3V3, אדמות, פיני GPIO, ממיר CP2102 ולחצני RST ו-BOOT.",
      ph1Title: "לוח ESP32 (מבט תחתון)",
      ph1Desc: "שתי שורות של 19 פינים הננעצות בעמודות a ו-j לאורך שורות 1–19 במטריצה.",
      ph7Title: "צג JMD0.96D-1 OLED (חזית)",
      ph7Desc: "פאנל 128×64 מונוכרום עם מחבר עליון בן 4 פינים: GND, VCC (3.3V), SCL, SDA.",
      ph6Title: "מודול OLED (גב המעגל)",
      ph6Desc: "רפידות בורר כתובת I²C (0x3C / 0x3D) ומחבר הסרט של בקר התצוגה.",
      ph3Title: "זמזם קולי TMB12A03",
      ph3Desc: "מתמר אקוסטי בעל סימון קוטביות (+) ורגל חיובית ארוכה המתחברת לפין GPIO 23.",
      ph4Title: "שלושה לחצנים טקטיליים 6×6 מ\"מ",
      ph4Desc: "שלושת מפסקי הקלט המשמשים לחזרה לחיפה (GPIO 17), רענון (GPIO 4) והגרלת עיר אקראית (GPIO 16).",
      ph5Title: "חוטי גישור (DuPont Jumpers)",
      ph5Desc: "מוליכי זכר-זכר וזכר-נקבה לחיווט נקי על המטריצה ולחיבור גמיש של צג ה-OLED.",
      ph9Title: "מטריצת 30 שורות (Breadboard)",
      ph9Desc: "חלוקה לעמודות a–e משמאל ו-f–j מימין לתעלת ההפרדה, עם פסי מתח ואדמה נפרדים בכל צד.",

      wiringTitle: "סכמת חיבורים וחיווט ה-ESP32 על המטריצה",
      wiringSubtitle: "בקר ה-ESP32 ממוקם מעל התעלה המרכזית בשורות 1–19 (האנטנה בשורה 1, שקע ה-USB פונה לשורה 30). רק פסי המתח השמאליים (אדום = 3.3V, כחול = GND) מוזנים.",
      diagramNote: "לחצו על הסכמה להגדלה ברזולוציה מלאה, או פתחו ישירות את קובץ ה-SVG הווקטורי.",
      diagramSvgLink: "פתיחת סכמת SVG",
      filterAll: "כל החיבורים (12)",
      filterPower: "מתח ואדמה",
      filterOled: "צג OLED (I²C)",
      filterButtons: "3 לחצנים",
      filterBuzzer: "זמזם",
      filterGuard: "אסורים לחיווט",
      wColNet: "קו אות",
      wColFrom: "נקודת מוצא במטריצה",
      wColTo: "פין ESP32 / יעד",
      wColNotes: "תפקיד חשמלי והערות",
      safetyTitle: "כללי בטיחות חשמלית והגנה על הבקר",
      safety1: "נתקו תמיד את כבל ה-USB לפני הזזת חוט כלשהו. אם רכיב כלשהו מתחמם, נתקו מיד את המתח ובדקו שאין קצר בין 3.3V ל-GND.",
      safety2: "הזינו את צג ה-OLED ממתח 3.3V בלבד (פס אדום שמאלי) — לעולם אל תחברו למסך מתח 5V (פין a19).",
      safety3: "מקמו את הלחצנים בשורות 20–25 הרחק משורות הצג f26–f29. לחצן מגשר קבוע בין שתי רגליו באותו צד, ולכן שיתוף חור f27 (3.3V) או f29 (SDA) יקצר מתח לקו הנתונים.",
      safety4: "השאירו את פין GPIO 0 (חור j14) פנוי לחלוטין. זהו פין אתחול (Boot-strap) הנדגם בעת איפוס; חוט עליו ימנע צריבת קושחה חדשה.",

      fwTitle: "קושחת הבקר (Firmware) ומדריך צריבה מקצה לקצה",
      fwSubtitle: "נכתב ב-C++ בסביבת Arduino-ESP32 ו-PlatformIO (גרסה 6af03d0). ניתן להוריד את קובץ המקור, את קובץ הבינארי המוכן לצריבה ישירה, או את חבילת הפרויקט המלאה.",
      dlMainTitle: "main.cpp",
      dlMainDesc: "קוד המקור המלא (337 שורות C++) של תחנת מזג האוויר.",
      dlBinTitle: "firmware.bin",
      dlBinDesc: "קובץ בינארי מקומפל מוכן לצריבה בכתובת 0x10000.",
      dlZipTitle: "weather_cities_project.zip",
      dlZipDesc: "פרויקט PlatformIO עצמאי מלא כולל ספריית SingleButtonKit.",
      dlPdfTitle: "ESP32_Weather_App_Report.pdf",
      dlPdfDesc: "דו\"ח הפרויקט ההנדסי המלא (5 עמודים מעוצבים כולל סכמות).",

      arch1Title: "מנגנון סינון רעידות מגע (Debounce)",
      arch1Body: "פין GPIO 4 מנוהל על ידי SingleButtonKit; הפינים GPIO 16 ו-GPIO 17 משתמשים במחלקת EdgeButton לא-חוסמת עם נגד משיכה פנימי (INPUT_PULLUP) וחלון יציבות של 30ms.",
      arch2Title: "בקשת HTTPS ל-Open-Meteo ללא מפתח API",
      arch2Body: "מתחבר ל-TechPublic (2.4GHz) ושולף את temperature_2m ו-weather_code בפרוטוקול HTTPS, עם פענוח מדויק לפי היסט תווים (+17 ו-+15) ללא הקצאות זיכרון דינמיות מיותרות.",
      arch3Title: "רינדור אייקונים וקטוריים ואנימציית החלקה",
      arch3Body: "ממפה קודי WMO (0 שמש, 1–3 מעונן חלקית, 45/48 ערפל, 51+ גשם, 71–77 שלג, 95+ סופה) לצורות גיאומטריות חדות על צג חד-סיביות עם אנימציית כניסה מ-x=36 ל-0.",
      copyBtn: "העתקת קוד",
      copiedBtn: "הועתק!",

      notesTitle: "יומן פיתוח הנדסי ופתרון תקלות חומרה/תוכנה",
      notesSubtitle: "אתגרים מרכזיים שאובחנו ונפתרו במהלך הקמת אב-הטיפוס ובדיקתו בקמפוס.",
      note1Title: "1. תדר רדיו Wi-Fi בקמפוס (2.4GHz לעומת 5GHz)",
      note1Body: "רשת TechSec המוצפנת בטכניון שידרה במעבדה בתדר 5GHz Enterprise בלבד, בעוד מקלט ה-ESP-WROOM-32 תומך ב-2.4GHz בלבד. המעבר לרשת הפתוחה TechPublic ב-2.4GHz פתר מיד את החיבור וקריאות ה-HTTPS.",
      note2Title: "2. שגיאת היסט של תו בודד שהפכה 21.2°C ל-1.2°C",
      note2Body: "קריאת השדה temperature_2m בהיסט של 18 תווים דילגה על ספרת העשרות והציגה 1.2°C במקום 21.2°C בחיפה. מדידה מדויקת של 17 תווי המפתח (\"temperature_2m\":) תיקנה את הקריאה.",
      note3Title: "3. התנגשות בפין האתחול GPIO 0",
      note3Body: "ג'מפר שחובר בטעות לפין GPIO 0 מנע ממעגל האיפוס האוטומטי של CP2102 להיכנס למצב צריבה והשאיר את משחק הברירת-מחדל Flappy פעיל. פינוי חור j14 החזיר צריבה אוטומטית חלקה.",
      note4Title: "4. שימוש ב-esptool 5.4.0 לעומת הגרסה המובנית",
      note4Body: "גרסת esptool 4.11.0 המובנית ב-PlatformIO פירשה באופן שגוי את מצב האתחול 0x13. הרצה ישירה של esptool 5.4.0 מתוך הסביבה הווירטואלית צרבה ואימתה את כל ארבע המחיצות בהצלחה ב-460,800 באוד.",

      footerCourse: "קורס 00360714 בטכניון — נושאים נבחרים: כלי AI גנרטיביים - חורף | Selected Topics: Generative AI Tools (Winter)",
      footerAuthors: "Saurav Ramachandra Rao (saurav.rao@campus.technion.ac.il) · Liza Zaritsky (liza@campus.technion.ac.il) · Gal Goldstein (g-gal@campus.technion.ac.il)",
      closeModal: "סגירה"
    }
  };

  // Wiring table rows
  const WIRING_ROWS = [
    {
      cat: "power",
      color: "#dc2626",
      netEn: "3.3 V Supply",
      netHe: "אספקת מתח 3.3V",
      from: "b1 (3V3 row 1)",
      to: "Left red rail (+)",
      noteEn: "Regulated 3.3 V output from AMS1117; powers the OLED logic safely.",
      noteHe: "יציאת 3.3V מיוצבת מבקר ה-ESP32 אל פס המתח האדום השמאלי."
    },
    {
      cat: "power",
      color: "#334155",
      netEn: "Ground (GND)",
      netHe: "אדמה משותפת (GND)",
      from: "i1 & e14",
      to: "Left blue rail (−)",
      noteEn: "Dual ground jumpers provide a clean return reference for all peripherals.",
      noteHe: "שני ג'מפרים לאדמה מבטיחים ייחוס יציב לכל הרכיבים על המטריצה."
    },
    {
      cat: "oled",
      color: "#334155",
      netEn: "OLED GND",
      netHe: "אדמת צג OLED",
      from: "f26",
      to: "Left blue rail (GND)",
      noteEn: "Pin 1 of JMD0.96D-1 header.",
      noteHe: "פין 1 במחבר צג ה-OLED אל פס האדמה הכחול השמאלי."
    },
    {
      cat: "oled",
      color: "#dc2626",
      netEn: "OLED VCC (3.3 V)",
      netHe: "מתח צג OLED (3.3V)",
      from: "f27",
      to: "Left red rail (3.3 V)",
      noteEn: "Pin 2 of OLED header. Strictly 3.3 V — never connect to 5 V.",
      noteHe: "פין 2 בצג. חובה להזין מ-3.3V בלבד — אין לחבר ל-5V."
    },
    {
      cat: "oled",
      color: "#ea580c",
      netEn: "OLED Clock (SCL)",
      netHe: "שעון I²C לצג (SCL)",
      from: "f28",
      to: "i3 (GPIO 22)",
      noteEn: "Hardware I²C clock running at 400 kHz Fast Mode.",
      noteHe: "קו שעון I²C חומרתי במהירות 400kHz אל פין GPIO 22."
    },
    {
      cat: "oled",
      color: "#15803d",
      netEn: "OLED Data (SDA)",
      netHe: "נתוני I²C לצג (SDA)",
      from: "f29",
      to: "i6 (GPIO 21)",
      noteEn: "Hardware I²C bidirectional data line (address 0x3C).",
      noteHe: "קו נתונים דו-כיווני I²C (כתובת 0x3C) אל פין GPIO 21."
    },
    {
      cat: "buttons",
      color: "#1d4ed8",
      netEn: "Haifa / Home Button",
      netHe: "לחצן חיפה (בית)",
      from: "e20 – f20",
      to: "f20 → i11 (GPIO 17), e20 → GND",
      noteEn: "Left button in demo; INPUT_PULLUP reads LOW on press and loads Haifa.",
      noteHe: "הלחצן השמאלי בהדגמה; משיכה פנימית ל-HIGH, לחיצה מחברת ל-GND וטוענת את חיפה."
    },
    {
      cat: "buttons",
      color: "#7e22ce",
      netEn: "Refresh Button",
      netHe: "לחצן רענון (Refresh)",
      from: "e23 – f23",
      to: "f23 → i13 (GPIO 4), e23 → GND",
      noteEn: "Middle button (SingleButtonKit default); re-fetches active city.",
      noteHe: "הלחצן האמצעי; מרענן מהאינטרנט את הטמפרטורה של העיר הנוכחית."
    },
    {
      cat: "buttons",
      color: "#0f766e",
      netEn: "Random City Button",
      netHe: "לחצן עיר אקראית (Random)",
      from: "e24 – f24",
      to: "f24 → i12 (GPIO 16), e24 → GND",
      noteEn: "Right button; cycles 10 random city names and fetches a new city.",
      noteHe: "הלחצן הימני; מריץ הגרלה בין 18 ערים בעולם ומציג עיר חדשה."
    },
    {
      cat: "buzzer",
      color: "#db2777",
      netEn: "Buzzer (+ / −)",
      netHe: "זמזם קולי (+ / −)",
      from: "c28 (+) & c30 (−)",
      to: "d28 → i2 (GPIO 23), c30 → GND",
      noteEn: "Plays 1400 Hz, 30 ms PWM confirmation chirp via tone().",
      noteHe: "מפיק צפצוף אישור חד (1400Hz למשך 30ms) דרך GPIO 23."
    },
    {
      cat: "guard",
      color: "#dc2626",
      netEn: "GPIO 0 (Boot Strap)",
      netHe: "פין אתחול GPIO 0",
      from: "j14",
      to: "LEAVE EMPTY",
      noteEn: "Sampled at reset to select UART download mode; any wire blocks flashing.",
      noteHe: "להשאיר ריק לחלוטין — חוט בחור זה ימנע כניסה למצב צריבת קושחה."
    },
    {
      cat: "guard",
      color: "#dc2626",
      netEn: "5 V USB Direct",
      netHe: "פין מתח 5V ישיר",
      from: "a19 (V5)",
      to: "DO NOT USE",
      noteEn: "Unregulated 5 V USB rail; keep disconnected to protect 3.3 V OLED.",
      noteHe: "אין להשתמש — חיבור 5V עלול לשרוף את בקר צג ה-OLED."
    }
  ];

  // --- 3. Embedded Firmware Source for Zero-Latency Tabbed Console ----------
  const CODE_FILES = {
    "main.cpp": `// Three buttons: refresh this city, jump to a random city, return to Haifa.
#include <SingleButtonKit.h>
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>

const char *WIFI_NAME = "TechPublic";
const int PIN_RANDOM = 16;
const int PIN_HOME = 17;

struct City {
  const char *name;
  float lat;
  float lon;
};

const City CITIES[] = {
    {"Haifa", 32.7940, 34.9896},
    {"Reykjavik", 64.1466, -21.9426},
    {"London", 51.5072, -0.1276},
    {"Paris", 48.8566, 2.3522},
    {"Cairo", 30.0444, 31.2357},
    {"Nairobi", -1.2921, 36.8219},
    {"Mumbai", 19.0760, 72.8777},
    {"Singapore", 1.3521, 103.8198},
    {"Tokyo", 35.6762, 139.6503},
    {"Sydney", -33.8688, 151.2093},
    {"Honolulu", 21.3069, -157.8583},
    {"New York", 40.7128, -74.0060},
    {"Mexico City", 19.4326, -99.1332},
    {"Rio", -22.9068, -43.1729},
    {"Cape Town", -33.9249, 18.4241},
    {"Dubai", 25.2048, 55.2708},
    {"Berlin", 52.5200, 13.4050},
    {"Vancouver", 49.2827, -123.1207},
};
const int CITY_COUNT = sizeof(CITIES) / sizeof(CITIES[0]);

int cityIndex = 0;
float celsius = 0;
int weatherCode = 0;
bool haveReading = false;

struct EdgeButton {
  int pin;
  bool stableDown;
  bool rawDown;
  unsigned long changedAt;

  explicit EdgeButton(int buttonPin) : pin(buttonPin), stableDown(false), rawDown(false), changedAt(0) {}

  void begin() {
    pinMode(pin, INPUT_PULLUP);
    rawDown = stableDown = digitalRead(pin) == LOW;
    changedAt = millis();
  }

  bool pressed() {
    bool now = digitalRead(pin) == LOW;
    unsigned long t = millis();
    if (now != rawDown) {
      rawDown = now;
      changedAt = t;
    }
    if (stableDown != rawDown && t - changedAt >= 30) {
      stableDown = rawDown;
      return stableDown;
    }
    return false;
  }
};

EdgeButton randomButton(PIN_RANDOM);
EdgeButton homeButton(PIN_HOME);

void thickLine(int x0, int y0, int x1, int y1) {
  screen.drawLine(x0, y0, x1, y1, SSD1306_WHITE);
  screen.drawLine(x0 + 1, y0, x1 + 1, y1, SSD1306_WHITE);
}

void drawSun(int x, int y) {
  thickLine(x, y - 9, x, y - 15);
  thickLine(x, y + 9, x, y + 15);
  thickLine(x - 9, y, x - 15, y);
  thickLine(x + 9, y, x + 15, y);
  thickLine(x - 7, y - 7, x - 11, y - 11);
  thickLine(x + 7, y - 7, x + 11, y - 11);
  thickLine(x - 7, y + 7, x - 11, y + 11);
  thickLine(x + 7, y + 7, x + 11, y + 11);
  screen.fillCircle(x, y, 6, SSD1306_WHITE);
}

void drawCloud(int x, int y) {
  screen.fillCircle(x - 8, y + 2, 6, SSD1306_WHITE);
  screen.fillCircle(x, y - 3, 8, SSD1306_WHITE);
  screen.fillCircle(x + 9, y + 2, 5, SSD1306_WHITE);
  screen.fillRoundRect(x - 14, y + 2, 30, 8, 2, SSD1306_WHITE);
}

void drawDrop(int x, int y) {
  screen.fillTriangle(x, y, x - 2, y + 4, x + 2, y + 4, SSD1306_WHITE);
  screen.fillCircle(x, y + 5, 2, SSD1306_WHITE);
}

void drawRain(int x, int y) {
  drawCloud(x, y - 6);
  drawDrop(x - 8, y + 8);
  drawDrop(x, y + 11);
  drawDrop(x + 8, y + 8);
}

void drawFlake(int x, int y) {
  screen.drawLine(x, y - 3, x, y + 3, SSD1306_WHITE);
  screen.drawLine(x - 3, y, x + 3, y, SSD1306_WHITE);
  screen.drawLine(x - 2, y - 2, x + 2, y + 2, SSD1306_WHITE);
  screen.drawLine(x - 2, y + 2, x + 2, y - 2, SSD1306_WHITE);
  screen.drawPixel(x, y, SSD1306_WHITE);
}

void drawSnow(int x, int y) {
  drawCloud(x, y - 7);
  drawFlake(x - 8, y + 12);
  drawFlake(x + 1, y + 16);
  drawFlake(x + 9, y + 12);
}

void drawStorm(int x, int y) {
  drawCloud(x, y - 8);
  screen.fillTriangle(x + 2, y + 4, x - 5, y + 13, x + 1, y + 13, SSD1306_WHITE);
  screen.fillTriangle(x + 1, y + 12, x + 6, y + 12, x - 2, y + 22, SSD1306_WHITE);
}

void drawFog(int x, int y) {
  screen.fillRoundRect(x - 14, y - 8, 26, 3, 1, SSD1306_WHITE);
  screen.fillRoundRect(x - 10, y - 1, 24, 3, 1, SSD1306_WHITE);
  screen.fillRoundRect(x - 14, y + 6, 22, 3, 1, SSD1306_WHITE);
}

void drawIcon(int code, int x, int y) {
  if (code == 0) {
    drawSun(x, y);
  } else if (code <= 3) {
    drawSun(x - 6, y - 6);
    drawCloud(x + 4, y + 4);
  } else if (code == 45 || code == 48) {
    drawFog(x, y);
  } else if (code >= 95) {
    drawStorm(x, y);
  } else if (code >= 71 && code <= 77) {
    drawSnow(x, y);
  } else if (code >= 51) {
    drawRain(x, y);
  } else {
    drawCloud(x, y);
  }
}

void drawCard(int x, const char *action) {
  screen.clearDisplay();
  screen.setTextColor(SSD1306_WHITE);
  screen.fillRect(0, 0, 128, 14, SSD1306_WHITE);
  screen.setTextColor(SSD1306_BLACK);
  screen.setTextSize(1);
  screen.setCursor(4, 3);
  screen.print(action);

  screen.setTextColor(SSD1306_WHITE);
  if (haveReading) {
    drawIcon(weatherCode, 22 + x, 40);
  }
  screen.setTextSize(1);
  screen.setCursor(52 + x, 22);
  screen.print(CITIES[cityIndex].name);
  screen.setTextSize(2);
  screen.setCursor(52 + x, 38);
  if (haveReading) {
    char line[16];
    snprintf(line, sizeof(line), "%.1f C", celsius);
    screen.print(line);
  } else {
    screen.print("--");
  }
  screen.display();
}

void slideIn(const char *action) {
  for (int x = 36; x >= 0; x -= 6) {
    drawCard(x, action);
    delay(18);
  }
  drawCard(0, action);
}

void showAction(const char *action) {
  screen.clearDisplay();
  screen.setTextColor(SSD1306_WHITE);
  screen.fillRect(0, 20, 128, 24, SSD1306_WHITE);
  screen.setTextColor(SSD1306_BLACK);
  screen.setTextSize(1);
  int width = strlen(action) * 6;
  screen.setCursor((128 - width) / 2, 28);
  screen.print(action);
  screen.display();
  beep(1400, 30);
  delay(180);
}

bool connectWifi() {
  if (WiFi.status() == WL_CONNECTED) {
    return true;
  }
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_NAME);
  unsigned long start = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - start < 20000) {
    delay(250);
  }
  return WiFi.status() == WL_CONNECTED;
}

bool readWeather() {
  char url[180];
  snprintf(url, sizeof(url),
           "https://api.open-meteo.com/v1/forecast?latitude=%.4f&longitude=%.4f"
           "&current=temperature_2m,weather_code",
           CITIES[cityIndex].lat, CITIES[cityIndex].lon);

  WiFiClientSecure client;
  client.setInsecure();
  HTTPClient http;
  if (!http.begin(client, url)) {
    return false;
  }
  int status = http.GET();
  if (status != 200) {
    Serial.printf("HTTP %d\\n", status);
    http.end();
    return false;
  }
  String body = http.getString();
  http.end();

  int tempKey = body.lastIndexOf("\\"temperature_2m\\":");
  int codeKey = body.lastIndexOf("\\"weather_code\\":");
  if (tempKey < 0 || codeKey < 0) {
    return false;
  }
  celsius = body.substring(tempKey + 17).toFloat();
  weatherCode = body.substring(codeKey + 15).toInt();
  haveReading = true;
  Serial.printf("%s %.1f C code %d\\n", CITIES[cityIndex].name, celsius, weatherCode);
  return true;
}

void fail(const char *action, const char *why) {
  haveReading = false;
  screen.clearDisplay();
  screen.setTextColor(SSD1306_WHITE);
  screen.setTextSize(1);
  screen.setCursor(0, 8);
  screen.println(action);
  screen.setCursor(0, 24);
  screen.println(CITIES[cityIndex].name);
  screen.setTextSize(2);
  screen.setCursor(0, 40);
  screen.println(why);
  screen.display();
}

void loadCity(const char *action) {
  showAction(action);
  if (!connectWifi()) {
    fail(action, "No WiFi");
    return;
  }
  if (!readWeather()) {
    fail(action, "API error");
    return;
  }
  slideIn(action);
}

void shuffleNames() {
  int pick = cityIndex;
  for (int i = 0; i < 10; i++) {
    pick = random(0, CITY_COUNT);
    screen.clearDisplay();
    screen.setTextColor(SSD1306_WHITE);
    screen.setTextSize(1);
    screen.setCursor(0, 4);
    screen.print("Random");
    screen.setTextSize(2);
    screen.setCursor(0, 28);
    screen.print(CITIES[pick].name);
    screen.display();
    delay(70);
  }
  if (pick == cityIndex) {
    pick = (pick + 1 + random(0, CITY_COUNT - 1)) % CITY_COUNT;
  }
  cityIndex = pick;
}

void refreshReading() { loadCity("Refresh"); }

void goRandom() {
  showAction("Random");
  shuffleNames();
  loadCity("Random");
}

void goHaifa() {
  cityIndex = 0;
  loadCity("Haifa");
}

void setup() {
  kitBegin();
  randomButton.begin();
  homeButton.begin();
  randomSeed(esp_random());
  cityIndex = 0;
  loadCity("Haifa");
}

void loop() {
  button.update();
  if (button.pressed()) {
    refreshReading();
  }
  if (randomButton.pressed()) {
    goRandom();
  }
  if (homeButton.pressed()) {
    goHaifa();
  }
}`,

    "platformio.ini": `; Standalone PlatformIO configuration for the ESP32 Weather Station
; Technion Course 00360714 — Selected Topics: Generative AI Tools (Winter)
; Authors: Saurav Ramachandra Rao, Liza Zaritsky, Gal Goldstein

[env:esp32dev]
platform = espressif32@7.1.3
board = esp32dev
framework = arduino
monitor_speed = 115200
upload_speed = 460800
build_flags = -I\${PROJECT_DIR}/include/variant
lib_deps =
    adafruit/Adafruit SSD1306@2.5.17
    adafruit/Adafruit GFX Library@1.12.6`,

    "flash-commands.ps1": `# Option A: Build and upload from the standalone weather_cities_project.zip
unzip weather_cities_project.zip
cd weather_cities
$env:PYTHONIOENCODING = "utf-8"
pio run

# Option B: Direct flash of pre-compiled binaries via esptool 5.4.0 (ensure GPIO 0 / j14 is empty!)
python -m esptool --chip esp32 --port COM6 --baud 460800 \`
  write-flash --flash-mode dio --flash-freq 40m --flash-size 4MB \`
  0x1000  firmware/bootloader.bin \`
  0x8000  firmware/partitions.bin \`
  0x10000 firmware/firmware.bin

# Verify Serial output at 115200 baud (expected: "Haifa 21.8 C code 0")`
  };

  // --- 4. 128×64 1-Bit SSD1306 Pixel Simulator -----------------------------
  const canvas = document.getElementById("oledCanvas");
  const ctx = canvas ? canvas.getContext("2d") : null;
  const serialOut = document.getElementById("serialOutput");
  const W = 128;
  const H = 64;
  const vram = new Uint8Array(W * H);

  const FONT5X7 = {
    " ": [0x00,0x00,0x00,0x00,0x00], "-": [0x08,0x08,0x08,0x08,0x08], ".": [0x00,0x60,0x60,0x00,0x00],
    "0": [0x3E,0x51,0x49,0x45,0x3E], "1": [0x00,0x42,0x7F,0x40,0x00], "2": [0x42,0x61,0x51,0x49,0x46],
    "3": [0x21,0x41,0x45,0x4B,0x31], "4": [0x18,0x14,0x12,0x7F,0x10], "5": [0x27,0x45,0x45,0x45,0x39],
    "6": [0x3C,0x4A,0x49,0x49,0x30], "7": [0x01,0x71,0x09,0x05,0x03], "8": [0x36,0x49,0x49,0x49,0x36],
    "9": [0x06,0x49,0x49,0x29,0x1E],
    "A": [0x7E,0x11,0x11,0x11,0x7E], "B": [0x7F,0x49,0x49,0x49,0x36], "C": [0x3E,0x41,0x41,0x41,0x22],
    "D": [0x7F,0x41,0x41,0x22,0x1C], "E": [0x7F,0x49,0x49,0x49,0x41], "F": [0x7F,0x09,0x09,0x09,0x01],
    "G": [0x3E,0x41,0x49,0x49,0x7A], "H": [0x7F,0x08,0x08,0x08,0x7F], "I": [0x00,0x41,0x7F,0x41,0x00],
    "J": [0x20,0x40,0x41,0x3F,0x01], "K": [0x7F,0x08,0x14,0x22,0x41], "L": [0x7F,0x40,0x40,0x40,0x40],
    "M": [0x7F,0x02,0x0C,0x02,0x7F], "N": [0x7F,0x04,0x08,0x10,0x7F], "O": [0x3E,0x41,0x41,0x41,0x3E],
    "P": [0x7F,0x09,0x09,0x09,0x06], "R": [0x7F,0x09,0x19,0x29,0x46], "S": [0x46,0x49,0x49,0x49,0x31],
    "T": [0x01,0x01,0x7F,0x01,0x01], "U": [0x3F,0x40,0x40,0x40,0x3F], "V": [0x1F,0x20,0x40,0x20,0x1F],
    "W": [0x3F,0x40,0x38,0x40,0x3F], "Y": [0x07,0x08,0x70,0x08,0x07],
    "a": [0x20,0x54,0x54,0x54,0x78], "b": [0x7F,0x48,0x44,0x44,0x38], "c": [0x38,0x44,0x44,0x44,0x20],
    "d": [0x38,0x44,0x44,0x48,0x7F], "e": [0x38,0x54,0x54,0x54,0x18], "f": [0x08,0x7E,0x09,0x01,0x02],
    "g": [0x0C,0x52,0x52,0x52,0x3E], "h": [0x7F,0x08,0x04,0x04,0x78], "i": [0x00,0x44,0x7D,0x40,0x00],
    "j": [0x20,0x40,0x44,0x3D,0x00], "k": [0x7F,0x10,0x28,0x44,0x00], "l": [0x00,0x41,0x7F,0x40,0x00],
    "m": [0x7C,0x04,0x18,0x04,0x78], "n": [0x7C,0x08,0x04,0x04,0x78], "o": [0x38,0x44,0x44,0x44,0x38],
    "p": [0x7C,0x14,0x14,0x14,0x08], "r": [0x7C,0x08,0x04,0x04,0x08], "s": [0x48,0x54,0x54,0x54,0x20],
    "t": [0x04,0x3F,0x44,0x40,0x20], "u": [0x3C,0x40,0x40,0x20,0x7C], "v": [0x1C,0x20,0x40,0x20,0x1C],
    "w": [0x3C,0x40,0x30,0x40,0x3C], "x": [0x44,0x28,0x10,0x28,0x44], "y": [0x0C,0x50,0x50,0x50,0x3C]
  };

  function clearVram() { vram.fill(0); }

  function setPx(x, y, c = 1) {
    const ix = Math.round(x), iy = Math.round(y);
    if (ix >= 0 && ix < W && iy >= 0 && iy < H) vram[iy * W + ix] = c ? 1 : 0;
  }

  function drawLine(x0, y0, x1, y1, c = 1) {
    x0 = Math.round(x0); y0 = Math.round(y0);
    x1 = Math.round(x1); y1 = Math.round(y1);
    let dx = Math.abs(x1 - x0), sx = x0 < x1 ? 1 : -1;
    let dy = -Math.abs(y1 - y0), sy = y0 < y1 ? 1 : -1;
    let err = dx + dy;
    while (true) {
      setPx(x0, y0, c);
      if (x0 === x1 && y0 === y1) break;
      const e2 = 2 * err;
      if (e2 >= dy) { err += dy; x0 += sx; }
      if (e2 <= dx) { err += dx; y0 += sy; }
    }
  }

  function fillRect(x, y, w, h, c = 1) {
    for (let yy = y; yy < y + h; yy++) {
      for (let xx = x; xx < x + w; xx++) setPx(xx, yy, c);
    }
  }

  function fillCircle(cx, cy, r, c = 1) {
    for (let dy = -r; dy <= r; dy++) {
      for (let dx = -r; dx <= r; dx++) {
        if (dx * dx + dy * dy <= r * r) setPx(cx + dx, cy + dy, c);
      }
    }
  }

  function fillRoundRect(x, y, w, h, r, c = 1) {
    for (let yy = 0; yy < h; yy++) {
      for (let xx = 0; xx < w; xx++) {
        let inside = true;
        if (xx < r && yy < r) inside = (xx - r) ** 2 + (yy - r) ** 2 <= r * r;
        else if (xx >= w - r && yy < r) inside = (xx - (w - r - 1)) ** 2 + (yy - r) ** 2 <= r * r;
        else if (xx < r && yy >= h - r) inside = (xx - r) ** 2 + (yy - (h - r - 1)) ** 2 <= r * r;
        else if (xx >= w - r && yy >= h - r) inside = (xx - (w - r - 1)) ** 2 + (yy - (h - r - 1)) ** 2 <= r * r;
        if (inside) setPx(x + xx, y + yy, c);
      }
    }
  }

  function fillTriangle(x0, y0, x1, y1, x2, y2, c = 1) {
    const minX = Math.min(x0, x1, x2), maxX = Math.max(x0, x1, x2);
    const minY = Math.min(y0, y1, y2), maxY = Math.max(y0, y1, y2);
    const edge = (ax, ay, bx, by, px, py) => (px - ax) * (by - ay) - (py - ay) * (bx - ax);
    const area = edge(x0, y0, x1, y1, x2, y2);
    if (area === 0) return;
    for (let py = minY; py <= maxY; py++) {
      for (let px = minX; px <= maxX; px++) {
        const w0 = edge(x1, y1, x2, y2, px, py);
        const w1 = edge(x2, y2, x0, y0, px, py);
        const w2 = edge(x0, y0, x1, y1, px, py);
        if ((area > 0 && w0 >= 0 && w1 >= 0 && w2 >= 0) || (area < 0 && w0 <= 0 && w1 <= 0 && w2 <= 0)) {
          setPx(px, py, c);
        }
      }
    }
  }

  function drawText(str, x, y, size = 1, color = 1) {
    let cx = x;
    for (const ch of String(str)) {
      const cols = FONT5X7[ch] || FONT5X7[" "];
      for (let col = 0; col < 5; col++) {
        const bits = cols[col];
        for (let row = 0; row < 7; row++) {
          if ((bits >> row) & 1) {
            if (size === 1) setPx(cx + col, y + row, color);
            else fillRect(cx + col * size, y + row * size, size, size, color);
          }
        }
      }
      cx += 6 * size;
    }
  }

  function thickLine(x0, y0, x1, y1) {
    drawLine(x0, y0, x1, y1, 1);
    drawLine(x0 + 1, y0, x1 + 1, y1, 1);
  }
  function drawSun(x, y) {
    thickLine(x, y - 9, x, y - 15);
    thickLine(x, y + 9, x, y + 15);
    thickLine(x - 9, y, x - 15, y);
    thickLine(x + 9, y, x + 15, y);
    thickLine(x - 7, y - 7, x - 11, y - 11);
    thickLine(x + 7, y - 7, x + 11, y - 11);
    thickLine(x - 7, y + 7, x - 11, y + 11);
    thickLine(x + 7, y + 7, x + 11, y + 11);
    fillCircle(x, y, 6, 1);
  }
  function drawCloud(x, y) {
    fillCircle(x - 8, y + 2, 6, 1);
    fillCircle(x, y - 3, 8, 1);
    fillCircle(x + 9, y + 2, 5, 1);
    fillRoundRect(x - 14, y + 2, 30, 8, 2, 1);
  }
  function drawDrop(x, y) {
    fillTriangle(x, y, x - 2, y + 4, x + 2, y + 4, 1);
    fillCircle(x, y + 5, 2, 1);
  }
  function drawRain(x, y) {
    drawCloud(x, y - 6);
    drawDrop(x - 8, y + 8);
    drawDrop(x, y + 11);
    drawDrop(x + 8, y + 8);
  }
  function drawFlake(x, y) {
    drawLine(x, y - 3, x, y + 3, 1);
    drawLine(x - 3, y, x + 3, y, 1);
    drawLine(x - 2, y - 2, x + 2, y + 2, 1);
    drawLine(x - 2, y + 2, x + 2, y - 2, 1);
    setPx(x, y, 1);
  }
  function drawSnow(x, y) {
    drawCloud(x, y - 7);
    drawFlake(x - 8, y + 12);
    drawFlake(x + 1, y + 16);
    drawFlake(x + 9, y + 12);
  }
  function drawStorm(x, y) {
    drawCloud(x, y - 8);
    fillTriangle(x + 2, y + 4, x - 5, y + 13, x + 1, y + 13, 1);
    fillTriangle(x + 1, y + 12, x + 6, y + 12, x - 2, y + 22, 1);
  }
  function drawFog(x, y) {
    fillRoundRect(x - 14, y - 8, 26, 3, 1, 1);
    fillRoundRect(x - 10, y - 1, 24, 3, 1, 1);
    fillRoundRect(x - 14, y + 6, 22, 3, 1, 1);
  }
  function drawIcon(code, x, y) {
    if (code === 0) drawSun(x, y);
    else if (code <= 3) { drawSun(x - 6, y - 6); drawCloud(x + 4, y + 4); }
    else if (code === 45 || code === 48) drawFog(x, y);
    else if (code >= 95) drawStorm(x, y);
    else if (code >= 71 && code <= 77) drawSnow(x, y);
    else if (code >= 51) drawRain(x, y);
    else drawCloud(x, y);
  }

  function flushDisplay() {
    if (!ctx) return;
    const img = ctx.createImageData(W, H);
    const d = img.data;
    for (let i = 0; i < W * H; i++) {
      const on = vram[i] === 1;
      const p = i * 4;
      // Luminous cyan-ice phosphor matching physical JMD0.96D-1 panel
      d[p] = on ? 210 : 3;
      d[p + 1] = on ? 249 : 6;
      d[p + 2] = on ? 255 : 12;
      d[p + 3] = 255;
    }
    ctx.putImageData(img, 0, 0);
  }

  let soundEnabled = true;
  let audioCtx = null;
  function playBuzzerChirp() {
    if (!soundEnabled) return;
    try {
      if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      if (audioCtx.state === "suspended") audioCtx.resume();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = "square";
      osc.frequency.setValueAtTime(1400, audioCtx.currentTime);
      gain.gain.setValueAtTime(0.05, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.032);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + 0.034);
    } catch (_) {}
  }

  let simCityIdx = 0;
  let simTemp = 21.8;
  let simCode = 0;
  let simHaveReading = true;
  let simBusy = false;

  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  function renderCard(offsetX, actionLabel) {
    clearVram();
    fillRect(0, 0, 128, 14, 1);
    drawText(actionLabel, 4, 3, 1, 0);
    if (simHaveReading) drawIcon(simCode, 22 + offsetX, 40);
    drawText(CITIES[simCityIdx].name, 52 + offsetX, 22, 1, 1);
    const tempStr = simHaveReading ? `${simTemp.toFixed(1)} C` : "--";
    drawText(tempStr, 52 + offsetX, 38, 2, 1);
    flushDisplay();
  }

  async function showActionBanner(action, userTriggered) {
    clearVram();
    fillRect(0, 20, 128, 24, 1);
    const tx = Math.floor((128 - action.length * 6) / 2);
    drawText(action, tx, 28, 1, 0);
    flushDisplay();
    if (userTriggered) playBuzzerChirp();
    await sleep(170);
  }

  async function fetchCityWeather(idx) {
    const city = CITIES[idx];
    const url = `https://api.open-meteo.com/v1/forecast?latitude=${city.lat.toFixed(4)}&longitude=${city.lon.toFixed(4)}&current=temperature_2m,weather_code`;
    try {
      const ctrl = new AbortController();
      const timer = setTimeout(() => ctrl.abort(), 4500);
      const res = await fetch(url, { signal: ctrl.signal });
      clearTimeout(timer);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const json = await res.json();
      simTemp = Number(json.current.temperature_2m);
      simCode = Number(json.current.weather_code);
      simHaveReading = true;
    } catch (_) {
      simTemp = city.fallbackTemp;
      simCode = city.fallbackCode;
      simHaveReading = true;
    }
    if (serialOut) {
      serialOut.textContent = `Serial 115200: ${city.name} ${simTemp.toFixed(1)} C code ${simCode}`;
    }
  }

  async function slideInCard(action) {
    for (let x = 36; x >= 0; x -= 6) {
      renderCard(x, action);
      await sleep(18);
    }
    renderCard(0, action);
  }

  async function runLoadCity(action, userTriggered = false) {
    await showActionBanner(action, userTriggered);
    await fetchCityWeather(simCityIdx);
    await slideInCard(action);
  }

  async function triggerSimButton(kind) {
    if (simBusy) return;
    simBusy = true;
    try {
      if (kind === "haifa") {
        simCityIdx = 0;
        await runLoadCity("Haifa", true);
      } else if (kind === "refresh") {
        await runLoadCity("Refresh", true);
      } else if (kind === "random") {
        await showActionBanner("Random", true);
        let pick = simCityIdx;
        for (let i = 0; i < 10; i++) {
          pick = Math.floor(Math.random() * CITIES.length);
          clearVram();
          drawText("Random", 0, 4, 1, 1);
          drawText(CITIES[pick].name, 0, 28, 2, 1);
          flushDisplay();
          await sleep(70);
        }
        if (pick === simCityIdx) {
          pick = (pick + 1 + Math.floor(Math.random() * (CITIES.length - 1))) % CITIES.length;
        }
        simCityIdx = pick;
        await runLoadCity("Random", false);
      }
    } finally {
      simBusy = false;
    }
  }

  document.querySelectorAll(".hw-switch[data-sim]").forEach((btn) => {
    btn.addEventListener("click", () => triggerSimButton(btn.dataset.sim));
  });

  const audioToggle = document.getElementById("audioToggle");
  if (audioToggle) {
    audioToggle.addEventListener("click", () => {
      soundEnabled = !soundEnabled;
      audioToggle.setAttribute("aria-pressed", String(soundEnabled));
      audioToggle.textContent = soundEnabled ? "1400 Hz: ON" : "1400 Hz: OFF";
    });
  }

  // --- 5. Video Chapter Seeking & Active Playback Highlight ----------------
  const demoVideo = document.getElementById("demoVideo");
  const chapterSteps = Array.from(document.querySelectorAll(".chapter-step[data-seek]"));

  document.querySelectorAll("[data-seek]").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (!demoVideo) return;
      demoVideo.currentTime = Number(btn.dataset.seek);
      demoVideo.play().catch(() => {});
      demoVideo.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });

  if (demoVideo && chapterSteps.length) {
    demoVideo.addEventListener("timeupdate", () => {
      const t = demoVideo.currentTime;
      chapterSteps.forEach((step) => {
        const start = Number(step.dataset.seek);
        const end = Number(step.dataset.end || 999);
        step.classList.toggle("is-current", t >= start && t < end);
      });
    });
  }

  // --- 6. Wiring Table Rendering & Net Filter ------------------------------
  let currentLang = "en";
  let activeNetFilter = "all";

  function renderWiringTable() {
    const tbody = document.getElementById("wiringTableBody");
    if (!tbody) return;
    const rows = WIRING_ROWS.filter((r) => activeNetFilter === "all" || r.cat === activeNetFilter);
    tbody.innerHTML = rows
      .map((r) => {
        const netLabel = currentLang === "he" ? r.netHe : r.netEn;
        const noteLabel = currentLang === "he" ? r.noteHe : r.noteEn;
        return `<tr>
          <td><span class="wire-swatch" style="background:${r.color}"></span><strong>${netLabel}</strong></td>
          <td><code>${r.from}</code></td>
          <td><code>${r.to}</code></td>
          <td>${noteLabel}</td>
        </tr>`;
      })
      .join("");
  }

  document.querySelectorAll(".net-chip[data-filter]").forEach((chip) => {
    chip.addEventListener("click", () => {
      activeNetFilter = chip.dataset.filter;
      document.querySelectorAll(".net-chip[data-filter]").forEach((c) => {
        c.setAttribute("aria-pressed", String(c === chip));
      });
      renderWiringTable();
    });
  });

  // --- 7. IDE Firmware Tabs & Copy Button ----------------------------------
  let activeCodeKey = "main.cpp";
  const codeBlockEl = document.getElementById("firmwareCodeContent");
  const copyCodeBtn = document.getElementById("copyCodeBtn");

  function renderCodeTab() {
    if (codeBlockEl) codeBlockEl.textContent = CODE_FILES[activeCodeKey] || "";
  }

  document.querySelectorAll(".ide-tab[data-file]").forEach((tab) => {
    tab.addEventListener("click", () => {
      activeCodeKey = tab.dataset.file;
      document.querySelectorAll(".ide-tab[data-file]").forEach((t) => {
        t.setAttribute("aria-selected", String(t === tab));
      });
      renderCodeTab();
    });
  });

  if (copyCodeBtn) {
    copyCodeBtn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(CODE_FILES[activeCodeKey] || "");
        copyCodeBtn.textContent = I18N[currentLang].copiedBtn;
        setTimeout(() => {
          copyCodeBtn.textContent = I18N[currentLang].copyBtn;
        }, 1600);
      } catch (_) {}
    });
  }

  // --- 8. Lightbox Image Zoom ----------------------------------------------
  const lightbox = document.getElementById("lightboxDialog");
  const lightboxImg = document.getElementById("lightboxImg");
  const lightboxCap = document.getElementById("lightboxCaption");
  const lightboxClose = document.getElementById("lightboxClose");

  document.querySelectorAll("[data-zoom-src]").forEach((el) => {
    el.addEventListener("click", () => {
      if (!lightbox || !lightboxImg) return;
      lightboxImg.src = el.dataset.zoomSrc;
      lightboxImg.alt = el.dataset.zoomAlt || "";
      if (lightboxCap) {
        const card = el.closest("figure");
        lightboxCap.textContent = card
          ? card.querySelector("figcaption")?.innerText.replace(/\s+/g, " ").trim() || ""
          : el.dataset.zoomAlt || "";
      }
      lightbox.showModal();
    });
  });

  if (lightboxClose && lightbox) {
    lightboxClose.addEventListener("click", () => lightbox.close());
    lightbox.addEventListener("click", (e) => {
      if (e.target === lightbox) lightbox.close();
    });
  }

  // --- 9. Scroll-Spy Navigation Highlight ----------------------------------
  const navAnchors = Array.from(document.querySelectorAll(".nav-links a[href^='#']"));
  if ("IntersectionObserver" in window && navAnchors.length) {
    const sections = navAnchors
      .map((a) => document.querySelector(a.getAttribute("href")))
      .filter(Boolean);
    const obs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = `#${entry.target.id}`;
            navAnchors.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === id));
          }
        });
      },
      { rootMargin: "-25% 0px -60% 0px" }
    );
    sections.forEach((s) => obs.observe(s));
  }

  // --- 10. Bilingual Language Engine (EN LTR <-> HE RTL) -------------------
  function applyLanguage(lang) {
    currentLang = lang === "he" ? "he" : "en";
    const dict = I18N[currentLang];
    const dir = currentLang === "he" ? "rtl" : "ltr";

    document.documentElement.lang = currentLang;
    document.documentElement.dir = dir;
    document.documentElement.style.setProperty("--page-dir", dir);
    document.title = dict.pageTitle;

    document.querySelectorAll("[data-i18n]").forEach((node) => {
      const key = node.dataset.i18n;
      if (dict[key] !== undefined) node.textContent = dict[key];
    });

    document.querySelectorAll(".lang-btn[data-lang]").forEach((btn) => {
      btn.setAttribute("aria-pressed", String(btn.dataset.lang === currentLang));
    });

    renderWiringTable();
    try {
      localStorage.setItem("esp32_weather_lang", currentLang);
    } catch (_) {}
  }

  document.querySelectorAll(".lang-btn[data-lang]").forEach((btn) => {
    btn.addEventListener("click", () => applyLanguage(btn.dataset.lang));
  });

  const params = new URLSearchParams(window.location.search);
  const urlLang = params.get("lang");
  let savedLang = "en";
  try {
    savedLang = localStorage.getItem("esp32_weather_lang") || "en";
  } catch (_) {}

  applyLanguage(urlLang === "he" || urlLang === "en" ? urlLang : savedLang);
  renderCodeTab();

  // Boot the OLED simulator cleanly into Haifa on page load
  renderCard(0, "Haifa");
  runLoadCity("Haifa", false);
})();
