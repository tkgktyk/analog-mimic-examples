# SPDX-License-Identifier: MIT
"""Wien bridge oscillator with Analog Mimic: the module is a non-inverting amplifier of
gain G (relative to the signal ground Vref); the series RC from its output and the
parallel RC to the signal ground feed 1/3 of the output back at f0 = 1/(2 pi R C)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import schemdraw.dsp as dsp  # noqa: E402

with setup_drawing(show=False) as d:
    nin = (4.0, 0.0)
    d.add(elm.Dot().at(nin).label("AIN (CH1)", loc="bottom", ofst=0.25))
    d.add(elm.Line().at(nin).to((5.5, 0.0)))
    amp = d.add(dsp.Amp().right().anchor("input").at((5.5, 0.0)).label("G", loc="center", ofst=(-0.15, 0)))
    d.add(elm.Line().at(amp.out).right(1.0))
    d.add(elm.Dot().label("AOUT (CH2)", loc="bottom", ofst=0.25))
    nout = d.here
    # series R and C back from the output, over the amplifier
    y = 2.6
    d.add(elm.Line().at(nout).toy(y))
    d.add(elm.Resistor().left().tox(nout[0] - 2.6).label("R  10 kΩ"))
    d.add(elm.Capacitor().left().tox(nin[0]).label("C  1 µF"))
    d.add(elm.Line().toy(nin[1]))
    # parallel R and C from the input node down to the signal ground
    d.add(elm.Line().at(nin).left(2.2))
    top = d.here
    d.add(elm.Line().at(top).left(1.1))
    d.add(elm.Resistor().down(3.0).label("R  10 kΩ", loc="top"))
    bl = d.here
    d.add(elm.Line().at(top).right(1.1))
    d.add(elm.Capacitor().down(3.0).label("C  1 µF", loc="bottom"))
    br = d.here
    d.add(elm.Line().at(bl).to(br))
    mid = ((bl[0] + br[0]) / 2, bl[1])
    d.add(elm.Dot().at(mid))
    d.add(elm.Ground().at(mid))
    d.add(elm.Label().at((mid[0] + 0.7, mid[1] - 0.75)).label("signal ground Vref\n(A0, about 2.5 V)", halign="left"))
    d.add(elm.Label().at((7.4, -2.4)).label("Mimic (non-inverting amplifier)\nout = Vref + G (in − Vref)"))
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
