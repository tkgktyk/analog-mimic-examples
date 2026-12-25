# SPDX-License-Identifier: MIT
"""The inside of the NE555, with its pins (the reference for the rebuilt circuits)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ic555 import setup_drawing, ne555  # noqa: E402

with setup_drawing(show=False) as d:
    ne555(d)
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
