# SPDX-License-Identifier: MIT
"""1-2: the NE555 (left) and a rebuild whose mode is a number (right)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ic555 import setup_drawing, ne555, mimic_12  # noqa: E402

with setup_drawing(show=False) as d:
    ne555(d, 0, 0, groups=[("both", "-> Mimic A (one Schmitt trigger)"), ("divider", "-> numbers", "#888888", "right"),
                           ("output", "-> Mimic C"), ("discharge", "NPN", "#555555", "bottom")])
    mimic_12(d, 23, 0)
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
