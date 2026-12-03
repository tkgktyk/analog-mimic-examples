# SPDX-License-Identifier: MIT
"""Series RLC circuit, four ways: the element whose voltage is the output is put at
the bottom (the same current flows through all, so the order does not matter)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

PART = {"R": elm.Resistor, "L": elm.Inductor2, "C": elm.Capacitor}


def draw(name, series, shunt):
    """series: elements from Vin to the output; shunt: elements from the output down to ground."""
    with setup_drawing(show=False) as d:
        d.add(elm.Dot(open=True).label("Vin", loc="left"))
        for p in series:
            d.add(PART[p]().right().label(p))
        d.add(elm.Dot())
        node = d.here
        d.add(elm.Line().right(1.0))
        d.add(elm.Dot(open=True).label("Vout", loc="right"))
        d.add(PART[shunt[0]]().at(node).down().label(shunt[0], loc="bottom"))
        for p in shunt[1:]:
            d.add(PART[p]().down().label(p, loc="bottom"))
        d.add(elm.Ground())
        d.save(str(pathlib.Path(__file__).with_name(name)))
    print("wrote", name)


draw("circuit_c.svg", "RL", "C")    # voltage of C: low-pass
draw("circuit_r.svg", "LC", "R")    # voltage of R: band-pass
draw("circuit_l.svg", "RC", "L")    # voltage of L: high-pass
draw("circuit_lc.svg", "R", "LC")   # voltage of L and C: notch
