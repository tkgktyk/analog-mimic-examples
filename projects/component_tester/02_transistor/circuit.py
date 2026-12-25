# SPDX-License-Identifier: MIT
"""Transistor tester: the base is driven by A0 (V_A0) through R_B = 100 kOhm, the
collector by the module (Voc behind its 470 ohm output resistor); the emitter is at
GND. CH1 (A1) reads the base, CH2 (A2) the collector."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

with setup_drawing(show=False) as d:
    q = d.add(elm.BjtNpn(circle=True).right())
    yg = q.emitter[1] - 0.6
    d.add(elm.Line().at(q.emitter).toy(yg))
    d.add(elm.Ground())

    # collector: the module, Voc behind its 470 ohm
    d.add(elm.Line().at(q.collector).up(0.8))
    d.add(elm.Dot().label("C", loc="left"))
    nc = d.here
    d.add(elm.Line().right(1.2))
    d.add(elm.Dot(open=True).label("CH2 (A2)", loc="right"))
    d.add(elm.Line().at(nc).up(1.0))
    d.add(elm.Line().right(3.4))
    r8 = d.add(elm.Resistor().right(3).label("470 Ω"))
    xs = r8.end[0]
    d.add(elm.Line().at((xs, yg)).up(0.3))
    src = d.add(elm.SourceV().up().label("Voc\n(set value)", loc="bottom", ofst=0.3))
    d.add(elm.Line().toy(r8.end[1]))
    d.add(elm.Ground().at((xs, yg)))
    # dashed box: the module
    x0, x1 = r8.start[0] - 0.4, xs + 2.6
    y0, y1 = yg + 0.1, r8.end[1] + 0.9
    for a, b in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        d.add(elm.Line().at(a).to(b).linestyle("--").linewidth(1.0))
    d.add(elm.Label().at(((x0 + x1) / 2, y1 + 0.35)).label("Mimic"))

    # base: A0 (V_A0) through R_B
    d.add(elm.Line().at(q.base).left(1.0))
    d.add(elm.Dot().label("B", loc="top"))
    nb = d.here
    d.add(elm.Line().down(1.0))
    d.add(elm.Dot(open=True).label("CH1 (A1)", loc="bottom"))
    rb = d.add(elm.Resistor().at(nb).left(3).label("R_B 100 kΩ"))
    d.add(elm.Line().at(rb.end).down(0.4))
    d.add(elm.SourceV().down().reverse().label("V_A0\n(A0)", loc="top", ofst=0.3))
    d.add(elm.Ground())
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
