# SPDX-License-Identifier: MIT
"""Lock-in by heterodyne: the module multiplies the signal (from A0, f_sig) by its own
reference sine (f_ref = f_sig + df); the RC low-pass keeps the difference frequency df,
whose amplitude is half the signal amplitude."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import schemdraw.dsp as dsp  # noqa: E402

with setup_drawing(show=False) as d:
    d.add(elm.Dot(open=True).at((0, 0)))
    d.add(elm.Label().at((-0.3, 0)).label("signal\nf_sig (A0)", halign="right"))
    d.add(dsp.Arrow().at((0, 0)).right(2.0))
    mx = d.add(dsp.Mixer().anchor("W"))
    d.add(elm.Line().at(mx.S).down(1.0))
    osc = d.add(dsp.Oscillator().right().anchor("N"))
    d.add(elm.Label().at((osc.E[0] + 0.3, osc.E[1])).label("reference\nf_ref = f_sig + Δf", halign="left"))
    d.add(dsp.Arrow().at(mx.E).right(3.2))
    d.add(elm.Dot().label("AOUT", loc="top"))
    d.add(elm.Resistor().right().label("10 kΩ"))
    d.add(elm.Dot())
    n = d.here
    d.add(elm.Line().right(1.2))
    d.add(elm.Dot(open=True))
    d.add(elm.Label().at((d.here[0] + 0.3, d.here[1])).label("CH2 (A2)\nΔf only", halign="left"))
    d.add(elm.Capacitor().at(n).down().label("1 µF", loc="bottom"))
    d.add(elm.Ground())
    x0, x1 = mx.W[0] - 0.4, mx.E[0] + 3.2
    y0, y1 = osc.S[1] - 0.4, mx.N[1] + 0.5
    for a, b in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        d.add(elm.Line().at(a).to(b).linestyle("--").linewidth(1.0))
    d.add(elm.Label().at(((x0 + x1) / 2, y1 + 0.35)).label("Mimic (ring modulator)"))
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
