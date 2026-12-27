# SPDX-License-Identifier: MIT
"""Wiring of the PLL, laid out like the block diagram (circuit.svg): Mimic B (0x41) as
phase comparator 1 (XOR) on the left, the RC loop filter in the middle, Mimic A (0x40)
as the VCO on the right, and the feedback from the VCO to the comparator along the
bottom through 100 kOhm.

The modules are drawn mirrored (AIN on the left, AOUT on the right) so that the signal
goes from left to right; the pins are the same as on mimic0x(). Not drawn: VCC, GND,
SDA and SCL of both modules go to 5V, GND, SDA and SCL of the UNO R4.
"""
import sys
import pathlib

PARTS = (pathlib.Path(__file__).resolve().parents[4]
         / "analog-mimic-arduino" / "extras" / "schematics")
sys.path.insert(0, str(PARTS))
from mimic_parts import setup_drawing, PIN_SPACING  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

GRAY = "#666666"


def mimic0x_mirrored(label):
    """mimic0x() with the sides swapped: AIN, V, GND on the left; AOUT, SCL, SDA, GND,
    VCC on the right (from the bottom)."""
    pins = [
        elm.IcPin(name="AOUT", side="right", anchorname="AOUT"),
        elm.IcPin(name="SCL", side="right", anchorname="SCL"),
        elm.IcPin(name="SDA", side="right", anchorname="SDA"),
        elm.IcPin(name="GND", side="right", anchorname="GND"),
        elm.IcPin(name="VCC", side="right", anchorname="VCC"),
        elm.IcPin(name="GND", side="left", anchorname="GND_S", slot="2/5"),
        elm.IcPin(name="V", side="left", anchorname="V", slot="3/5"),
        elm.IcPin(name="AIN", side="left", anchorname="AIN", slot="4/5"),
    ]
    return elm.Ic(pins=pins, pinspacing=PIN_SPACING, edgepadW=1.0, edgepadH=0.5,
                  leadlen=0.5).label(label, loc="top", fontsize=13)


with setup_drawing(show=False) as d:
    b = d.add(mimic0x_mirrored("Mimic B (0x41)\nphase comparator 1 (XOR)").at((0, 0)))
    # A: its AIN level with the AOUT of B, after the loop filter
    a = d.add(mimic0x_mirrored("Mimic A (0x40)\nVCO").anchor("AIN").at((b.AOUT[0] + 8.0, b.AOUT[1])))

    # input: A0 -> 100 kOhm -> mixing node -> AIN of B
    m = (b.AIN[0] - 1.2, b.AIN[1])
    d.add(elm.Line().at(b.AIN).to(m))
    d.add(elm.Dot().at(m))
    d.add(elm.Resistor().at(m).left(3.0).label("100 kΩ"))
    d.add(elm.Dot(open=True).label("A0 (input)", loc="left"))

    # loop filter between B and A: AOUT of B -> 10 kOhm -> control node -> AIN of A
    d.add(elm.Line().at(b.AOUT).right(0.5))
    d.add(elm.Resistor().right(3.0).label("10 kΩ"))
    d.add(elm.Dot())
    f = d.here
    d.add(elm.Line().tox(a.AIN[0]))
    d.add(elm.Capacitor().at(f).down(1.6))
    d.add(elm.Label().at((f[0] + 0.35, f[1] - 0.8)).label("1 µF", halign="left"))
    d.add(elm.Ground())
    d.add(elm.Line().at(f).up(1.4))
    d.add(elm.Dot(open=True).label("A2 (CH2)\ncontrol voltage", loc="top"))

    # VCO output: to A1, and back to the mixing node along the bottom through 100 kOhm
    xo = a.AOUT[0] + 1.2
    d.add(elm.Line().at(a.AOUT).tox(xo))
    d.add(elm.Dot())
    o = d.here
    d.add(elm.Line().right(1.2))
    d.add(elm.Dot(open=True).label("A1 (CH1)\noutput", loc="right"))
    yb = min(b.AOUT[1], a.AOUT[1]) - 3.6
    d.add(elm.Line().at(o).toy(yb))
    xr = (m[0] + xo) / 2 + 2.0
    d.add(elm.Line().tox(xr))
    d.add(elm.Resistor().left(3.0).label("100 kΩ", loc="bottom"))
    d.add(elm.Line().tox(m[0]))
    d.add(elm.Line().toy(m[1]))

    d.add(elm.Label().at(((m[0] + xo) / 2, yb - 1.4)).label(
        "Mimic A, B: VCC, GND, SDA, SCL to 5V, GND, SDA, SCL of the UNO R4 (modules drawn mirrored)",
        fontsize=10, color=GRAY))
    out = pathlib.Path(__file__).with_name("schematic.svg")
    d.save(str(out))
print("wrote", out)
