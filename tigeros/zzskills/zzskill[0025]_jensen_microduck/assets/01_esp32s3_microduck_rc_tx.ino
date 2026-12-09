/*
 * ============================================================================
 * [006-1] MicroDuck MD-01 Dedicated ESP32-S3 Manual Controller TX Firmware
 * ============================================================================
 * Target MCU : ESP32-S3-WROOM-1-N16R8 (Aligned 1:1 with [005] KiCad 10 PCB)
 * Protocol   : 50 Hz ESP-NOW (16-Byte Binary Packet, Header 0xAA 0x55 + CRC16)
 * Controls   :
 *   - Left 2-Axis Analog Joystick (GPIO1=X, GPIO2=Y, GPIO3=SW)
 *   - 10 Basic Action Tactile Buttons (GPIO4~GPIO13, Active-Low INPUT_PULLUP):
 *       01: 앉기(Sit)           02: 서기(Stand)         03: 잠자기(Sleep)
 *       04: 뒹굴기(Roll)        05: 걷기(Walk)          06: 빨리걷기(Fast Walk)
 *       07: 뛰기(Run)           08: 뒤를 쳐다보기(LookBack)
 *       09: 째려보듯 눈크게(Glare) 10: 허둥지둥 뒤뚱달리기(Panic Waddle)
 *   - Special Program Button (GPIO14): 🚀 오리날기 부스터 (Duck Fly Booster ON/OFF)
 *   - 1.3" SSD1306 I2C OLED (SDA=GPIO15, SCL=GPIO16) + Buzzer (GPIO17)
 *   - 500ms Fail-Safe Heartbeat Counter + Battery Voltage ADC (GPIO18)
 * ============================================================================
 */
#include <Arduino.h>
#include <WiFi.h>
#include <esp_now.h>
#include <Wire.h>

// ----- Pin Map (1:1 Matched with [005] MicroDuck_RC_Controller.kicad_sch) -----
static constexpr int PIN_JOY_X      = 1;
static constexpr int PIN_JOY_Y      = 2;
static constexpr int PIN_JOY_SW     = 3;
static constexpr int PIN_BTN_START  = 4;   // GPIO 4..13 -> Action #01..#10
static constexpr int NUM_ACTIONS    = 10;
static constexpr int PIN_BTN_BOOST  = 14;  // Giant Duck Fly Booster Button
static constexpr int PIN_OLED_SDA   = 15;
static constexpr int PIN_OLED_SCL   = 16;
static constexpr int PIN_BUZZER     = 17;
static constexpr int PIN_BAT_ADC    = 18;
static constexpr int PIN_LED_LINK   = 21;
static constexpr int PIN_LED_BOOST  = 47;

// ----- 16-Byte Protocol Struct (Matched with [002] Spec & RK3566 RX) -----
#pragma pack(push, 1)
struct MicroDuckRCPacket {
  uint8_t  head0;       // 0xAA
  uint8_t  head1;       // 0x55
  uint8_t  seq;         // Rolling 0..255 sequence number
  uint8_t  action_id;   // 1..10 (10 Basic Actions)
  int16_t  joy_x;       // -1000..+1000 (Left/Right steering)
  int16_t  joy_y;       // -1000..+1000 (Forward/Backward throttle)
  uint8_t  flags;       // bit0=BOOSTER_ON, bit1=ESTOP, bit2=QUACK_TRIG
  uint8_t  speed_pct;   // 0..100%
  uint8_t  batt_pct;    // 0..100% controller battery
  uint8_t  reserved0;
  uint16_t reserved1;
  uint16_t crc16;       // CRC-16/CCITT-FALSE over bytes[0..13]
};
#pragma pack(pop)
static_assert(sizeof(MicroDuckRCPacket) == 16, "Packet MUST be exactly 16 bytes!");

static const char* ACTION_NAMES[NUM_ACTIONS + 1] = {
  "NONE", "01:SIT", "02:STAND", "03:SLEEP", "04:ROLL", "05:WALK",
  "06:FASTWALK", "07:RUN", "08:LOOKBACK", "09:GLARE", "10:PANIC"
};

// Broadcast MAC (or replace with RK3566/ESP32 receiver MAC address)
static uint8_t PEER_MAC[6] = { 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF };

static uint8_t  g_seq          = 0;
static uint8_t  g_action_id    = 2;     // Default: 02:STAND
static bool     g_booster_on   = false;
static bool     g_last_bst_btn = HIGH;
static uint32_t g_last_tx_ms   = 0;
static int      g_joy_cx       = 2048;
static int      g_joy_cy       = 2048;

// CRC-16/CCITT-FALSE (poly 0x1021, init 0xFFFF)
static uint16_t calc_crc16(const uint8_t* data, size_t len) {
  uint16_t crc = 0xFFFF;
  for (size_t i = 0; i < len; ++i) {
    crc ^= (uint16_t)data[i] << 8;
    for (int b = 0; b < 8; ++b) {
      crc = (crc & 0x8000) ? ((crc << 1) ^ 0x1021) : (crc << 1);
    }
  }
  return crc;
}

