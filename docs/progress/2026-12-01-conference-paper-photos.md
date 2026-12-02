# Board photos, pin diagram, report Figure 20, 10-minute speech and IEEE conference paper

- **Date:** 2026-12-01 (finished 2026-12-02)
- **Author:** sarreola07
- **Branch / commit:** `sergio/conference-paper`, fast-forwarded into `main` (this commit)
- **Machine(s):**
  - Linux (cloud session): photo crops, slides, report, paper, speech;
  - the board photos come from chit2000's live session on the Nexys A7-100T (shared in the team chat).

## What was done
- **Board photos** (`docs/report/screenshots/fpga/`):
  - `F1`–`F6` are live words 15 to 20 from the PC microphone: YES, NO, OFF, ON, LEFT, RIGHT. `F7` is all six in a 3×2
    grid.
  - They were cropped from a screenshot of the team chat; the crops hold only the photos, with no names or timestamps.
  - What the LEDs show, checked by zooming in:
    - in every photo, LED11 (self-test passed), LED10 (word from the microphone) and LED13 (INT8 and INT4 both equal
      Python) are on;
    - in words 17 and 18 the precisions disagreed: INT8 heard OFF then ON, INT4 heard ON then OFF
      (LED6–4 = 010, then 011), and each matched its own Python model.
- **Slides** (the online deck, now 15 slides):
  - **New slide 6, "Chip Interface and Pins":** a pin diagram of `kws_int8` / `kws_int4`.
    - Control pins are on the left, the weight memory on top, the input memory at the bottom and the bias memory on
      the right.
    - The pins total 74 / 58; the 16 INT8-only data pins are drawn in blue.
    - The left and right edges run bottom to top, as Innovus places them, checked against
      `results/int8/layout/1_floorplan.png`.
    - It is drawn by `docs/slides/Arreola_Nguyen_make_pinout_slide.py`.
  - **Slide 12** shows the six photos.
  - **Slide 1** has the presentation date, December 3, 2026.
  - **Speaker notes** on every slide are now a 10-minute speech for one presenter: key points, a cue and the
    speech.
    - The printable version is `docs/slides/Arreola_Nguyen_KWS_Speaker_Script.md` / `.pdf`: a timing table, the speech
      and 12 likely questions with answers.
- **Report** (34 pages, was 33):
  - the photo grid is Figure 20 in §4.6, with one sentence that refers to it;
  - the cover is dated December 3, 2026;
  - §4.3 no longer says that RTL Compiler used wire-load models: its area report shows `Wireload <none>` and a net
    area of 0;
  - the table of contents was updated.
- **Conference paper** (`docs/paper/`): IEEE conference format (`IEEEtran`), 6 pages, US Letter, two columns.
  - Fig. 1 is a TikZ block diagram, Fig. 2 the weight histograms, Fig. 3 the two layouts at the same scale and Fig. 4
    the photo grid.
  - Tables: accuracy, design parameters, ASIC results, FPGA results.
  - 14 references.
  - Five independent checks (numbers, IEEE format, references, the diagram against the RTL, and a referee read), then
    a round of fixes.
- **File names:** `CLAUDE.md` now requires the prefix `Arreola_Nguyen_` on every new code file and deliverable. Existing
  files keep their names.

## How to reproduce / load it
```bash
# where: laptop with TeX Live (or upload docs/paper to Overleaf: main file Arreola_Nguyen_KWS_Paper.tex, pdfLaTeX)
cd docs/paper
latexmk -pdf -outdir=../../work/paper -interaction=nonstopmode -halt-on-error Arreola_Nguyen_KWS_Paper.tex
cp ../../work/paper/Arreola_Nguyen_KWS_Paper.pdf .
```
```bash
# where: laptop, repo root. Paper figures (numpy, matplotlib, Pillow), then the pin-diagram slide for the deck
python docs/paper/Arreola_Nguyen_make_paper_figures.py
python docs/slides/Arreola_Nguyen_make_pinout_slide.py pinout.html
```
```bash
# where: laptop with pandoc. Speaker script: print work/speaker_script.html to PDF from a browser (Letter)
pandoc docs/slides/Arreola_Nguyen_KWS_Speaker_Script.md -s -o work/speaker_script.html
```
- **The pin-diagram slide:** upload `pinout.html` to the deck as `project/slides/pinout.html`, after "architecture"
  in `project/deck.json`.
- **The report PDF** was exported with LibreOffice (`soffice --headless --convert-to pdf`). If you export from Word
  instead, update the table of contents first.

