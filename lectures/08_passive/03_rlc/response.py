# SPDX-License-Identifier: MIT
"""Gains of the four outputs of the series RLC circuit (Q = 2)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
import numpy as np  # noqa: E402
from figures import frequencies, biquad, gain_family_sketch, save  # noqa: E402

x = frequencies()
q = 2
curves = [("C: low-pass", biquad(x, "lpf", q)), ("R: band-pass", biquad(x, "bpf", q)),
          ("L: high-pass", biquad(x, "hpf", q)), ("L + C: notch", biquad(x, "notch", q))]
fig = gain_family_sketch(x, curves, ylim=(-40, 15), title="Series RLC, Q = 2",
                         xlabel="Frequency  f / f0", mark=(20 * np.log10(q), "Q (C and L at f0)"),
                         legend_loc="lower right")
save(fig, pathlib.Path(__file__).with_name("response.svg"))
