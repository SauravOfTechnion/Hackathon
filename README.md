# ESP32 Wi-Fi Weather Station

**Technion — Israel Institute of Technology**  
**Course:** Selected Topics: Generative AI Tools — Winter — `00360714` (`נושאים נבחרים: כלי AI גנרטיביים - חורף - 00360714`)

- **Live Project Website (EN / עברית):** https://sauravoftechnion.github.io/Hackathon/
- **Technical Report (PDF):** [`ESP32_Weather_App_Report.pdf`](./ESP32_Weather_App_Report.pdf)
- **Firmware Source & Binaries:** [`firmware/`](./firmware/)
- **Live Hardware Demonstration Video:** [`Videos/Video1.mp4`](./Videos/Video1.mp4)

## Project Authors

| Name | Email |
|---|---|
| **Saurav Ramachandra Rao** | `saurav.rao@campus.technion.ac.il` |
| **Liza Zaritsky** | `liza@campus.technion.ac.il` |
| **Gal Goldstein** | `g-gal@campus.technion.ac.il` |

## Overview

A standalone breadboard weather station built around a 38-pin **ESP-WROOM-32 DevKitC**, a 0.96" **JMD0.96D-1** (`SSD1306`, 128×64, I²C `0x3C`) OLED display, three momentary push-buttons (**Haifa** on `GPIO 17`, **Refresh** on `GPIO 4`, **Random** on `GPIO 16`), and a **TMB12A03** buzzer (`GPIO 23`). On boot, the ESP32 associates with the open 2.4 GHz `TechPublic` campus Wi-Fi network, queries the keyless **Open-Meteo HTTPS API**, and slides live temperatures and procedural 1-bit weather icons onto the OLED screen.
