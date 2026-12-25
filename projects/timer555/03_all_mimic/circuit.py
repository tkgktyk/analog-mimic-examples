# SPDX-License-Identifier: MIT
"""1-3: the NE555 monostable (left) and the same circuit made only of modules (right)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ic555 import setup_drawing, app555, mimic_13  # noqa: E402

with setup_drawing(show=False) as d:
    app555(d, 0, 0)
    mimic_13(d, 23, 0)
    d.save(str(pathlib.Path(__file__).with_name("circuit.svg")))
print("wrote circuit.svg")
