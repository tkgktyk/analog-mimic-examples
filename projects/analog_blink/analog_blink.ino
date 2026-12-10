// SPDX-License-Identifier: MIT
// analog_blink: "L-chika" (LED blink) with analog signals.
// The module makes the signal itself (no input): a constant voltage, a square, sine, triangle
// and two sawtooth waves, and white and pink noise. An LED on the output shows each of them as
// light: a square wave blinks, a sine wave breathes, pink noise flickers like a candle.
//
//   PROFILE_LED:   for the LED (about 1 Hz, 6 s per step, lifted above the LED forward voltage).
//   PROFILE_SCOPE: the same signals for an oscilloscope (100 Hz, 2 s per step, centred at 2.5 V).
// The steps repeat. The serial monitor (115200) shows the current step.
//
// Wiring: UNO R4 5V, GND, SDA, SCL to VCC, GND, SDA, SCL of the module.
// LED: AOUT -> 510 ohm -> LED (anode) -> GND (red LED, about 1.8 V forward voltage).
// The output of the module has a 470 ohm series resistor for protection: with the 510 ohm
// the current is at most about 2.6 mA.
// The levels below assume VDD = 5 V (with USB power they are a few percent lower).

#include <Wire.h>
#include <AnalogMimic.h>

#define PROFILE_SCOPE 0
#define PROFILE_LED   1
#define PROFILE PROFILE_LED   // <- choose

Mimic0x mimic(MIMIC_VDD_5V);

#if PROFILE == PROFILE_SCOPE
const float FREQ_HZ = 100.0f;       // oscillator frequency
const float CENTER_V = 2.5f;        // centre of the waveforms
const float AMPL_V = 1.5f;          // peak amplitude (1.0 - 4.0 V)
const float WHITE_CENTER_V = 2.5f;
const float WHITE_AMPL_V = 1.5f;
const float PINK_CENTER_V = 2.5f;
const float PINK_AMPL_V = 1.5f;
const uint8_t PINK_N = 0;           // decimation for the pink noise
const uint8_t WHITE_N = 0;          // decimation for the white noise
const unsigned long STEP_MS = 2000;
const uint8_t PINK_STEPS = 1;      // length of the pink noise step in STEP_MS
#else
const float FREQ_HZ = 1.0f;
const float CENTER_V = 2.8f;        // red LED: about 1.8 V forward voltage -> 1.3 - 4.3 V
const float AMPL_V = 1.5f;
const float WHITE_CENTER_V = 2.8f;  // flickering light
const float WHITE_AMPL_V = 1.5f;
const float PINK_CENTER_V = 3.2f;   // candle: dips across the LED threshold (about 1.8 V)
const float PINK_AMPL_V = 2.5f;     // the pink rms is amplitude / 3 (white: / sqrt 3): larger here
const uint8_t PINK_N = 9;           // pink noise from about 0.05 Hz up: a flickering candle
const uint8_t WHITE_N = 15;         // about 6 new random levels per second, interpolated
const unsigned long STEP_MS = 6000;
const uint8_t PINK_STEPS = 2;      // the pink noise is slow: twice as long
#endif

const float VDD_V = 5.0f;

// Constant voltage: a staircase, the levels share one step
#if PROFILE == PROFILE_SCOPE
const float CONST_LEVELS_V[] = {1.0f, 2.0f, 3.0f, 4.0f};
#else
const float CONST_LEVELS_V[] = {2.0f, 2.6f, 3.4f, 4.4f};  // dim to bright
#endif
const int NUM_CONST = sizeof(CONST_LEVELS_V) / sizeof(CONST_LEVELS_V[0]);

// Restores the settings that some steps change.
void resetCommon(float center) {
  mimic.setDecimation(0);
  mimic.setOutputInverted(false);
  mimic.setVref(center);
}

void stepConstant() {
  resetCommon(CENTER_V);
  for (int i = 0; i < NUM_CONST; i++) {
    mimic.setConstantVoltage(CONST_LEVELS_V[i]);
    delay(STEP_MS / NUM_CONST);
  }
}
void stepSquare()   { resetCommon(CENTER_V); mimic.setOscillator(FREQ_HZ, AMPL_V, MIMIC_OSC_WAVE_SQUARE); }
void stepSine()     { resetCommon(CENTER_V); mimic.setOscillator(FREQ_HZ, AMPL_V, MIMIC_OSC_WAVE_SINE); }
void stepTriangle() { resetCommon(CENTER_V); mimic.setOscillator(FREQ_HZ, AMPL_V, MIMIC_OSC_WAVE_TRIANGLE); }
void stepSawUp()    { resetCommon(CENTER_V); mimic.setOscillator(FREQ_HZ, AMPL_V, MIMIC_OSC_WAVE_SAWTOOTH); }
// Falling sawtooth: the output is inverted (VDD - out), so the centre is set to VDD - CENTER_V.
void stepSawDown()  {
  resetCommon(VDD_V - CENTER_V);
  mimic.setOscillator(FREQ_HZ, AMPL_V, MIMIC_OSC_WAVE_SAWTOOTH);
  mimic.setOutputInverted(true);
}
void stepPink()     { resetCommon(PINK_CENTER_V); mimic.setNoise(PINK_AMPL_V, MIMIC_NOISE_PINK); mimic.setDecimation(PINK_N); }
void stepWhite()    { resetCommon(WHITE_CENTER_V); mimic.setNoise(WHITE_AMPL_V, MIMIC_NOISE_WHITE); mimic.setDecimation(WHITE_N); }

struct Step {
  const char *caption;
  void (*run)();
  uint8_t steps;  // length in STEP_MS
};

const Step STEPS[] = {
  {"Constant voltage", stepConstant, 1},
  {"Square", stepSquare, 1},
  {"Sine", stepSine, 1},
  {"Triangle", stepTriangle, 1},
  {"Sawtooth: slow rise, sudden fall", stepSawUp, 1},
  {"Sawtooth: sudden rise, slow fall", stepSawDown, 1},
  {"White noise", stepWhite, 1},
  {"Pink noise", stepPink, PINK_STEPS},
};
const int NUM_STEPS = sizeof(STEPS) / sizeof(STEPS[0]);

void setup() {
  Serial.begin(115200);
  Wire.begin();
  delay(2000);  // time to open the serial monitor
  if (!mimic.begin(&Wire)) {
    Serial.println("Analog Mimic not found");
    while (1);
  }
  Serial.print("analog_blink: start, profile ");
  Serial.println(PROFILE == PROFILE_SCOPE ? "SCOPE" : "LED");
}

void loop() {
  for (int i = 0; i < NUM_STEPS; i++) {
    unsigned long t0 = millis();
    STEPS[i].run();
    Serial.print(t0);
    Serial.print(" ms  ");
    Serial.print(i + 1);
    Serial.print("/");
    Serial.print(NUM_STEPS);
    Serial.print("  ");
    Serial.println(STEPS[i].caption);
    while (millis() - t0 < STEP_MS * STEPS[i].steps) {
    }
  }
}
