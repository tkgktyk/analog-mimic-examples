# SPDX-License-Identifier: MIT
"""RC ladder of two stages, without and with a buffer between them, and the CR ladder."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402


def follower(d, node, label=None):
    """A voltage follower from node; returns the output point."""
    d.add(elm.Line().at(node).right(0.75))
    op = d.add(elm.Opamp(leads=True).anchor("in2").right())
    d.add(elm.Line().at(op.out).right(0.75))
    out = d.here
    if label:
        d.add(elm.Dot(open=True).label(label, loc="right"))
    d.add(elm.Line().at(op.in1).up(1.0))
    d.add(elm.Line().tox(out[0] - 0.375))
    d.add(elm.Line().toy(op.out))
    d.add(elm.Dot().at((out[0] - 0.375, op.out[1])))
    return out


def stage(d, start, series, series_label, shunt, shunt_label):
    """series element to the right from start, shunt element down to ground; returns the node."""
    d.add(series().at(start).right().label(series_label))
    d.add(elm.Dot())
    node = d.here
    d.add(shunt().at(node).down().label(shunt_label, loc="bottom"))
    d.add(elm.Ground())
    return node


def ladder(name, series, shunt, labels, buffered):
    with setup_drawing(show=False) as d:
        d.add(elm.Dot(open=True).label("Vin", loc="left"))
        n1 = stage(d, d.here, series, labels[0], shunt, labels[1])
        if buffered:
            n1 = follower(d, n1)
        n2 = stage(d, n1, series, labels[2], shunt, labels[3])
        follower(d, n2, "Vout")
        d.save(str(pathlib.Path(__file__).with_name(name)))
    print("wrote", name)


ladder("circuit.svg", elm.Resistor, elm.Capacitor, ["R1", "C1", "R2", "C2"], False)
ladder("circuit_buffer.svg", elm.Resistor, elm.Capacitor, ["R", "C", "R", "C"], True)
ladder("circuit_cr.svg", elm.Capacitor, elm.Resistor, ["C", "R", "C", "R"], False)
