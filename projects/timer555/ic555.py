# SPDX-License-Identifier: MIT
"""Common drawing parts of the 555 figures: the inside of the NE555 with its pins, and
the frame with the same pins for the circuits that rebuild it with Analog Mimic.

The pins sit at the same places in every figure, so a rebuilt circuit can be laid
next to the original and compared pin by pin.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "lectures" / "tools"))
from drawing import setup_drawing  # noqa: E402,F401
import schemdraw.elements as elm  # noqa: E402
from schemdraw import logic  # noqa: E402

W, H = 18.0, 14.0          # frame (inside the pins)
Y_THRES, Y_TRIG = 8.25, 4.75
Y_CTRL = 10.75
Y_OUT, Y_DISCH = 9.5, 5.5
X_VCC, X_GND, X_RESET = 2.5, 2.5, 11.25
GRAY = "#888888"
WIRING = False   # set True by the wiring figures (pin names above the outside wires)


def rect(d, x0, y0, x1, y1, ls="-", lw=1.4, color=None):
    for a, b in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        e = elm.Line().at(a).to(b).linestyle(ls).linewidth(lw)
        if color:
            e = e.color(color)
        d.add(e)


def wire(d, *pts, color=None):
    for a, b in zip(pts, pts[1:]):
        e = elm.Line().at(a).to(b)
        if color:
            e = e.color(color)
        d.add(e)


def text(d, xy, s, halign="center", valign="center", size=11, color=None):
    e = elm.Label().at(xy).label(s, halign=halign, valign=valign, fontsize=size)
    if color:
        e = e.color(color)
    d.add(e)


def qbar(d, xy):
    """The label Q with a bar (the inverted output of the flip-flop), right-aligned at xy."""
    text(d, xy, "Q", halign="right", size=10)
    d.add(elm.Line().at((xy[0] - 0.36, xy[1] + 0.33)).to((xy[0] - 0.02, xy[1] + 0.33)).linewidth(0.9))


def mimic_box(d, x0, y0, x1, y1, lines, ain=None, aout=None, size=10):
    """A module drawn as a block: its mode in the middle, AIN on the left at height ain,
    AOUT on the right at height aout (absolute y)."""
    rect(d, x0, y0, x1, y1, lw=1.6, color="#1f5fa8")
    text(d, ((x0 + x1) / 2, (y0 + y1) / 2), lines, size=size, color="#1f5fa8")
    if ain is not None:
        text(d, (x0 - 0.1, ain + 0.3), "AIN", halign="right", size=8, color=GRAY)
    if aout is not None:
        text(d, (x1 + 0.1, aout + 0.3), "AOUT", halign="left", size=8, color=GRAY)


def frame(d, ox, oy, title, pins=("VCC", "GND", "THRES", "TRIG", "CTRL", "RESET", "OUT", "DISCH")):
    """Dashed frame with the 8 pins; returns the pin points (inner ends)."""
    rect(d, ox, oy, ox + W, oy + H, ls="--", lw=1.0)
    text(d, (ox + 0.3, oy + H - 0.3), title, halign="left", valign="top", size=13)
    p = {
        "VCC": ((ox + X_VCC, oy + H), "8 VCC", "top"),
        "GND": ((ox + X_GND, oy), "1 GND", "bottom"),
        "RESET": ((ox + X_RESET, oy + H), "4 RESET", "top"),
        "THRES": ((ox, oy + Y_THRES), "6 THRES", "left"),
        "TRIG": ((ox, oy + Y_TRIG), "2 TRIG", "left"),
        "CTRL": ((ox, oy + Y_CTRL), "5 CTRL", "left"),
        "OUT": ((ox + W, oy + Y_OUT), "3 OUT", "right"),
        "DISCH": ((ox + W, oy + Y_DISCH), "7 DISCH", "right"),
    }
    out = {}
    for k, (xy, lab, side) in p.items():
        if k not in pins:
            continue
        dx, dy = {"top": (0, 0.6), "bottom": (0, -0.6), "left": (-0.6, 0), "right": (0.6, 0)}[side]
        tip = (xy[0] + dx, xy[1] + dy)
        d.add(elm.Line().at(xy).to(tip))
        if not WIRING:
            d.add(elm.Dot(open=True).at(tip).label(lab, loc={"top": "top", "bottom": "bottom", "left": "left", "right": "right"}[side]))
        else:
            # wiring figures: the outside of the pin is taken by a wire, so the name goes above it
            d.add(elm.Dot(open=True).at(tip))
            if side == "left":
                text(d, (tip[0] - 0.2, tip[1] + 0.45), lab, halign="right", size=11)
            elif side == "right":
                text(d, (tip[0] + 0.2, tip[1] + 0.45), lab, halign="left", size=11)
            elif side == "top":
                text(d, (tip[0] + 0.3, tip[1] + 0.3), lab, halign="left", size=11)
            else:
                text(d, (tip[0] + 0.3, tip[1] - 0.2), lab, halign="left", size=11)
        out[k] = xy
    return out


def gnd_rail(d, ox, oy, xs):
    """Ground line inside the frame at y = oy + 0.8, from the GND pin to the points xs."""
    y = oy + 0.8
    wire(d, (ox + X_GND, oy), (ox + X_GND, y))
    xmax = max(xs + [ox + X_GND])
    wire(d, (ox + X_GND, y), (xmax, y))
    return y


def ne555(d, ox=0.0, oy=0.0, title="NE555\n(inside)", groups=()):
    """Inside of the NE555: divider 5 k x 3, two comparators, SR flip-flop, output
    stage and discharge transistor."""
    pin = frame(d, ox, oy, title)
    x = ox + 2.5
    # divider
    wire(d, pin["VCC"], (x, oy + 12.5))
    d.add(elm.Resistor().at((x, oy + 12.5)).to((x, oy + 10.0)).label("5 k", loc="bottom"))
    n23 = (x, oy + 10.0)
    # the pin lines cross the divider on its wires, not on the resistors
    wire(d, n23, (x, oy + 8.0))
    d.add(elm.Resistor().at((x, oy + 8.0)).to((x, oy + 6.0)).label("5 k", loc="bottom"))
    n13 = (x, oy + 6.0)
    wire(d, n13, (x, oy + 4.25))
    d.add(elm.Resistor().at((x, oy + 4.25)).to((x, oy + 2.25)).label("5 k", loc="bottom"))
    d.add(elm.Dot().at(n23)); d.add(elm.Dot().at(n13))
    # comparators (upper: THRES > 2/3; lower: TRIG < 1/3)
    cu = d.add(elm.Opamp(leads=True).right().at((ox + 5.0, oy + 9.5)).anchor("in1"))
    cl = d.add(elm.Opamp(leads=True).right().flip().at((ox + 5.0, oy + 6.0)).anchor("in2"))
    wire(d, n23, (ox + 4.0, n23[1]), (ox + 4.0, cu.in1[1]), cu.in1)
    wire(d, pin["THRES"], cu.in2)
    wire(d, n13, cl.in2)
    wire(d, pin["TRIG"], cl.in1)
    wire(d, pin["CTRL"], (ox + 1.5, oy + Y_CTRL), (ox + 1.5, n23[1]), n23)
    # SR flip-flop
    fx0, fx1, fy0, fy1 = ox + 10.0, ox + 12.5, oy + 4.0, oy + 10.5
    rect(d, fx0, fy0, fx1, fy1)
    text(d, ((fx0 + fx1) / 2, (fy0 + fy1) / 2 + 0.8), "SR\nflip-flop", size=10)
    wire(d, cu.out, (fx0, cu.out[1])); text(d, (fx0 + 0.3, cu.out[1]), "R", halign="left", size=10)
    wire(d, cl.out, (fx0, cl.out[1])); text(d, (fx0 + 0.3, cl.out[1]), "S", halign="left", size=10)
    wire(d, pin["RESET"], (ox + X_RESET, fy1))
    q = (fx1, oy + 7.0)
    qbar(d, (fx1 - 0.3, q[1]))
    node = (ox + 13.5, q[1])
    wire(d, q, node); d.add(elm.Dot().at(node))
    # output stage (inverting) -> OUT
    wire(d, node, (node[0], oy + Y_OUT))
    g = d.add(logic.Not().at((node[0], oy + Y_OUT)).right())
    wire(d, g.out, pin["OUT"])
    text(d, ((g.in1[0] + g.out[0]) / 2, oy + Y_OUT + 0.9), "output\nstage", size=9)
    # discharge transistor
    qd = d.add(elm.BjtNpn(circle=True).right().at((ox + 15.0, oy + 3.0)).anchor("base"))
    wire(d, node, (node[0], qd.base[1]), qd.base)
    wire(d, qd.collector, (qd.collector[0], oy + Y_DISCH), pin["DISCH"])
    yg = gnd_rail(d, ox, oy, [qd.emitter[0]])
    wire(d, (x, oy + 2.25), (x, yg))
    wire(d, qd.emitter, (qd.emitter[0], yg))
    for g in groups:
        group(d, ox, oy, *g)
    return pin


BLOCKS = {   # parts of the NE555 drawing (frame coordinates)
    "divider": (1.6, 2.0, 3.7, 12.7),
    "upper": (4.6, 7.6, 9.0, 11.0),
    "lower": (4.6, 4.0, 9.0, 7.1),
    "comparators": (4.6, 4.0, 9.0, 11.0),
    "ff": (9.6, 3.6, 12.9, 11.0),
    "both": (4.6, 3.6, 12.9, 11.2),
    "output": (13.0, 8.4, 15.6, 11.6),
    "discharge": (13.9, 1.5, 16.6, 4.5),
}


def group(d, ox, oy, block, label, color="#1f5fa8", where="top"):
    """A colored dashed rectangle around a part of the NE555, with what replaces it."""
    x0, y0, x1, y1 = BLOCKS[block]
    rect(d, ox + x0, oy + y0, ox + x1, oy + y1, ls="--", lw=1.2, color=color)
    if where == "right":
        text(d, (ox + x1 + 0.15, oy + y0 + 0.4), label, halign="left", size=10, color=color)
    elif where == "top":
        text(d, (ox + x0 + 0.1, oy + y1 + 0.3), label, halign="left", size=10, color=color)
    else:
        text(d, (ox + x0 + 0.1, oy + y0 - 0.35), label, halign="left", size=10, color=color)


def output_npn(d, ox, oy, node):
    """Inverting output stage with an NPN: node -> 10 k -> base, collector pulled up
    to VCC by 10 k -> OUT. Returns the collector node."""
    y = oy + 10.0
    wire(d, node, (node[0], y))
    d.add(elm.Resistor().at((node[0], y)).to((ox + 15.5, y)).label("10 k", loc="top", fontsize=10))
    q = d.add(elm.BjtNpn(circle=True).right().at((ox + 15.5, y)).anchor("base"))
    d.add(elm.Ground().at(q.emitter))
    top = (q.collector[0], oy + 11.6)
    wire(d, q.collector, top)
    d.add(elm.Resistor().at(top).to((top[0], oy + 13.2)).label("10 k", loc="bottom", fontsize=10))
    d.add(elm.Dot(open=True).at((top[0], oy + 13.2)))
    text(d, (top[0] + 0.3, oy + 13.2), "VCC", halign="left", size=10)
    d.add(elm.Dot().at(top))
    wire(d, top, (ox + 17.4, top[1]), (ox + 17.4, oy + Y_OUT), (ox + W, oy + Y_OUT))
    return top


def discharge_npn(d, ox, oy, node, base_r=True):
    """Discharge NPN: node -> (10 k) -> base, collector -> DISCH, emitter -> GND rail."""
    y = oy + 3.0
    wire(d, node, (node[0], y))
    if base_r:
        d.add(elm.Resistor().at((node[0], y)).to((ox + 16.0, y)).label("10 k", loc="top", fontsize=10))
    else:
        wire(d, (node[0], y), (ox + 16.0, y))
    q = d.add(elm.BjtNpn(circle=True).right().at((ox + 16.0, y)).anchor("base"))
    wire(d, q.collector, (q.collector[0], oy + Y_DISCH), (ox + W, oy + Y_DISCH))
    yg = gnd_rail(d, ox, oy, [q.emitter[0]])
    wire(d, q.emitter, (q.emitter[0], yg))
    return q


def unused(d, pin, note="not used"):
    text(d, (pin[0] + 0.3, pin[1] - 0.6) if pin[1] > 1 else (pin[0] + 0.3, pin[1] + 0.6), note,
         halign="left", size=9, color=GRAY)


def mimic_11(d, ox=0.0, oy=0.0, title="1-1  faithful rebuild", addr=False):
    """Two comparators as two modules: B = THRES comparator, A = TRIG comparator and
    flip-flop (Schmitt trigger on TRIG and B mixed); NPN discharge; C = output stage."""
    pin = frame(d, ox, oy, title)
    text(d, (ox + 2.5, oy + 6.5), "5 k x 3\n= numbers", size=10, color=GRAY)
    # Mimic B: THRES > 2/3 VCC
    b_ain, b_out = oy + Y_THRES, oy + 9.6
    mimic_box(d, ox + 5.0, oy + 7.6, ox + 8.6, oy + 10.6, ("Mimic B (0x41)" if addr else "Mimic B") + "\ncomparator\nTHRES > 3.33 V", b_ain, b_out)
    wire(d, pin["THRES"], (ox + 5.0, b_ain))
    d.add(elm.Line().at(pin["CTRL"]).to((ox + 4.2, oy + Y_CTRL)).linestyle(":").color(GRAY))
    d.add(elm.Line().at((ox + 4.2, oy + Y_CTRL)).to((ox + 5.0, oy + 10.2)).linestyle(":").color(GRAY))
    text(d, (ox + 0.4, oy + Y_CTRL + 0.6), "threshold by I²C", halign="left", size=9, color=GRAY)
    # mixing: TRIG and the output of B into A
    m = (ox + 9.3, oy + Y_TRIG)
    wire(d, (ox + 8.6, b_out), (m[0], b_out))
    d.add(elm.Resistor().at((m[0], b_out)).to((m[0], oy + 6.3)).label("100 k", loc="bottom", fontsize=10))
    wire(d, (m[0], oy + 6.3), m)
    d.add(elm.Resistor().at(pin["TRIG"]).to((ox + 4.0, oy + Y_TRIG)).label("100 k", loc="top", fontsize=10))
    wire(d, (ox + 4.0, oy + Y_TRIG), m)
    d.add(elm.Dot().at(m))
    wire(d, m, (ox + 10.0, m[1]))
    # Mimic A: TRIG comparator + flip-flop
    mimic_box(d, ox + 10.0, oy + 3.6, ox + 13.0, oy + 10.9,
              ("Mimic A\n(0x40)" if addr else "Mimic A") + "\nSchmitt\n\nset:\n< 0.88 V\n\nreset:\n> 3.7 V\n", m[1], oy + 7.0)
    node = (ox + 13.5, oy + 7.0)
    wire(d, (ox + 13.0, node[1]), node)
    d.add(elm.Dot().at(node))
    # output stage: Mimic C as an inverter
    wire(d, node, (node[0], oy + Y_OUT), (ox + 14.3, oy + Y_OUT))
    mimic_box(d, ox + 14.3, oy + 8.6, ox + 17.2, oy + 11.2, ("Mimic C\n(0x42)" if addr else "Mimic C") + "\ninverter", oy + Y_OUT, oy + Y_OUT)
    wire(d, (ox + 17.2, oy + Y_OUT), (ox + W, oy + Y_OUT))
    discharge_npn(d, ox, oy, node)
    unused(d, pin["RESET"])
    return pin


def mimic_12(d, ox=0.0, oy=0.0, title="1-2  mode by a number", addr=False):
    """One Schmitt trigger on THRES and TRIG added; the lower threshold sets the mode."""
    pin = frame(d, ox, oy, title)
    text(d, (ox + 2.5, oy + 6.5), "5 k x 3\n= numbers", size=10, color=GRAY)
    m = (ox + 8.6, oy + 6.5)
    d.add(elm.Resistor().at(pin["THRES"]).to((ox + 4.0, oy + Y_THRES)).label("100 k", loc="top", fontsize=10))
    wire(d, (ox + 4.0, oy + Y_THRES), (m[0], oy + Y_THRES), m)
    d.add(elm.Resistor().at(pin["TRIG"]).to((ox + 4.0, oy + Y_TRIG)).label("100 k", loc="top", fontsize=10))
    wire(d, (ox + 4.0, oy + Y_TRIG), (m[0], oy + Y_TRIG), m)
    d.add(elm.Dot().at(m))
    text(d, (m[0] - 0.2, m[1] + 0.5), "(THRES + TRIG) / 2", halign="right", size=9, color=GRAY)
    wire(d, m, (ox + 10.0, m[1]))
    mimic_box(d, ox + 10.0, oy + 3.6, ox + 13.0, oy + 10.9,
              ("Mimic A\n(0x40)" if addr else "Mimic A") + "\nSchmitt\n\nupper:\nTHRES 2/3\n\nlower:\nTRIG 1/3 mono\nTHRES 1/3 astable", m[1], oy + 7.0)
    d.add(elm.Line().at(pin["CTRL"]).to((ox + 9.4, oy + Y_CTRL)).linestyle(":").color(GRAY))
    d.add(elm.Line().at((ox + 9.4, oy + Y_CTRL)).to((ox + 10.0, oy + 9.8)).linestyle(":").color(GRAY))
    text(d, (ox + 0.4, oy + Y_CTRL + 0.6), "upper threshold by I²C", halign="left", size=9, color=GRAY)
    node = (ox + 13.5, oy + 7.0)
    wire(d, (ox + 13.0, node[1]), node)
    d.add(elm.Dot().at(node))
    # output stage: Mimic B as an inverter
    wire(d, node, (node[0], oy + Y_OUT), (ox + 14.3, oy + Y_OUT))
    mimic_box(d, ox + 14.3, oy + 8.6, ox + 17.2, oy + 11.2, ("Mimic C\n(0x42)" if addr else "Mimic C") + "\ninverter", oy + Y_OUT, oy + Y_OUT)
    wire(d, (ox + 17.2, oy + Y_OUT), (ox + W, oy + Y_OUT))
    discharge_npn(d, ox, oy, node)
    unused(d, pin["RESET"])
    return pin


def app555(d, ox=0.0, oy=0.0, title="NE555 monostable", groups=True):
    """The NE555 as a chip with its usual monostable wiring: R from VCC to C, THRES and
    DISCH on C, the trigger on TRIG."""
    rect(d, ox, oy, ox + W, oy + H, ls="--", lw=1.0, color="#cccccc")
    text(d, (ox + 0.3, oy + H - 0.5), title, halign="left", size=13)
    x0, x1, y0, y1 = ox + 7.0, ox + 12.0, oy + 3.5, oy + 10.5
    rect(d, x0, y0, x1, y1, lw=1.6)
    text(d, ((x0 + x1) / 2, (y0 + y1) / 2), "555", size=14)
    pins = {"TRIG": ((x0, oy + 9.0), "2 TRIG", -1), "THRES": ((x0, oy + 6.75), "6 THRES", -1),
            "DISCH": ((x0, oy + 5.0), "7 DISCH", -1), "OUT": ((x1, oy + 8.0), "3 OUT", 1)}
    p = {}
    for k, (xy, lab, side) in pins.items():
        tip = (xy[0] + 0.8 * side, xy[1])
        wire(d, xy, tip)
        text(d, (xy[0] - 0.15 * side, xy[1]), lab, halign="right" if side > 0 else "left", size=9)
        p[k] = tip
    for k, x, lab, top in [("VCC", x0 + 1.2, "8", True), ("RESET", x0 + 3.5, "4", True),
                           ("GND", x0 + 1.2, "1", False), ("CTRL", x0 + 3.5, "5", False)]:
        y = y1 if top else y0
        tip = (x, y + (0.8 if top else -0.8))
        wire(d, (x, y), tip)
        name = {"VCC": "VCC", "RESET": "RESET", "GND": "GND", "CTRL": "CTRL"}[k]
        text(d, (x, y - 0.45 if top else y + 0.45), f"{lab} {name}", size=9)
        p[k] = tip
    yv, yg = oy + 12.5, oy + 1.5
    xr = ox + 4.5
    wire(d, (xr, yv), (p["RESET"][0], yv)); wire(d, p["VCC"], (p["VCC"][0], yv)); wire(d, p["RESET"], (p["RESET"][0], yv))
    d.add(elm.Dot().at((p["VCC"][0], yv)))
    text(d, (ox + 2.6, yv), "VCC", halign="right", size=10)
    wire(d, (ox + 2.7, yv), (xr, yv))
    d.add(elm.Resistor().at((xr, yv)).to((xr, oy + 10.0)).label("R", loc="bottom", fontsize=11))
    wire(d, (xr, oy + 10.0), (xr, p["THRES"][1]), p["THRES"])
    wire(d, (xr, p["THRES"][1]), (xr, p["DISCH"][1]), p["DISCH"])
    d.add(elm.Dot().at((xr, p["THRES"][1]))); d.add(elm.Dot().at((xr, p["DISCH"][1])))
    d.add(elm.Capacitor().at((xr, p["DISCH"][1])).to((xr, oy + 2.5)).label("C", loc="bottom", fontsize=11))
    wire(d, (xr, oy + 2.5), (xr, yg), (p["GND"][0], yg), p["GND"])
    d.add(elm.Ground().at((p["GND"][0], yg)))
    text(d, (p["CTRL"][0] + 0.3, p["CTRL"][1] - 0.2), "(open)", halign="left", size=9, color=GRAY)
    d.add(elm.Dot(open=True).at((ox + 0.5, p["TRIG"][1])).label("trigger in", loc="left"))
    wire(d, (ox + 0.5, p["TRIG"][1]), p["TRIG"])
    wire(d, p["OUT"], (ox + W - 0.5, p["OUT"][1]))
    d.add(elm.Dot(open=True).at((ox + W - 0.5, p["OUT"][1])).label("out", loc="right"))
    if groups:
        c = "#1f5fa8"
        rect(d, ox + 3.4, oy + 2.1, ox + 6.6, oy + 11.6, ls="--", lw=1.2, color=c)
        text(d, (ox + 0.4, oy + 4.2), "R, C and the\ndischarge at pin 7\n-> Mimic C", halign="left", size=10, color=c)
        rect(d, x0 - 0.3, y0 - 0.3, x1 + 0.3, y1 + 0.3, ls="--", lw=1.2, color=c)
        text(d, (x1 + 0.5, y0 + 0.2), "comparators,\nflip-flop,\noutput stage\n-> Mimic A", halign="left", valign="bottom", size=10, color=c)
    return p


def mimic_13(d, ox=0.0, oy=0.0, title="1-3  everything in Mimic (monostable)", wiring=False):
    """Mimic C: envelope follower (negative, Vref = VCC, decay = RC) = R, C and the discharge;
    Mimic A: Schmitt trigger with the output inverted = comparators, flip-flop, output stage.
    wiring: the pins of the UNO R4 (A0, A1, A2) and the I2C addresses."""
    rect(d, ox, oy, ox + W, oy + H, ls="--", lw=1.0, color="#cccccc")
    text(d, (ox + 0.3, oy + H - 0.5), title, halign="left", size=13)
    ytr, ym, yth, yfb = oy + 10.0, oy + 8.0, oy + 5.0, oy + 2.0
    d.add(elm.Dot(open=True).at((ox + 0.5, ytr)).label("A0 (2 TRIG)" if wiring else "trigger in\n(2 TRIG)", loc="left"))
    d.add(elm.Resistor().at((ox + 0.5, ytr)).to((ox + 4.0, ytr)).label("100 k", loc="top", fontsize=10))
    m = (ox + 9.8, ym)
    wire(d, (ox + 4.0, ytr), (m[0], ytr), m)
    # Mimic C: R, C and the discharge
    mimic_box(d, ox + 3.6, oy + 3.6, ox + 7.6, oy + 6.4,
              ("Mimic C (0x42)" if wiring else "Mimic C") + "\nenvelope (negative)\nVref = 5 V, decay = RC", yth, yth)
    th = (ox + 9.8, yth)
    wire(d, (ox + 7.6, yth), th)
    d.add(elm.Dot().at(th))
    if wiring:
        wire(d, th, (th[0], oy + 3.6), (ox + 12.5, oy + 3.6))
        d.add(elm.Dot(open=True).at((ox + 12.5, oy + 3.6)).label("A1 (6 THRES)", loc="right"))
    else:
        text(d, (th[0] + 0.25, th[1] - 0.45), "6 THRES\n(= C voltage)", halign="left", valign="top", size=9)
    d.add(elm.Resistor().at(th).to((m[0], ym - 0.0)).label("100 k", loc="bottom", fontsize=10))
    d.add(elm.Dot().at(m))
    wire(d, m, (ox + 11.0, ym))
    # Mimic A: comparators, flip-flop and output stage
    mimic_box(d, ox + 11.0, oy + 6.6, ox + 15.0, oy + 10.4,
              ("Mimic A (0x40)" if wiring else "Mimic A") + "\nSchmitt, output inverted\nupper: THRES 2/3\nlower: TRIG 1/3", ym, ym)
    on = (ox + 16.0, ym)
    wire(d, (ox + 15.0, ym), on)
    d.add(elm.Dot().at(on))
    wire(d, on, (ox + W - 0.5, ym))
    d.add(elm.Dot(open=True).at((ox + W - 0.5, ym)).label("A2 (3 OUT)" if wiring else "out\n(3 OUT)", loc="right"))
    # back to Mimic C: low output = discharge
    wire(d, on, (on[0], yfb), (ox + 2.4, yfb), (ox + 2.4, yth), (ox + 3.6, yth))
    text(d, (ox + 9.0, yfb - 0.45), "7 DISCH: out low = C discharged at once", size=9)
    if wiring:
        text(d, (ox + W / 2, oy - 0.8),
             "Mimic A, C: VCC, GND, SDA, SCL to 5V, GND, SDA, SCL of the UNO R4 (I²C 0x40, 0x42; Mimic B is not used)",
             size=10, color=GRAY)
