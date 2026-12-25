# SPDX-License-Identifier: MIT
"""Wiring of the transistor tester (02): Arduino UNO R4 with the MimicLab sketch, one
Analog Mimic, an NPN transistor and a 100 kOhm base resistor.

Common emitter: A0 (DAC) drives the base through 100 kOhm and A1 (CH1) reads the base;
the module drives the collector through its 470 ohm output resistor and A2 (CH2) reads
the collector (AOUT). The module input AIN is not used.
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
    """UNO R4 with the pins of the tester. From the bottom: A0, A1, A2, SCL, SDA, GND,
    5V; A2 to 5V are level with AOUT, SCL, SDA, GND, VCC of mimic0x()."""
    names = [("A0", "A0 (DAC)"), ("A1", "A1 (CH1)"), ("A2", "A2 (CH2)"),
             ("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "5V")]
    pins = [elm.IcPin(name=text, side="right", anchorname=a) for a, text in names]
    return elm.Ic(pins=pins, pinspacing=PIN_SPACING, edgepadW=1.0, edgepadH=0.5,
                  leadlen=0.5).label(label, loc="top", fontsize=13)


with setup_drawing(show=False) as d:
    uno = d.add(uno_r4_tester())
    m = d.add(mimic0x("Mimic01").anchor("SCL").at((uno.SCL[0] + 7, uno.SCL[1])))
    for a, b in [("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "VCC"), ("A2", "AOUT")]:
        d.add(elm.Wire("-").at(getattr(uno, a)).to(getattr(m, b)))

    # NPN under the module: collector from AOUT, emitter to GND
    xc = m.AOUT[0] - 1.5
    d.add(elm.Dot().at((xc, m.AOUT[1])))
    q = d.add(elm.BjtNpn(circle=True).right().anchor("collector").at((xc, m.AOUT[1] - 2.2))
              .label("NPN\n(2N5550, 2SC945)", loc="right", ofst=0.3))
    d.add(elm.Line().at((xc, m.AOUT[1])).to(q.collector))
    d.add(elm.Ground().at(q.emitter))

    # base: A0 -> 100 kOhm -> B, and A1 reads B
    yb = q.base[1]
    d.add(elm.Line().at(uno.A0).tox(uno.A0[0] + 1.0))
    d.add(elm.Line().toy(yb))
    rb = d.add(elm.Resistor().right().tox(q.base[0] - 1.2).label("100 kΩ"))
    d.add(elm.Dot())
    nb = d.here
    d.add(elm.Line().to(q.base))
    d.add(elm.Line().at(uno.A1).tox(nb[0]))
    d.add(elm.Line().toy(yb))

    out = pathlib.Path(__file__).with_name("schematic.svg")
    d.save(str(out))
print("wrote", out)
