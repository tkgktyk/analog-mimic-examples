# SPDX-License-Identifier: MIT
"""Input-output characteristic of the divider (ratio 1/2) with the lower end at 0 V and at 2.5 V."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
import numpy as np  # noqa: E402
from figures import transfer_axes, save  # noqa: E402

x = np.linspace(0, 5, 2)
fig, axes = transfer_axes(["Vref = 0 V", "Vref = 2.5 V"])
for ax, vref in zip(axes, (0.0, 2.5)):
    ax.plot(x, x, ":", color="gray", lw=1, label="input")
    ax.plot(x, vref + 0.5 * (x - vref), lw=2, color="C1", label="output (1/2)")
    ax.plot([vref], [vref], "o", color="C3")
    ax.annotate("Vref", (vref, vref), xytext=(10, 2) if vref == 0 else (-34, 6), textcoords="offset points", color="C3")
    ax.plot([3], [vref + 0.5 * (3 - vref)], "o", color="C1")
    ax.annotate(f"3 V -> {vref + 0.5 * (3 - vref):.2f} V", (3, vref + 0.5 * (3 - vref)),
                xytext=(6, -16), textcoords="offset points", color="C1")
axes[0].legend(loc="upper left", fontsize=9)
fig.tight_layout()
save(fig, pathlib.Path(__file__).with_name("response.svg"))
