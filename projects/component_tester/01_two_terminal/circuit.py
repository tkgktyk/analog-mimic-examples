# SPDX-License-Identifier: MIT
"""Two-terminal tester: the module is a voltage source Voc behind its output resistor
(470 ohm, R8 on the board); the part under test goes from AOUT to GND, and CH1 (A1)
reads AOUT."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

with setup_drawing(show=False) as d:
    src = d.add(elm.SourceV().up())
    r8 = d.add(elm.Resistor().right().label("470 Ω"))
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot().label("AOUT", loc="top"))
    node = d.here
    d.add(elm.Line().right(1.5))
    d.add(elm.Dot(open=True).label("CH1 (A1)", loc="right"))
    dut = d.add(elm.ResistorIEC().at(node).down().label("part under test\n(R, C or diode)", loc="bottom", ofst=0.2))
    d.add(elm.Line().left().tox(src.start))
    d.add(elm.Dot().at(dut.end))
    d.add(elm.Ground().at(dut.end))
    # the module: Voc and its 470 ohm, up to the AOUT pin
    x0, x1 = src.start[0] - 3.0, r8.end[0] + 0.6
    y0, y1 = src.start[1] - 0.5, r8.end[1] + 0.9
    for a, b in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        d.add(elm.Line().at(a).to(b).linestyle("--").linewidth(1.0))
    cy = (src.start[1] + src.end[1]) / 2
    d.add(elm.Label().at((src.start[0] - 0.9, cy)).label("Voc\n(set value)", halign="right"))
    d.add(elm.Label().at(((x0 + x1) / 2, y1 + 0.35)).label("Mimic"))
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
