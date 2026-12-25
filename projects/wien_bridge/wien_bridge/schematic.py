# SPDX-License-Identifier: MIT
"""Wiring of the Wien bridge oscillator: Arduino UNO R4 with the MimicLab sketch, one
Analog Mimic as a non-inverting amplifier (gain G), and two RC pairs.

AOUT -> series R and C -> AIN (the input node); the input node -> R and C in parallel
-> the signal ground made by A0 (DC, about 2.5 V). A1 (CH1) reads the input node, A2
(CH2) reads AOUT.
"""
import sys
import pathlib

PARTS = (pathlib.Path(__file__).resolve().parents[4]
         / "analog-mimic-arduino" / "extras" / "schematics")
sys.path.insert(0, str(PARTS))
from mimic_parts import setup_drawing, mimic0x, PIN_SPACING  # noqa: E402
import schemdraw.elements as elm  # noqa: E402


def uno_r4_wien(label="Arduino UNO R4 (MimicLab)"):
    """UNO R4 with the pins used here. From the bottom: A0, A1, A2, SCL, SDA, GND, 5V;
    A2 to 5V are level with AOUT, SCL, SDA, GND, VCC of mimic0x()."""
    names = [("A0", "A0 (DC)"), ("A1", "A1 (CH1)"), ("A2", "A2 (CH2)"),
             ("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "5V")]
    pins = [elm.IcPin(name=text, side="right", anchorname=a) for a, text in names]
    return elm.Ic(pins=pins, pinspacing=PIN_SPACING, edgepadW=1.0, edgepadH=0.5,
                  leadlen=0.5).label(label, loc="top", fontsize=13)


with setup_drawing(show=False) as d:
    uno = d.add(uno_r4_wien())
    m = d.add(mimic0x("Mimic01 (gain G)").anchor("SCL").at((uno.SCL[0] + 7, uno.SCL[1])))
    for a, b in [("SCL", "SCL"), ("SDA", "SDA"), ("GND", "GND"), ("5V", "VCC"), ("A2", "AOUT")]:
        d.add(elm.Wire("-").at(getattr(uno, a)).to(getattr(m, b)))

    # series R and C from AOUT, under the module, to the right side
    xa = m.AOUT[0] - 1.2
    d.add(elm.Dot().at((xa, m.AOUT[1])))
    y1 = uno.A0[1] - 1.6
    d.add(elm.Line().at((xa, m.AOUT[1])).toy(y1))
    d.add(elm.Resistor().right().label("10 kΩ", loc="bottom"))
    d.add(elm.Capacitor().right().label("1 µF", loc="bottom"))
    d.add(elm.Line().right(1.0))
    d.add(elm.Dot())
    nin = d.here
    # the input node up to AIN
    xin = m.AIN[0] + 1.5
    d.add(elm.Line().tox(xin))
    d.add(elm.Dot())
    d.add(elm.Line().toy(m.AIN[1]))
    d.add(elm.Line().tox(m.AIN[0]))
    # parallel R and C from the input node down to the signal ground (A0)
    d.add(elm.Line().at(nin).down(0.6))
    top = d.here
    d.add(elm.Line().at(top).left(1.0))
    rp = d.add(elm.Resistor().down().label("10 kΩ", loc="top"))
    d.add(elm.Line().right(1.0))
    d.add(elm.Line().at(top).right(1.0))
    d.add(elm.Capacitor().down().label("1 µF", loc="bottom"))
    d.add(elm.Line().left(1.0))
    d.add(elm.Dot())
    gnd_sig = d.here
    d.add(elm.Line().down(0.8))
    d.add(elm.Line().tox(uno.A0[0] + 1.0))
    d.add(elm.Line().toy(uno.A0[1]))
    d.add(elm.Line().tox(uno.A0[0]))
    d.add(elm.Label().at(((gnd_sig[0] + uno.A0[0] + 1.0) / 2, gnd_sig[1] - 1.15)).label("signal ground: A0 at about 2.5 V (DC)"))
    # A1 reads the input node: drawn as two labelled terminals (no long wire across)
    d.add(elm.Line().at(uno.A1).right(1.4))
    d.add(elm.Dot(open=True).label("to the input node", loc="right", fontsize=11))
    d.add(elm.Line().at((xin, nin[1])).right(1.0))
    d.add(elm.Dot(open=True).label("A1 (CH1)", loc="right"))

    out = pathlib.Path(__file__).with_name("schematic.svg")
    d.save(str(out))
print("wrote", out)
