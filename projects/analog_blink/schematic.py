# SPDX-License-Identifier: MIT
"""Wiring of analog_blink: Arduino UNO R4, one Analog Mimic and an LED on its output.

The module makes the signal itself, so its input (AIN) is not used.
"""
import sys
import pathlib

# The parts come from the Arduino library (the working copy next to this repository)
PARTS = (pathlib.Path(__file__).resolve().parents[3]
         / "analog-mimic-arduino" / "extras" / "schematics")
sys.path.insert(0, str(PARTS))
from mimic_parts import setup_drawing, mimic0x, uno_r4  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

with setup_drawing(show=False) as d:
    uno = d.add(uno_r4(extra_pins=()))
    m = d.add(mimic0x("Mimic01").anchor("SCL").at((uno.SCL[0] + 6, uno.SCL[1])))
    for a, b in [("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "VCC")]:
        d.add(elm.Wire("-").at(getattr(uno, a)).to(getattr(m, b)))

    # Output: AOUT -> 510 ohm -> LED -> GND, under the module
    x = m.AOUT[0] - 1.0
    d.add(elm.Line().at(m.AOUT).to((x, m.AOUT[1])))
    d.add(elm.Resistor().down().label("510 Ω", loc="bottom"))
    d.add(elm.LED().down().label("LED (red)", loc="bottom"))
    d.add(elm.Ground())

    out = pathlib.Path(__file__).with_suffix(".svg")
    d.save(str(out))
print("wrote", out)
