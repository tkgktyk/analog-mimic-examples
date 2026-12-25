# SPDX-License-Identifier: MIT
"""1-1: the NE555 (left) and its faithful rebuild with three modules (right)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ic555 import setup_drawing, ne555, mimic_11  # noqa: E402

with setup_drawing(show=False) as d:
    ne555(d, 0, 0, groups=[("upper", "-> Mimic B"), ("lower", "-> Mimic A", "#1f5fa8", "bottom"),
                           ("ff", "-> Mimic A"), ("divider", "-> numbers", "#888888", "right"),
                           ("output", "-> Mimic C"), ("discharge", "NPN", "#555555", "bottom")])
    mimic_11(d, 23, 0)
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
