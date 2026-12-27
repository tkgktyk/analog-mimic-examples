# SPDX-License-Identifier: MIT
"""PLL like the CD4046 with its phase comparator 1: an XOR phase comparator (Mimic B),
the external RC loop filter, and a VCO (Mimic A) whose square wave goes back to the
comparator. The dashed box is what is inside the CD4046; the RC is outside."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import schemdraw.dsp as dsp  # noqa: E402

with setup_drawing(show=False) as d:
    d.add(elm.Dot(open=True).at((0, 0)))
    d.add(elm.Label().at((-0.3, 0)).label("input\nf_in (A0)", halign="right"))
    d.add(dsp.Arrow().at((0, 0)).right(1.6))
    pc = d.add(dsp.Box(w=2.8, h=1.6).anchor("W").label("phase\ncomparator 1\n(XOR)\nMimic B", fontsize=10))
    vco = d.add(dsp.Box(w=2.4, h=1.6).at((pc.E[0] + 4.4, 0)).anchor("W").label("VCO\nMimic A", fontsize=10))
    # the loop filter, outside the IC
    yr = pc.S[1] - 1.6
    d.add(elm.Line().at(pc.E).right(0.6))
    d.add(elm.Line().toy(yr))
    d.add(elm.Resistor().right(2.6).label("10 kΩ"))
    d.add(elm.Dot())
    n = d.here
    d.add(elm.Capacitor().at(n).down(1.6))
    d.add(elm.Label().at((n[0] + 0.35, n[1] - 0.8)).label("1 µF", halign="left"))
    d.add(elm.Ground())
    d.add(elm.Line().at(n).tox(vco.W[0] - 0.6))
    d.add(elm.Line().toy(0))
    d.add(dsp.Arrow().tox(vco.W[0]))
    d.add(elm.Label().at((vco.W[0] - 0.3, yr - 0.1)).label("control voltage (A2)", halign="left", fontsize=10))
    d.add(elm.Line().at(vco.E).right(1.0))
    d.add(elm.Dot())
    o = d.here
    d.add(dsp.Arrow().right(1.2))
    d.add(elm.Dot(open=True))
    d.add(elm.Label().at((d.here[0] + 0.3, d.here[1])).label("output\nf_out = f_in\n(A1)", halign="left"))
    yf = yr - 3.4
    d.add(elm.Line().at(o).toy(yf))
    d.add(elm.Line().tox(pc.S[0]))
    d.add(dsp.Arrow().toy(pc.S[1]))
    # what is inside the CD4046
    x0, x1 = pc.W[0] - 0.4, vco.E[0] + 0.4
    y0, y1 = pc.S[1] - 0.4, pc.N[1] + 0.5
    for a, b in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        d.add(elm.Line().at(a).to(b).linestyle("--").linewidth(1.0))
    d.add(elm.Label().at(((x0 + x1) / 2, y1 + 0.35)).label("CD4046 (the loop filter is outside)"))
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
