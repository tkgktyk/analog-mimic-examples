# SPDX-License-Identifier: MIT
"""Shinriki circuit made with two Mimics: node 1 (C1, negative resistor Mimic A), node 2 (C2,
inductor Mimic B), and two diodes in antiparallel between the nodes (design values)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import schemdraw.dsp as dsp  # noqa: E402


def loop(d, x, y, name):
    # Mimic from the node at (x, y): AIN up, output back down through 1.2 kOhm
    d.add(elm.Line().at((x, y)).up(1.8))
    d.add(elm.Line().right(0.6))
    d.add(dsp.Amp().right().label(name, loc="top", ofst=(0, 0.15)))
    d.add(elm.Line().right(0.6))
    top = d.here
    d.add(elm.Line().down(1.8))
    d.add(elm.Resistor().left().tox(x).label("1.2 kΩ", loc="top"))
    return top


with setup_drawing(show=False) as d:
    x1, x2, y = 0.0, 9.0, 0.0
    loop(d, x1, y + 2.0, "Mimic A 0x40 (gain G)")
    loop(d, x2, y + 2.0, "Mimic B 0x41 (L)")
    d.add(elm.Line().at((x1, y + 2.0)).down(2.0))
    d.add(elm.Line().at((x2, y + 2.0)).down(2.0))
    d.add(elm.Dot().at((x1, y)).label("node 1: CH1 (A1)", loc="left"))
    d.add(elm.Dot().at((x2, y)).label("node 2: CH2 (A2)", loc="right"))
    # diodes in antiparallel
    d.add(elm.Line().at((x1, y)).right(2.0))
    a = d.here
    d.add(elm.Line().up(0.8))
    d.add(elm.Diode().right(5.0).label("D1 1N4148", loc="top"))
    d.add(elm.Line().down(0.8))
    d.add(elm.Line().at(a).down(0.8))
    d.add(elm.Diode().right(5.0).reverse().label("D2 1N4148", loc="top", ofst=-0.9))
    d.add(elm.Line().up(0.8))
    d.add(elm.Line().right().tox(x2))
    # capacitors
    d.add(elm.Line().at((x1, y)).down(2.0))
    d.add(elm.Capacitor().down().label("C1 0.33 µF", loc="bottom"))
    d.add(elm.Ground())
    d.add(elm.Line().at((x2, y)).down(2.0))
    d.add(elm.Capacitor().down().label("C2 1 µF", loc="bottom"))
    d.add(elm.Ground())
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
