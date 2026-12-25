# SPDX-License-Identifier: MIT
"""Wiring of 03: the monostable made only of modules, with the pins of the Arduino UNO R4
(MimicLab). Mimic A (0x40): Schmitt trigger with the output inverted; Mimic C (0x42):
envelope follower = R, C and the discharge. The only parts are the two 100 kOhm resistors.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ic555 import setup_drawing, mimic_13  # noqa: E402

with setup_drawing(show=False) as d:
    mimic_13(d, 0, 0, title="1-3  everything in Mimic (wiring)", wiring=True)
    out = pathlib.Path(__file__).with_suffix(".svg")
    d.save(str(out))
print("wrote", out)
