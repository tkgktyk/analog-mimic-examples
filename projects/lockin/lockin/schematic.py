# SPDX-License-Identifier: MIT
"""Wiring of the lock-in (heterodyne) example: Arduino UNO R4 with the MimicLab sketch,
one Analog Mimic as a ring modulator (multiplier with its own reference sine), and an
RC low-pass filter.

A0 (the signal) goes to AIN and to A1 (CH1); AOUT -> 10 kOhm -> the output node ->
1 uF -> GND; A2 (CH2) reads the output node.
"""
import sys
import pathlib

PARTS = (pathlib.Path(__file__).resolve().parents[4]
         / "analog-mimic-arduino" / "extras" / "schematics")
sys.path.insert(0, str(PARTS))
from mimic_parts import setup_drawing, mimic0x, PIN_SPACING  # noqa: E402
import schemdraw.elements as elm  # noqa: E402


def uno_r4_lockin(label="Arduino UNO R4 (MimicLab)"):
    """UNO R4 with the pins used here. From the bottom: A0, A1, A2, SCL, SDA, GND, 5V;
    A2 to 5V are level with AOUT, SCL, SDA, GND, VCC of mimic0x()."""
    names = [("A0", "A0 (signal)"), ("A1", "A1 (CH1)"), ("A2", "A2 (CH2)"),
             ("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "5V")]
    pins = [elm.IcPin(name=text, side="right", anchorname=a) for a, text in names]
    return elm.Ic(pins=pins, pinspacing=PIN_SPACING, edgepadW=1.0, edgepadH=0.5,
                  leadlen=0.5).label(label, loc="top", fontsize=13)


with setup_drawing(show=False) as d:
    uno = d.add(uno_r4_lockin())
    m = d.add(mimic0x("Mimic01 (ring modulator)").anchor("SCL").at((uno.SCL[0] + 8, uno.SCL[1])))
    for a, b in [("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "VCC")]:
        d.add(elm.Wire("-").at(getattr(uno, a)).to(getattr(m, b)))

    # RC low-pass from AOUT; the output node goes to A2
    xn = m.AOUT[0] - 2.2
    d.add(elm.Resistor().at(m.AOUT).left().tox(xn).label("10 kΩ"))
    d.add(elm.Dot())
    nout = d.here
    d.add(elm.Capacitor().down().label("1 µF", loc="bottom"))
    d.add(elm.Ground())
    d.add(elm.Line().at(nout).to(uno.A2))

    # A0 to AIN (over the module) and to A1
    d.add(elm.Line().at(uno.A0).right(1.0))
    d.add(elm.Dot())
    n0 = d.here
    d.add(elm.Line().at(uno.A1).tox(n0[0]))
    d.add(elm.Line().toy(n0[1]))
    yb = uno.A0[1] - 2.0
    d.add(elm.Line().at(n0).toy(yb))
    xr = m.AIN[0] + 1.2
    d.add(elm.Line().tox(xr))
    d.add(elm.Line().toy(m.AIN[1]))
    d.add(elm.Line().tox(m.AIN[0]))

    out = pathlib.Path(__file__).with_name("schematic.svg")
    d.save(str(out))
print("wrote", out)
