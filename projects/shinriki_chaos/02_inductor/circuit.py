# SPDX-License-Identifier: MIT
"""Measuring the inductor made with a Mimic (inverted integrator -> R back to the node),
with C from the node to GND, driven by the generator through Rs."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import schemdraw.dsp as dsp  # noqa: E402

with setup_drawing(show=False) as d:
    d.add(elm.Dot(open=True).label("A0 (generator)", loc="left"))
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot().label("CH1 (A1)", loc="top"))
    d.add(elm.Line().right(0.5))
    d.add(elm.Resistor().right().label("Rs 1 kΩ"))
    d.add(elm.Line().right(0.5))
    d.add(elm.Dot().label("CH2 (A2)", loc="top"))
    node = d.here
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot().label("AIN", loc="top"))
    d.add(elm.Line().right(0.75))
    d.add(dsp.Amp().right().label("Mimic (integrator, inverted)", loc="top", ofst=(0, 0.15)))
    d.add(elm.Line().right(1.0))
    d.add(elm.Dot().label("AOUT", loc="top"))
    d.add(elm.Line().down(2.5))
    d.add(elm.Resistor().left().tox(node[0] + 1.5).label("1.2 kΩ + 470 Ω (inside) = R", loc="bottom", ofst=0.7))
    d.add(elm.Line().left().tox(node[0]))
    d.add(elm.Line().up().toy(node[1]))
    d.add(elm.Line().at((node[0], node[1] - 2.5)).left(1.5))
    d.add(elm.Capacitor().down().label("C 1 µF", loc="bottom"))
    d.add(elm.Ground())
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