## Files added / changed
| File | What it is | Used by |
|------|-----------|---------|
| `docs/report/screenshots/fpga/F1…F7_*.jpg` | the six board photos and the grid | slides, report Figure 20, paper Fig. 4 |
| `docs/paper/Arreola_Nguyen_KWS_Paper.tex`, `.pdf` | the IEEE conference paper | submission |
| `docs/paper/Arreola_Nguyen_make_paper_figures.py`, `figures/` | makes the paper's figures from repo files | the paper |
| `docs/paper/README.md` | how to build the paper (Overleaf, latexmk), checks, sources, caveats | both partners |
| `docs/slides/Arreola_Nguyen_make_pinout_slide.py` | writes slide 6 (pin diagram) | the online deck |
| `docs/slides/Arreola_Nguyen_KWS_Speaker_Script.md`, `.pdf` | the 10-minute speech, timing and Q&A | rehearsing, presenting |
| `docs/report/EE5113_Final_Project_Report.docx`, `.pdf` | Figure 20, December 3 cover, §4.3 wording | submission |
| `CLAUDE.md` | the `Arreola_Nguyen_` file-name rule; the paper build command | every session |
| `docs/SETUP.md` | §8: building the paper and the speaker script | both partners |
| `README.md`, `docs/slides/README.md` | status rows, repo map, progress row; slide 6 row; speaker notes | everyone |
| `.gitignore` | LaTeX helper files in `docs/paper` | |

## Results
| Item | Result |
|------|--------|
| Paper | 6 pages, US Letter, every font embedded (no Type 3), no overfull boxes, no undefined references; authors only Sergio Arreola and Anh Nguyen |
| Speech | 1,345 words, 617 s in total (each slide has its own time) |
| Report | 34 pages; the table of contents matches the PDF (Conclusion 24, References 24, Appendix 25) |
| Pins | INT8 74, INT4 58 (16 INT8-only data pins) |

## Problems hit & fixes
- **Photo quality:** only the chat's preview images were available: 332 px wide for the small photos, 663 px for the
  large ones. That is enough for the slides and the paper; the originals would be sharper.
- **Pin diagram edges:** the first version drew the left and right edges upside down. With `io_order = default`,
  Innovus fills those edges bottom to top. Fixed after a check against the floorplan picture.
- **Word 17:** its INT8/INT4 disagreement was missed at first because that photo is small. An independent check found
  it, and every caption was corrected.
- **Wire-load claim:** the report and a draft answer said RTL Compiler used wire-load models; its reports show none.
  Both are corrected.
- **Max clock gain:** the paper gives +17.4 %, from the exact slacks (268.3 / 315.0 MHz). `results/RESULTS.md`, the
  report and the slides give +17.5 %, from the rounded 268 / 315 MHz.
- **Report PDF fonts:** after TeX Live was installed, LibreOffice picked a different math font. The report PDF is
  rendered with a font configuration that hides the TeX fonts, so it matches the earlier PDF.

## Next steps
- [x] PowerPoint and PDF of the slides: `docs/slides/Arreola_Nguyen_KWS_Slides.pptx` and `.pdf`
      (2026-12-02; see the update below).
- [ ] Share the deck with chit2000 from its Share menu; it is still private.
- [ ] Rehearse with the script; aim for 10:00 to 10:30.
- [ ] Optional: replace the photo crops with the original photos from the chat.
- [ ] Optional, on crosby3: confirm the manual titles for paper references [12] and [13]. Capture the INT4 layout
      again with instance names hidden (paper Fig. 3).

## Update 2026-12-02: PowerPoint and PDF of the slides
- **What:** the VLSI "PPT Slides" submission (due Dec 2) needed a PowerPoint file.
  - `docs/slides/Arreola_Nguyen_KWS_Slides.pptx`: 15 slides, 16:9, 9 MB. Each slide is one full-slide picture
    (2560×1440) with alt text, and the speaker notes hold the speech (key points, cue, speech).
  - `docs/slides/Arreola_Nguyen_KWS_Slides.pdf`: the same 15 slides as a vector PDF.
- **How:**
  - the online deck's files and images were read from the deck;
  - the slides were rendered in headless Chromium at 2× with the deck's own fonts, Inter and Space Grotesk
    (`@fontsource/inter` and `@fontsource/space-grotesk` 5.1.1 from npm);
  - the PowerPoint was built with python-pptx 1.0.2.
- **Checks:**
  - python-pptx reopens the file: 15 slides, notes on each;
  - LibreOffice opens it and converts it to a 15-page PDF;
  - all 15 slides looked at.
- **Limit:** the slide text is part of each picture. For editable text, export from the deck's Download menu and replace
  both files.

