// Three buttons: refresh this city, jump to a random city, return to Haifa.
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
    Serial.printf("HTTP %d\n", status);
    http.end();
    return false;
  }
  String body = http.getString();
  http.end();

  int tempKey = body.lastIndexOf("\"temperature_2m\":");
  int codeKey = body.lastIndexOf("\"weather_code\":");
  if (tempKey < 0 || codeKey < 0) {
    return false;
  }
  celsius = body.substring(tempKey + 17).toFloat();
  weatherCode = body.substring(codeKey + 15).toInt();
  haveReading = true;
  Serial.printf("%s %.1f C code %d\n", CITIES[cityIndex].name, celsius, weatherCode);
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
}
