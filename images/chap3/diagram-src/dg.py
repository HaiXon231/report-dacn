"""Tiny diagram helper (matplotlib) so every figure shares the same look as the report figures."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.family"] = "DejaVu Sans"
BLUE, BLUE2, WHITE, GREY = "#7CCFF5", "#BFE8FA", "#FFFFFF", "#F1F1F1"
EDGE, PANEL, ACCENT = "#2C4A5C", "#EAF3F9", "#C14D2A"


class Canvas:
    def __init__(self, w, h):
        self.fig = plt.figure(figsize=(w, h))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, w)
        self.ax.set_ylim(0, h)
        self.ax.axis("off")

    def cluster(self, x, y, w, h, title, fill=PANEL, dashed=False, size=13.5, bottom=False):
        self.ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.14",
                                         fc=fill, ec=EDGE, lw=1.6, ls="--" if dashed else "-", zorder=1))
        self.ax.text(x + 0.14, (y + 0.1) if bottom else (y + h - 0.12), title, ha="left", va="bottom" if bottom else "top", fontsize=size,
                     fontweight="bold", color="#0D1C32", zorder=5)

    def box(self, x, y, w, h, text, fill=BLUE, dashed=False, size=12.5):
        self.ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.1",
                                         fc=fill, ec=EDGE, lw=1.4, ls="--" if dashed else "-", zorder=3))
        self.ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
                     color="#0D1C32", zorder=5, linespacing=1.25)

    def arrow(self, p, q, color=EDGE, dashed=False, both=False, rad=0.0, lw=1.4):
        self.ax.add_patch(FancyArrowPatch(p, q, arrowstyle="<|-|>" if both else "-|>", mutation_scale=14,
                                          lw=lw, color=color, ls="--" if dashed else "-",
                                          connectionstyle=f"arc3,rad={rad}", zorder=4))

    def label(self, x, y, text, color="#0D1C32", size=10.5, ha="center", bg=True):
        self.ax.text(x, y, text, ha=ha, va="center", fontsize=size, color=color, zorder=6, linespacing=1.2,
                     bbox=dict(fc="white", ec="none", pad=1.5, alpha=0.9) if bg else None)

    def save(self, path, dpi=250):
        self.fig.savefig(path, dpi=dpi, facecolor="white")
        plt.close(self.fig)