static void beep(int freq_hz, int ms) {
  tone(PIN_BUZZER, freq_hz, ms);
}

static int16_t read_axis(int pin, int center) {
  int raw = analogRead(pin) - center;
  if (abs(raw) < 90) return 0; // Hardware deadzone ±4.4%
  long scaled = (long)raw * 1000L / 1850L;
  if (scaled > 1000)  scaled = 1000;
  if (scaled < -1000) scaled = -1000;
  return (int16_t)scaled;
}

static void on_espnow_sent(const uint8_t* mac, esp_now_send_status_t status) {
  digitalWrite(PIN_LED_LINK, status == ESP_NOW_SEND_SUCCESS ? HIGH : LOW);
}

void setup() {
  Serial.begin(115200);
  analogReadResolution(12);

  pinMode(PIN_JOY_SW, INPUT_PULLUP);
  for (int i = 0; i < NUM_ACTIONS; ++i) {
    pinMode(PIN_BTN_START + i, INPUT_PULLUP);
  }
  pinMode(PIN_BTN_BOOST, INPUT_PULLUP);
  pinMode(PIN_BUZZER, OUTPUT);
  pinMode(PIN_LED_LINK, OUTPUT);
  pinMode(PIN_LED_BOOST, OUTPUT);

  // Auto-calibrate analog joystick center on boot
  long sx = 0, sy = 0;
  for (int i = 0; i < 32; ++i) {
    sx += analogRead(PIN_JOY_X);
    sy += analogRead(PIN_JOY_Y);
    delay(4);
  }
  g_joy_cx = (int)(sx / 32);
  g_joy_cy = (int)(sy / 32);

  Wire.begin(PIN_OLED_SDA, PIN_OLED_SCL);

  WiFi.mode(WIFI_STA);
  if (esp_now_init() == ESP_OK) {
    esp_now_register_send_cb(on_espnow_sent);
    esp_now_peer_info_t peer = {};
    memcpy(peer.peer_addr, PEER_MAC, 6);
    peer.channel = 1;
    peer.encrypt = false;
    esp_now_add_peer(&peer);
  }

  beep(880, 70);
  delay(80);
  beep(1320, 90);
  Serial.println("[MD-01 RC TX] Ready — 50Hz ESP-NOW + 10 Actions + Duck Fly Booster");
}

void loop() {
  // 1. Scan 10 Action Buttons (Edge-triggered switch; once started, steer with joystick!)
  for (int i = 0; i < NUM_ACTIONS; ++i) {
    if (digitalRead(PIN_BTN_START + i) == LOW) {
      uint8_t new_id = (uint8_t)(i + 1);
      if (g_action_id != new_id) {
        g_action_id = new_id;
        beep(660 + i * 55, 35);
      }
    }
  }

  // 2. Toggle Special Program: Duck Fly Booster Button!
  bool bst_now = digitalRead(PIN_BTN_BOOST);
  if (g_last_bst_btn == HIGH && bst_now == LOW) {
    g_booster_on = !g_booster_on;
    digitalWrite(PIN_LED_BOOST, g_booster_on ? HIGH : LOW);
    beep(g_booster_on ? 1560 : 420, 120);
  }
  g_last_bst_btn = bst_now;

  // 3. Transmit 16-Byte Packet at strict 50 Hz (every 20 ms)
  uint32_t now = millis();
  if (now - g_last_tx_ms >= 20) {
    g_last_tx_ms = now;

    MicroDuckRCPacket pkt = {};
    pkt.head0     = 0xAA;
    pkt.head1     = 0x55;
    pkt.seq       = g_seq++;
    pkt.action_id = g_action_id;
    pkt.joy_x     = read_axis(PIN_JOY_X, g_joy_cx);
    pkt.joy_y     = read_axis(PIN_JOY_Y, g_joy_cy);
    pkt.flags     = (g_booster_on ? 0x01 : 0x00) | (digitalRead(PIN_JOY_SW) == LOW ? 0x04 : 0x00);
    pkt.speed_pct = 100;
    pkt.batt_pct  = (uint8_t)constrain(map(analogRead(PIN_BAT_ADC), 2100, 3100, 0, 100), 0, 100);
    pkt.crc16     = calc_crc16(reinterpret_cast<const uint8_t*>(&pkt), 14);

    esp_now_send(PEER_MAC, reinterpret_cast<const uint8_t*>(&pkt), sizeof(pkt));

    // Also emit mirror packet on USB Serial for direct PC/RK3566 tethered testing
    Serial.write(reinterpret_cast<const uint8_t*>(&pkt), sizeof(pkt));
  }
}
