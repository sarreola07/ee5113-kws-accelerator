#!/usr/bin/env python3
"""Figures for the conference paper (docs/paper/Arreola_Nguyen_KWS_Paper.tex).

    python docs/paper/Arreola_Nguyen_make_paper_figures.py

Makes every file in docs/paper/figures/ from files that are already in the repository:

  Arreola_Nguyen_fig_weight_hist.pdf   Fig. 2: histograms of the 8,000 layer-1 weights in FP32, INT8 and
                                       INT4 (vector PDF, 3.5 in wide). Data: results/python/float_weights.npz
                                       and results/python/qmodel_int8.npz / qmodel_int4.npz, loaded as in
                                       docs/slides/make_slide_figures.py.
  Arreola_Nguyen_fig_layouts.png       Fig. 3: the routed INT8 and INT4 chips at the same scale. This is
                                       Figure 13 of the report (word/media/image16.png inside
                                       docs/report/EE5113_Final_Project_Report.docx) with the label strip
                                       under the two layouts cropped off; the caption in the paper names them.
  Arreola_Nguyen_fig_board_words.jpg   Fig. 4: six words from the PC microphone on the Nexys A7-100T, a copy of
                                       docs/report/screenshots/fpga/F7_nexys_a7_six_words_grid.jpg.

Fig. 1 (the block diagram) is drawn with TikZ inside the .tex file, so it has no file here.
Needs numpy, matplotlib and Pillow (python/requirements.txt has numpy and matplotlib).
"""
import shutil
import sys
import zipfile
from io import BytesIO
from pathlib import Path

sys.dont_write_bytecode = True          # do not leave __pycache__ files in python/

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

PAPER = Path(__file__).resolve().parent
ROOT = PAPER.parents[1]
sys.path.insert(0, str(ROOT / "python"))
import config as C  # noqa: E402
import quant as Q  # noqa: E402

OUT = PAPER / "figures"
PREFIX = "Arreola_Nguyen_fig_"
REPORT = ROOT / "docs" / "report" / "EE5113_Final_Project_Report.docx"
LAYOUT_MEMBER = "word/media/image16.png"          # report Figure 13 (same member as the slides use)
LAYOUT_SIZE = (1537, 879)                         # size of that picture, checked before cropping
BOARD_PHOTO = ROOT / "docs" / "report" / "screenshots" / "fpga" / "F7_nexys_a7_six_words_grid.jpg"

# Same colors as the slides: FP32 gray, INT8 blue, INT4 orange
COLOR = {"FP32": "#8A94A6", 8: "#2A78D6", 4: "#EB6834"}
INK, MUTED, GRID = "#1F2430", "#4A5466", "#D9DEE6"


def weight_histograms():
    """Fig. 2: layer-1 weights. Vector PDF with embedded TrueType fonts and no tool names."""
    plt.rcParams.update({
        "pdf.fonttype": 42, "ps.fonttype": 42,                 # TrueType, no Type 3 fonts
        "font.family": "DejaVu Sans", "font.size": 7,          # 7 pt at the printed size
        "axes.titlesize": 7, "axes.labelsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
        "axes.edgecolor": MUTED, "axes.linewidth": 0.5, "text.color": INK,
        "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
        "xtick.labelcolor": INK, "ytick.labelcolor": INK,
        "xtick.major.size": 2, "ytick.major.size": 2, "xtick.major.width": 0.5,
        "ytick.major.width": 0.5, "axes.spines.top": False, "axes.spines.right": False,
    })
    w1 = np.load(C.RESULTS_DIR / "float_weights.npz")["W1"]
    fig, axes = plt.subplots(1, 3, figsize=(3.5, 1.42), layout="constrained")
    fig.get_layout_engine().set(w_pad=0.02, h_pad=0.02, wspace=0.06)

    ax = axes[0]
    ax.hist(w1.ravel(), bins=60, color=COLOR["FP32"], ec="white", lw=0.2)
    ax.set_title(f"FP32 ({w1.size:,} weights)", pad=3)
    ax.set_xlabel("weight value")
    ax.set_xticks([-0.5, 0, 0.5], ["−0.5", "0", "0.5"])

    for ax, bits in zip(axes[1:], C.BIT_WIDTHS):
        m, _ = Q.load_int_model(C.RESULTS_DIR / f"qmodel_int{bits}.npz")
        q = Q.qmax(bits)
        levels, counts = np.unique(m["W1"], return_counts=True)
        ax.bar(levels, counts, width=1.0 if bits > 4 else 0.7, color=COLOR[bits], lw=0)
        ax.set_xlim(-q - 1.5, q + 1.5)
        ax.set_xticks([-q, 0, q], [f"−{q}", "0", f"{q}"])
        ax.set_title(f"INT{bits} QAT ({2 * q + 1} levels)", pad=3)
        ax.set_xlabel("integer level")

    axes[0].set_ylabel("number of weights")
    for ax in axes:
        ax.grid(axis="y", color=GRID, linewidth=0.4)
        ax.set_axisbelow(True)
        ax.tick_params(axis="both", pad=1.5)
    out = OUT / f"{PREFIX}weight_hist.pdf"
    fig.savefig(out, metadata={"Creator": None, "Producer": None, "CreationDate": None})
    plt.close(fig)
    print("wrote", out)


def layouts():
    """Fig. 3: report Figure 13 without the text strip under the two layouts."""
    with zipfile.ZipFile(REPORT) as z:
        img = Image.open(BytesIO(z.read(LAYOUT_MEMBER))).convert("RGB")
    if img.size != LAYOUT_SIZE:
        sys.exit(f"{LAYOUT_MEMBER} is {img.size}, expected {LAYOUT_SIZE}: "
                 "the report changed, check which picture is Figure 13")
    dark = np.asarray(img).max(axis=2) < 60            # the layouts have a black background
    rows = np.nonzero(dark.mean(axis=1) > 0.5)[0]       # rows that belong to the layouts
    bottom = int(rows.max()) + 1                        # first row of the white label strip
    out = OUT / f"{PREFIX}layouts.png"
    img.crop((0, 0, img.width, bottom)).save(out, optimize=True)
    print("wrote", out, f"({img.width} x {bottom} px, cut at row {bottom} of {img.height})")


def board_photo():
    """Fig. 4: the photo grid, copied unchanged."""
    out = OUT / f"{PREFIX}board_words.jpg"
    shutil.copyfile(BOARD_PHOTO, out)
    print("wrote", out)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    weight_histograms()
    layouts()
    board_photo()
