# Conference paper (IEEE format)

**Low-Precision Hardware Accelerator for Voice Keyword Recognition: Comparing INT8 and INT4 Designs from
Verilog to Layout**, by Sergio Arreola and Anh Nguyen. IEEE conference format (`IEEEtran`, `conference` option),
US Letter, two columns, at most 6 pages. It is written from the final report
(`docs/report/EE5113_Final_Project_Report.docx`) and the repository's result files.

| File | What it is |
|------|------------|
| `Arreola_Nguyen_KWS_Paper.tex` | The paper. Fig. 1 (block diagram) is drawn with TikZ inside it; the references are a `thebibliography` list inside it (no BibTeX) |
| `Arreola_Nguyen_KWS_Paper.pdf` | The built paper |
| `Arreola_Nguyen_make_paper_figures.py` | Makes every file in `figures/` from files in the repository |
| `figures/Arreola_Nguyen_fig_weight_hist.pdf` | Fig. 2: layer-1 weight histograms (FP32, INT8, INT4), vector PDF |
| `figures/Arreola_Nguyen_fig_layouts.png` | Fig. 3: the routed INT8 and INT4 chips at the same scale (report Figure 13 without its label strip) |
| `figures/Arreola_Nguyen_fig_board_words.jpg` | Fig. 4: six words from the PC microphone on the Nexys A7-100T (copy of `docs/report/screenshots/fpga/F7_nexys_a7_six_words_grid.jpg`) |

## Build the PDF

**Overleaf** (no installation):
1. New Project → Upload Project, and upload the `docs/paper` folder as a `.zip` (it must contain
   `Arreola_Nguyen_KWS_Paper.tex` and the `figures/` folder).
2. Menu → Settings: **Main document** `Arreola_Nguyen_KWS_Paper.tex`, **Compiler** `pdfLaTeX`.
3. Recompile, then download the PDF and save it as `docs/paper/Arreola_Nguyen_KWS_Paper.pdf`.

**Locally** (laptop with TeX Live 2023 or newer, or MiKTeX; needs `IEEEtran`, `tikz`, `booktabs`, `cite`):
```bash
# where: laptop, from the repo root
cd docs/paper
latexmk -pdf -outdir=../../work/paper -interaction=nonstopmode -halt-on-error Arreola_Nguyen_KWS_Paper.tex
cp ../../work/paper/Arreola_Nguyen_KWS_Paper.pdf .
```
`-outdir` keeps the helper files (`.aux`, `.log`, `.fls`, ...) in the git-ignored `work/` folder, so none of them
land in `docs/paper/`. Run the command from `docs/paper`, because the figure paths are relative to it.
On Windows use `copy ..\..\work\paper\Arreola_Nguyen_KWS_Paper.pdf .` for the last step.

## Regenerate the figures

Only needed when a source file changes (the figures are committed):
```bash
# where: laptop, from the repo root
python -m pip install numpy matplotlib pillow     # once (matplotlib also brings Pillow)
python docs/paper/Arreola_Nguyen_make_paper_figures.py
```
| Figure | Made from |
|--------|-----------|
| Fig. 2 | `results/python/float_weights.npz`, `results/python/qmodel_int8.npz`, `results/python/qmodel_int4.npz` (loaded as in `docs/slides/make_slide_figures.py`); 3.5 in wide, fonts embedded as TrueType, no tool names in the PDF metadata |
| Fig. 3 | `word/media/image16.png` inside `docs/report/EE5113_Final_Project_Report.docx`; the script cuts off the label strip under the layouts (the caption gives the sizes, from report Section 4.3) |
| Fig. 4 | `docs/report/screenshots/fpga/F7_nexys_a7_six_words_grid.jpg`, copied unchanged |

Then rebuild the PDF.

## Checks before submitting
```bash
# where: laptop (poppler-utils), in docs/paper
pdfinfo Arreola_Nguyen_KWS_Paper.pdf     # Pages: 6 or fewer; Page size: 612 x 792 pts (letter)
pdffonts Arreola_Nguyen_KWS_Paper.pdf    # every font "emb yes", no "Type 3"
grep -E "Overfull|undefined" ../../work/paper/Arreola_Nguyen_KWS_Paper.log   # prints nothing
```
IEEE asks for equal columns on the last page. The `\newpage` after the first sentence of Section VIII (Conclusion)
ends the left column of page 6 there, so both columns end at about the same height. If the text changes, move that
line to another sentence end (or remove it) and look at page 6 again.

## Where the numbers come from

Every number in the `.tex` has a `%` comment naming the file it comes from. The main sources are
`results/RESULTS.md`, `results/python/results.csv`, `results/int8/`, `results/int4/`, `results/fpga/nexys4ddr/`,
`weights/int*/kws_params.vh` and `summary.txt`, `tb/tb_kws.v`, `python/config.py`, `results/python/logs/`,
`docs/progress/2026-11-20-fpga-microphone.md` (board results), the report, and `docs/slides/README.md`.

These caveats stay with the numbers (the paper states each of them):
- **Fmax** (268 / 315 MHz) comes from separate synthesis-only runs at a 2 ns target, not from the routed chips.
- **Power** is the tool estimate without switching activity from simulation, without the external weight memory,
  at the slow corner only. Timing is checked at the slow corner only. There is no LVS and no gate-level simulation.
- **Accuracy** on the full test set comes from the Python integer model; the RTL was shown bit-exact on 200 clips.
- **FPGA:** "same as Python" compares the predicted word (class) only; live-microphone accuracy was not measured;
  the LUT count includes the ROMs that hold the weights and the 200 test clips. The board photos (Fig. 4) show the
  demonstration working for all six words; they do not measure accuracy.
