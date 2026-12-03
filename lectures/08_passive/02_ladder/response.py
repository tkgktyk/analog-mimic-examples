# SPDX-License-Identifier: MIT
"""Gain of the RC ladder (Q = 1/3), with the second stage k times the impedance
(Q = k / (2k + 1)), and with a buffer between the stages (Q = 1/2)."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
import numpy as np  # noqa: E402
from figures import frequencies, biquad, gain_family_sketch, save  # noqa: E402

x = frequencies()
curves = [("ladder, k = 1 (Q = 1/3)", biquad(x, "lpf", 1 / 3)),
          ("ladder, k = 10 (Q = 0.476)", biquad(x, "lpf", 10 / 21)),
          ("with a buffer (Q = 1/2)", biquad(x, "lpf", 0.5))]
fig = gain_family_sketch(x, curves, asymptotes=[([x[0], 1], [0, 0]), ([1, x[-1]], [0, -40 * np.log10(x[-1])])],
                         ylim=(-50, 5), title="Two RC stages", xlabel="Frequency  f / f0")
ax = fig.axes[0]
ax.axhline(-3.01, color="gray", lw=0.8, ls=":")
ax.text(1.4, -2.2, "-3 dB", color="gray")
save(fig, pathlib.Path(__file__).with_name("response.svg"))
