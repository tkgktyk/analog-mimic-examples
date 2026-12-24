# SPDX-License-Identifier: MIT
"""Wiring of the two-terminal tester (01): Arduino UNO R4 with the MimicLab sketch, one
Analog Mimic, and the part under test from AOUT to GND.

The module drives the part through its 470 ohm output resistor; A1 (CH1) reads AOUT.
A0 and A2 are not used, nor the module input AIN.
"""
import sys
import pathlib

# The parts come from the Arduino library (the working copy next to this repository)
PARTS = (pathlib.Path(__file__).resolve().parents[4]
         / "analog-mimic-arduino" / "extras" / "schematics")
sys.path.insert(0, str(PARTS))
from mimic_parts import setup_drawing, mimic0x, PIN_SPACING  # noqa: E402
import schemdraw.elements as elm  # noqa: E402


def uno_r4_tester(label="Arduino UNO R4 (MimicLab)"):
    """UNO R4 with the pins of the tester. From the bottom: A1, SCL, SDA, GND, 5V,
    level with AOUT, SCL, SDA, GND, VCC of mimic0x()."""
    names = [("A1", "A1 (CH1)"), ("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "5V")]
    pins = [elm.IcPin(name=text, side="right", anchorname=a) for a, text in names]
    return elm.Ic(pins=pins, pinspacing=PIN_SPACING, edgepadW=1.0, edgepadH=0.5,
                  leadlen=0.5).label(label, loc="top", fontsize=13)


with setup_drawing(show=False) as d:
    uno = d.add(uno_r4_tester())
    m = d.add(mimic0x("Mimic01").anchor("SCL").at((uno.SCL[0] + 6, uno.SCL[1])))
    for a, b in [("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "VCC"), ("A1", "AOUT")]:
        d.add(elm.Wire("-").at(getattr(uno, a)).to(getattr(m, b)))

    # The part under test, from AOUT to GND, under the module
    x = m.AOUT[0] - 1.0
    d.add(elm.Dot().at((x, m.AOUT[1])))
    d.add(elm.Line().at((x, m.AOUT[1])).down(0.5))
    d.add(elm.ResistorIEC().down().label("part under test\n(R, C or diode)", loc="bottom", ofst=0.2))
    d.add(elm.Ground())

    out = pathlib.Path(__file__).with_suffix(".svg")
    d.save(str(out))
print("wrote", out)
