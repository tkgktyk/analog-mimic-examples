# SPDX-License-Identifier: MIT
"""Negative-resistance oscillator: C, a negative resistor (Mimic A) and an inductor (Mimic B)
on one node. CH2 is the node, CH1 the output pin of Mimic B."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import schemdraw.dsp as dsp  # noqa: E402


def loop(d, y, name, label_out=None):
    # Mimic from the node bus (x = 0) at height y, its output back through R to the bus at y - 2
    d.add(elm.Line().at((0, y)).right(1.5))
    d.add(elm.Dot().label("AIN", loc="top"))
    d.add(elm.Line().right(0.75))
    d.add(dsp.Amp().right().label(name, loc="top", ofst=(0, 0.15)))
    d.add(elm.Line().right(1.0))
    d.add(elm.Dot().label("AOUT", loc="top"))
    if label_out:
        d.add(elm.Label().at(d.here).label(label_out, loc="right", ofst=(0.2, -0.6)))
    d.add(elm.Line().down(2.0))
    d.add(elm.Resistor().left().tox(1.5).label("1.2 kΩ", loc="top"))
    d.add(elm.Line().left().tox(0))
    d.add(elm.Dot())


with setup_drawing(show=False) as d:
    loop(d, 0, "Mimic A 0x40 (gain G)")
    loop(d, -4.0, "Mimic B 0x41 (integrator, inverted)", "CH1 (A1)")
    d.add(elm.Line().at((0, 0)).down(6.0))
    d.add(elm.Dot().at((0, 0)))
    d.add(elm.Line().at((0, 0)).left(1.0))
    d.add(elm.Dot().label("node: CH2 (A2)", loc="top"))
    d.add(elm.Line().left(1.0))
    d.add(elm.Capacitor().down().label("C 1 µF", loc="bottom"))
    d.add(elm.Ground())
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
