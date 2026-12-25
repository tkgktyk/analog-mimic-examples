# SPDX-License-Identifier: MIT
"""Wiring of 01: the rebuilt 555 of the comparison figure with its external parts
(RA, RB, C) and the connections to the Arduino UNO R4 (MimicLab).

The mode is set by one jumper on TRIG: to A0 (monostable, triggered by the function
generator) or to THRES (astable). Not drawn: VCC, GND, SDA and SCL of the three modules
go to 5V, GND, SDA and SCL of the UNO R4.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ic555 import setup_drawing, mimic_11, wire, text, W, H, Y_THRES, Y_TRIG, Y_OUT, Y_DISCH, X_VCC, X_GND, GRAY  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import ic555  # noqa: E402

ic555.WIRING = True

with setup_drawing(show=False) as d:
    mimic_11(d, 0, 0, title="1-1  faithful rebuild (wiring)", addr=True)
    yv = H + 2.5
    # 5V rail: VCC pin and RA
    wire(d, (X_VCC, H + 0.6), (X_VCC, yv))
    d.add(elm.Dot().at((X_VCC, yv)))
    xr = W + 2.5
    wire(d, (-1.5, yv), (xr, yv))
    text(d, (-1.7, yv), "5V (UNO R4)", halign="right", size=11)
    # RA -> DISCH -> RB -> THRES, C on THRES
    d.add(elm.Resistor().at((xr, yv)).to((xr, 12.0)).label("RA 10 k", loc="bottom"))
    dn = (xr, Y_DISCH)
    wire(d, (xr, 12.0), dn)
    wire(d, (W + 0.6, Y_DISCH), dn)
    d.add(elm.Dot().at(dn))
    d.add(elm.Resistor().at(dn).to((xr, 1.0)).label("RB 10 k", loc="bottom"))
    yb = -2.6
    xl = -3.5
    wire(d, (xr, 1.0), (xr, yb), (xl, yb), (xl, Y_THRES), (-0.6, Y_THRES))
    x = (xl, Y_THRES)
    d.add(elm.Dot().at(x))
    xc = -6.0
    wire(d, x, (xc, Y_THRES))
    d.add(elm.Dot().at((xc, Y_THRES)))
    d.add(elm.Capacitor(polar=True).at((xc, Y_THRES)).to((xc, Y_THRES - 3.0)).label("C 10 µF", loc="bottom"))
    d.add(elm.Ground().at((xc, Y_THRES - 3.0)))
    wire(d, (xc, Y_THRES), (xc - 1.5, Y_THRES))
    d.add(elm.Dot(open=True).at((xc - 1.5, Y_THRES)).label("A1", loc="left"))
    # TRIG: one jumper (drawn as a switch): to THRES (astable) or to A0 (monostable)
    sw = d.add(elm.SwitchSpdt2().left().at((-1.6, Y_TRIG)).anchor("a"))
    wire(d, (-0.6, Y_TRIG), sw.a)
    ya = Y_TRIG + 1.0
    wire(d, sw.c, (sw.c[0], ya), (xl, ya))
    d.add(elm.Dot().at((xl, ya)))
    text(d, (sw.c[0] + 0.1, ya + 0.4), "astable", halign="left", size=10, color=GRAY)
    a0 = (-1.2, Y_TRIG - 2.2)
    wire(d, sw.b, (sw.b[0], a0[1]), a0)
    d.add(elm.Dot(open=True).at(a0))
    text(d, (a0[0] + 0.25, a0[1]), "A0", halign="left", size=11)
    text(d, (sw.b[0] + 0.2, a0[1] - 0.55), "monostable", halign="left", size=10, color=GRAY)
    # OUT -> A2 and an LED
    xo = W + 5.0
    wire(d, (W + 0.6, Y_OUT), (xo + 1.5, Y_OUT))
    d.add(elm.Dot().at((xo, Y_OUT)))
    d.add(elm.Dot(open=True).at((xo + 1.5, Y_OUT)).label("A2", loc="right"))
    d.add(elm.LED().at((xo, Y_OUT)).down().label("LED", loc="bottom", fontsize=10))
    d.add(elm.Ground())
    # GND pin
    d.add(elm.Ground().at((X_GND, -0.6)))
    text(d, (W / 2, yb - 1.3),
         "Mimic A, B, C: VCC, GND, SDA, SCL to 5V, GND, SDA, SCL of the UNO R4 (I²C 0x40, 0x41, 0x42)",
         size=10, color=GRAY)
    out = pathlib.Path(__file__).with_suffix(".svg")
    d.save(str(out))
print("wrote", out)
