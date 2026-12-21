"""Springer Nature journal style for matplotlib: 84 mm / 174 mm width, serif 7 pt, Okabe-Ito."""
import matplotlib as mpl
from matplotlib import font_manager

MM = 1 / 25.4
W1, W2 = 84 * MM, 174 * MM  # single and double column width, inches

# Okabe-Ito colour-blind-safe palette
OI = {
    "black": "#000000", "orange": "#E69F00", "sky": "#56B4E9", "green": "#009E73",
    "yellow": "#F0E442", "blue": "#0072B2", "vermillion": "#D55E00", "purple": "#CC79A7",
    "grey": "#7F7F7F",
}
CYCLE = [OI[k] for k in ("blue", "vermillion", "green", "orange", "sky", "purple", "grey")]


def apply():
    names = {f.name for f in font_manager.fontManager.ttflist}
    serif = next((n for n in ("Times New Roman", "STIXGeneral", "DejaVu Serif") if n in names), "DejaVu Serif")
    mpl.rcParams.update({
        "font.family": "serif", "font.serif": [serif, "STIXGeneral", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
        "legend.fontsize": 7, "axes.titlesize": 7,
        "axes.linewidth": 0.5, "xtick.major.width": 0.5, "ytick.major.width": 0.5,
        "xtick.major.size": 2.5, "ytick.major.size": 2.5,
        "lines.linewidth": 1.0, "lines.markersize": 3.5,
        "axes.grid": False, "axes.spines.top": False, "axes.spines.right": False,
        "axes.prop_cycle": mpl.cycler(color=CYCLE),
        "legend.frameon": False, "legend.handlelength": 1.4, "legend.borderaxespad": 0.2,
        "savefig.dpi": 600, "figure.dpi": 150, "pdf.fonttype": 42, "ps.fonttype": 42,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
    })
    return serif


def panel(ax, letter):
    ax.text(-0.02, 1.04, letter, transform=ax.transAxes, fontsize=8, fontweight="bold",
            ha="right", va="bottom")
