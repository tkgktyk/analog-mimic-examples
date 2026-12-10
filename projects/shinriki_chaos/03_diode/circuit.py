# SPDX-License-Identifier: MIT
"""Measuring the I-V curve of the base-emitter junction of an NPN transistor
(base and collector connected), driven by the generator through Rs."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

with setup_drawing(show=False) as d:
    d.add(elm.Dot(open=True).label("A0 (generator)", loc="left"))
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot().label("CH1 (A1)", loc="top"))
    d.add(elm.Line().right(0.5))
    d.add(elm.Resistor().right().label("Rs 1 kΩ"))
    d.add(elm.Line().right(0.5))
    d.add(elm.Dot().label("CH2 (A2)", loc="top"))
    node = d.here
    d.add(elm.Line().right(1.0))
    d.add(elm.Dot())
    tap = d.here
    d.add(elm.Line().right(1.2))
    col = d.here
    q = d.add(elm.BjtNpn(circle=True).anchor("collector").at((col[0], col[1] - 1.0)).label("2N5550 / C945\n(B-C joined)", loc="right", ofst=(0.2, 0)))
    d.add(elm.Line().at(col).toy(q.collector))
    d.add(elm.Line().at(tap).down().toy(q.base))
    d.add(elm.Line().right().tox(q.base))
    d.add(elm.Line().at(q.emitter).down(0.5))
    d.add(elm.Ground())
    d.add(elm.Gap().at(col).right(4.0))  # room for the label
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
