# SPDX-License-Identifier: MIT
"""Voltage divider (R1, R2) and coupling capacitor (C, R), each with a voltage follower.
The lower end goes to Vref, the voltage that the module uses as the signal ground."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402


def follower(d, node):
    """A voltage follower from node to Vout."""
    d.add(elm.Line().at(node).right(0.75))
    op = d.add(elm.Opamp(leads=True).anchor("in2").right())
    d.add(elm.Line().at(op.out).right(0.75))
    out = d.here
    d.add(elm.Dot(open=True).label("Vout", loc="right"))
    d.add(elm.Line().at(op.in1).up(1.0))
    d.add(elm.Line().tox(out[0] - 0.375))
    d.add(elm.Line().toy(op.out))
    d.add(elm.Dot().at((out[0] - 0.375, op.out[1])))


def draw(name, series, series_label, shunt, shunt_label):
    with setup_drawing(show=False) as d:
        d.add(elm.Dot(open=True).label("Vin", loc="left"))
        d.add(series().right().label(series_label))
        d.add(elm.Dot())
        node = d.here
        follower(d, node)
        d.add(shunt().at(node).down().label(shunt_label, loc="bottom"))
        d.add(elm.Dot(open=True).label("Vref", loc="right"))
        d.save(str(pathlib.Path(__file__).with_name(name)))
    print("wrote", name)


draw("circuit.svg", elm.Resistor, "R1", elm.Resistor, "R2")
draw("circuit_cr.svg", elm.Capacitor, "C", elm.Resistor, "R")
