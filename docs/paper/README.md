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

Then rebuild the PDF. The INT4 half of Fig. 3 shows the Innovus instance names and the INT8 half does not (the
caption says so). To make the two halves match, capture the INT4 layout again on crosby3 with the instance names
hidden, update report Figure 13 with it, and rerun the script.

## Checks before submitting
```bash
# where: laptop (poppler-utils), in docs/paper
pdfinfo Arreola_Nguyen_KWS_Paper.pdf     # Pages: 6 or fewer; Page size: 612 x 792 pts (letter)
pdffonts Arreola_Nguyen_KWS_Paper.pdf    # every font "emb yes", no "Type 3"
grep -E "Overfull|undefined" ../../work/paper/Arreola_Nguyen_KWS_Paper.log   # prints nothing
```
IEEE asks for equal columns on the last page. The `\vadjust{\vfill\penalty-10000}` after "single shared MAC unit,"
in the first sentence of Section VIII (Conclusion) ends the left column of page 6 after the line that contains it,
without splitting the paragraph, so both columns of page 6 end at about the same height (within 1 pt in the current
build). If any text before the references changes, rebuild, move the `\vadjust` to another word (or remove it) and
look at page 6 again: each line moved shifts the left column by 12 pt and the right one by the same amount.

## Where the numbers come from

Every number in the `.tex` has a `%` comment naming the file it comes from. The main sources are
`results/RESULTS.md`, `results/python/results.csv`, `results/int8/`, `results/int4/`, `results/fpga/nexys4ddr/`,
`weights/int*/kws_params.vh` and `summary.txt`, `tb/tb_kws.v`, `python/config.py`, `results/python/logs/`,
`docs/progress/2026-11-20-fpga-microphone.md` (board results), the report, and `docs/slides/README.md`.

These caveats stay with the numbers (the paper states each of them):
- **Fmax** (268.3 / 315.0 MHz) comes from separate synthesis-only runs at a 2 ns target, not from the routed chips;
  those speed-pushed netlists are larger than the routed ones, and 2 ns − slack (3.728 / 3.175 ns) is a minimum clock
  period that includes the 0.1 ns clock uncertainty. The paper gives the gain as +17.4 %, computed from the slacks
  in `results/int*/kws_int*_fmax_qor.rpt`; `results/RESULTS.md`, the report and the slides still show +17.5 %,
  which comes from the rounded 268 / 315 MHz.
- **Power** is the core power estimated by the tools without switching activity from simulation, without the external
  input, weight and bias memories, at the slow corner only. Energy per word is active energy only (the block is
  assumed to be clock- and power-gated between words). Timing, hold included, is checked at the slow corner only.
  There is no LVS and no gate-level simulation.
- **Chip area** is the routed block (core plus a 15 µm margin with the pins); the layouts have no I/O pads.
- **Accuracy** on the full test set comes from the Python integer model; the RTL was shown bit-exact on 200 clips.
  The results come from one training run (one binomial standard error is about 0.7 points on 2,430 clips).
- **FPGA:** "same as Python" compares the predicted word (class) only; live-microphone accuracy was not measured;
  the LUT count includes the ROMs that hold the weights and the 200 test clips. The board photos (Fig. 4) show the
  demonstration working for all six words; they do not measure accuracy. The display shows the INT8 answers; in
  words 17 and 18 INT8 and INT4 disagreed (INT8 off then on, INT4 on then off), each matching its Python model.

## References

The references are IEEE style with sentence-case titles, numbered in order of first citation. [1], [3] and
[8]-[13] are also in the report's reference list; [2], [4]-[7] are only in the paper. Checked online in
December 2026: the pages and DOIs of [3] (Jacob et al.), [4] (Moons et al.) and [7] (Price et al.), the month and
DOI of [9] (Davis and Mermelstein), and the volume, issue, month and DOI of [2] (Shan et al.) and [6] (Sze et al.).
Before submission, still confirm on IEEE Xplore the page ranges of [2] and [6] and the details of [5] (Horowitz),
and on crosby3 (`cdnshelp`) the exact titles of the RTL Compiler 14.1 and Innovus 20.1 manuals in [12] and [13].
