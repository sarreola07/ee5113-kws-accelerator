---
title: "Speaker Script"
header-includes: |
  <style>
  body { font-family: "Inter", "DejaVu Sans", "Liberation Sans", Arial, sans-serif; font-size: 11pt; line-height: 1.45; color: #14213D; max-width: 7.2in; margin: 0 auto; }
  h1 { font-size: 22pt; margin: 0 0 4pt; } h1 + p { margin-top: 0; color: #5B6577; }
  h2 { font-size: 14pt; margin: 18pt 0 6pt; border-bottom: 2px solid #D9DEE6; padding-bottom: 3pt; break-after: avoid; }
  h3 { font-size: 12pt; margin: 16pt 0 4pt; color: #A34A16; break-after: avoid; }
  table { border-collapse: collapse; width: 100%; font-size: 10pt; table-layout: auto; } td:nth-child(2), th:nth-child(2) { width: 62%; } col { width: auto !important; } th, td { border-bottom: 1px solid #D9DEE6; padding: 3pt 6pt; text-align: left; }
  .slide { break-inside: avoid; } .speech { font-size: 12pt; line-height: 1.55; background: #F4F6F9; border-left: 4px solid #2A78D6; padding: 8pt 12pt; margin: 6pt 0; }
  .cue { color: #5B6577; font-style: italic; margin: 2pt 0; } .src { color: #5B6577; font-size: 8.5pt; } ul { margin: 2pt 0 4pt; }
  .qa { break-inside: avoid; margin-bottom: 8pt; }
  @page { size: Letter; margin: 0.6in 0.7in; }
  </style>
---

**Low-Precision Hardware Accelerator for Voice Keyword Recognition** · EE 5113 VLSI System Design, UTSA  
Sergio Arreola and Anh Nguyen · Presentation: December 3, 2026

## How to use it

- **Length:** about 10 minutes: 1,345 spoken words, 617 seconds in total. One speaker for the team, in the "we" voice.
- **The same text is in the deck's speaker notes**, so it shows in PowerPoint's presenter view after you export the deck.
- **Rehearse** it aloud two or three times with a timer and aim for 10:00 to 10:30. If you run long, drop "That goes into a 32-entry hidden buffer." on slide 5 and the self-test sentence on slide 13.
- **Key points** are what to remember if you look up from the page; the **cue** is what to point at.

## Timing

| # | Slide | Time | Starts at |
|---|---|---|---|
| 1 | Low-Precision Hardware Accelerator for Voice Keyword Recognition | 23 s | 0:00 |
| 2 | Outline | 18 s | 0:23 |
| 3 | Problem and System | 44 s | 0:41 |
| 4 | Network and Quantization | 56 s | 1:25 |
| 5 | Accelerator Architecture | 52 s | 2:21 |
| 6 | Chip Interface and Pins | 38 s | 3:13 |
| 7 | Design Flow | 36 s | 3:51 |
| 8 | Accuracy | 46 s | 4:27 |
| 9 | Bit-Exact Verification | 40 s | 5:13 |
| 10 | Chip Layouts | 39 s | 5:53 |
| 11 | INT8 vs INT4 | 64 s | 6:32 |
| 12 | FPGA Demonstration | 58 s | 7:36 |
| 13 | Design Exploration | 32 s | 8:34 |
| 14 | Summary | 28 s | 9:06 |
| 15 | Conclusion and Next Steps | 43 s | 9:34 |
| | **Total** | **617 s** | ends at **10:17** |

## The speech

<div class="slide">

### Slide 1 · Low-Precision Hardware Accelerator for Voice Keyword Recognition — about 23 s (starts 0:00)

**Key points**

- Sergio Arreola and Anh Nguyen
- INT8 and INT4: routed layouts, FPGA board
- Headline: half the estimated power for 1.5 points

<p class="cue">Cue: Face the room, not the screen.</p>

<p class="speech">Hello, everyone. We're Sergio Arreola and Anh Nguyen. We built the same voice-keyword accelerator twice, with 8-bit and with 4-bit integers, and took both to routed chip layouts and an FPGA board. The short version: 4 bits halved the estimated power and cost 1.5 points of accuracy. Here's how.</p>

</div>

<div class="slide">

### Slide 2 · Outline — about 18 s (starts 0:23)

**Key points**

- Five sections, in course order
- Results are the biggest part
- Ends with limits and next steps

<p class="cue">Cue: Keep it quick; don't read the rows.</p>

<p class="speech">We follow the course's five sections, from the problem through the design and tools to the results. Results take the most time: watch for the INT8-versus-INT4 table and the FPGA board demo. We end with limits and next steps. So, what's the problem?</p>

</div>

<div class="slide">

### Slide 3 · Problem and System — about 44 s (starts 0:41)

**Key points**

- Always-on detector: power and area matter
- Question: savings versus accuracy cost
- PC: 250 MFCC values; chip: six words

<p class="cue">Cue: Point at the PC half, then the chip half of the figure.</p>

<p class="speech">Keyword spotting is the always-on part of a voice assistant. A small detector listens for a few words and wakes the rest of the system. Because it never turns off, its power and area matter more than speed. So we asked: how much area and power does lower precision save, and how much accuracy does it cost? The figure shows how we split the work. On the PC, one second of audio becomes 250 MFCC values, a compact summary of its spectrum. The PC rounds them to integers. The chip runs a small neural network and picks one of six words. Let's start with that network.</p>

</div>

<div class="slide">

### Slide 4 · Network and Quantization — about 56 s (starts 1:25)

**Key points**

- 23,154 clips; 2,430 for testing
- 250 to 32 to 6: 8,192 weights
- QAT per bit width; INT4 has 15 levels

<p class="cue">Cue: Point at the three histograms, left to right.</p>

<p class="speech">We used Google's Speech Commands dataset, keeping only our six words: just over 23,000 one-second clips, 2,430 of them for testing. Each clip becomes 25 frames of 10 MFCCs, so 250 inputs. The network is deliberately small: 32 hidden neurons and 6 outputs, which is 8,192 weights. We trained it first in 32-bit floating point, FP32. Then, for each bit width, we fine-tuned it with quantization-aware training, or QAT. That means the rounding to integers happens during training, so the model learns to live with it. The histograms show the first-layer weights: smooth in FP32, up to 255 levels in INT8, and only 15 in INT4. Now, the hardware that runs it.</p>

</div>

<div class="slide">

### Slide 5 · Accelerator Architecture — about 52 s (starts 2:21)

**Key points**

- One shared MAC for all 8,192 products
- Accumulator 23 or 15 bits, no overflow
- 8,270 cycles: 82.7 µs at 100 MHz

<p class="cue">Cue: Trace one neuron on the diagram: bias, MAC, post.</p>

<p class="speech">The diagram shows one multiply-accumulate unit, a multiplier and an adder, reused for every weight. For each neuron, a state machine loads the bias and adds up all the products. Then ReLU zeroes the negatives, and a rounding shift with saturation brings the result back to 8 or 4 bits. That goes into a 32-entry hidden buffer. The second layer reuses the same hardware, and an argmax picks the highest-scoring word. The accumulator is 23 bits at INT8 and 15 at INT4, so it can never overflow. Weights, biases and inputs stay in memories outside the chip, read in the same cycle. One word takes 8,270 cycles: 82.7 microseconds at 100 megahertz. Here are its pins.</p>

</div>

<div class="slide">

### Slide 6 · Chip Interface and Pins — about 38 s (starts 3:13)

**Key points**

- Control pins left; memories on three sides
- 74 pins INT8, 58 pins INT4
- Blue: 16 INT8-only data pins

<p class="cue">Cue: Point at the blue pins.</p>

<p class="speech">This is the pinout. Both chips have the same pins, except the data widths. On the left are the control pins: clock, reset and start come in; busy, done and the 3-bit word number go out. The three memories sit outside the chip: weights on top, inputs at the bottom, and biases on the right. The blue pins exist only on the INT8 chip. Going to 4 bits removes 16 data pins, so it's 74 pins against 58. The layouts use these same pin sides. Next, the tools that got us there.</p>

</div>

<div class="slide">

### Slide 7 · Design Flow — about 36 s (starts 3:51)

**Key points**

- Python integer model is the golden reference
- RTL Compiler and Innovus, TSMC 180 nm
- Same Verilog goes to the FPGA

<p class="cue">Cue: Sweep left to right along the Innovus strip.</p>

<p class="speech">Our flow has five stages. In Python we train, quantize and export the weights. The integer model there is our golden reference: the hardware must match it exactly. We simulate the Verilog against it in Vivado or Icarus. RTL Compiler synthesizes it with the TSMC 180-nanometer cell library on the course server, and Innovus places and routes it. The strip shows the INT8 chip at each step, from floorplan to final layout. Finally, Vivado builds the same Verilog for the FPGA board. So, how accurate is it?</p>

</div>

<div class="slide">

### Slide 8 · Accuracy — about 46 s (starts 4:27)

**Key points**

- FP32 86.0%, INT8 86.7%, INT4 85.1%
- INT4 costs 1.5 points versus INT8
- QAT wins back 1.4 points at INT4

<p class="cue">Cue: Point at the INT4 tile when you say 1.5 points.</p>

<p class="speech">On the 2,430 test clips, the floating-point model scores 86.0 percent. INT8 scores 86.7, slightly higher, which is probably just noise. INT4 scores 85.1, so going from 8 to 4 bits costs 1.5 points. Meanwhile, the weights shrink from 32 kilobytes to 8, and then to 4. Quantization-aware training matters most at 4 bits: with plain rounding, INT4 only reached 83.7 percent, so retraining won back 1.4 points. The INT8 and INT4 numbers come from our Python integer model. The next slide shows how we checked the hardware against it.</p>

</div>

<div class="slide">

### Slide 9 · Bit-Exact Verification — about 40 s (starts 5:13)

**Key points**

- 200 real clips, every layer compared
- Zero mismatches at INT8 and INT4
- 176 and 177 of 200, same as Python

<p class="cue">Cue: Point at the two zeros.</p>

<p class="speech">We checked the Verilog bit for bit. Python exports the weights, 200 real test clips and every expected result as memory files. The testbench runs every clip through the RTL and compares every hidden value, every output score and the final word with Python. That's 6,400 hidden values, 1,200 scores and 200 words per precision, with zero mismatches for both. On this small sample the hardware gets 176 words right at INT8 and 177 at INT4, exactly like Python. Let's look at the chips themselves.</p>

</div>

<div class="slide">

### Slide 10 · Chip Layouts — about 39 s (starts 5:53)

**Key points**

- Same scale: INT4 has 41% less area
- Slack +0.079 and +0.228 ns at 100 MHz
- Innovus DRC, connectivity, antenna: clean

<p class="cue">Cue: Point left for INT8, right for INT4.</p>

<p class="speech">Here are both routed chips at the same scale, INT8 on the left. INT4 is smaller: about 47,000 square micrometers against 79,000, or 41 percent less area. Each chip holds only the compute logic; the weights are off chip. Both meet timing at 100 megahertz at the slow, worst-case corner. Their setup slack, the time to spare in each clock cycle, is positive. Both also pass Innovus design-rule checks, the manufacturing width and spacing rules, plus connectivity and antenna checks. Now, all the numbers side by side.</p>

</div>

<div class="slide">

### Slide 11 · INT8 vs INT4 — about 64 s (starts 6:32)

**Key points**

- 1.5 points buy 41% less area
- Power 3.84 to 1.92 mW; energy halves
- Caveats: estimated power, synthesis-only max clock

<p class="cue">Cue: Point at the caveat line at the bottom.</p>

<p class="speech">This table is our main result. Going from INT8 to INT4 costs 1.5 points of accuracy. In return, the chip area drops 41 percent, and the estimated power halves, from 3.84 to 1.92 milliwatts. That's the Innovus estimate at the slow corner. It uses a default switching activity, not one from simulation, and it leaves out the weight memory. Both versions take the same 8,270 cycles, so the energy per word halves too: about 318 against 159 nanojoules. In separate synthesis-only runs pushed for speed, INT4 also reaches a 17.5 percent higher clock: 315 against 268 megahertz. Its narrower multiplier and adder shorten the critical path. But those runs aren't the routed chips, which we timed only at 100 megahertz. Then we put the same design on a real board.</p>

</div>

<div class="slide">

### Slide 12 · FPGA Demonstration — about 58 s (starts 7:36)

**Key points**

- Self-test: 176 and 177, all match Python
- PC clips 400/400; text-to-speech 12/12
- Live words shown; accuracy not measured

<p class="cue">Cue: Point at word 17 (top right) and word 18 (bottom left).</p>

<p class="speech">Both accelerators share one bitstream on a Nexys A7 board, at 50 megahertz. At power-on, the board runs all 200 test clips on INT8, then INT4: 176 and 177 right, every answer the same as Python. For live words, the PC records each word, computes the same 250 MFCC inputs, and sends them over USB. Over that link, all 200 test clips matched Python on both precisions, and all 12 text-to-speech words were right. The photos show six live words in a row, one of each, with the INT8 answer on the display. In words 17 and 18 the precisions disagreed, but the LEDs show each matched its own Python model. Same as Python means the same predicted word. And we haven't measured live accuracy. We also explored another design.</p>

</div>

<div class="slide">

### Slide 13 · Design Exploration — about 32 s (starts 8:34)

**Key points**

- Earlier version: block-RAM-style memories
- Kept: trained model, full flow, board demo
- Carry forward: INT6, unit tests, VCD power

<p class="cue">Cue: Point at the right-hand column.</p>

<p class="speech">Earlier, we built a version with block-RAM-style memories, shown on the right. We kept the final design for its trained model, finished chip flow, board-tested demo and deeper verification. The earlier version has ideas worth carrying forward: a 6-bit version, fifteen unit tests to automate, a simulation dump for activity-based power, and block-RAM-friendly memories. We also simulated a stricter board self-test that checks every score. So, what's the bottom line?</p>

</div>

<div class="slide">

### Slide 14 · Summary — about 28 s (starts 9:06)

**Key points**

- Estimated power and energy per word: half
- Chip area: 41% less
- Accuracy: 1.5 points, 86.7 to 85.1%

<p class="cue">Cue: Slow down; this is the takeaway.</p>

<p class="speech">To sum up the trade-off: going from INT8 to INT4 halves the estimated power and the energy per word. It takes 41 percent less chip area. And it costs 1.5 points of accuracy, from 86.7 to 85.1 percent. For an always-on keyword detector, that's a good trade. Here's what we delivered, and what's still open.</p>

</div>

<div class="slide">

### Slide 15 · Conclusion and Next Steps — about 43 s (starts 9:34)

**Key points**

- All five proposal objectives, plus FPGA demo
- Limits: estimates, slow corner, no LVS
- Next: live accuracy, activity power, INT6

<p class="cue">Cue: Pause before the takeaway, then thank the room.</p>

<p class="speech">We delivered all five proposal objectives and added the FPGA demo. Two things changed: we used TSMC 180 nanometers and RTL Compiler, not 45 nanometers and Genus, and we moved the weights off chip. Our limits: a synthesis-only max clock, and power without simulated activity or the weight memory. We checked only the slow corner, with no LVS or gate-level simulation. Next, we'll measure live accuracy, then activity-based power and INT6. Our takeaway: 4 bits halved the estimated power and cost only 1.5 points of accuracy. Thank you, we're happy to take questions.</p>

</div>

## Likely questions and answers

<div class="qa">

**Q1. Why does INT8 score higher than FP32, and INT4 higher than INT8 on the 200 test clips?**

Probably just noise: INT8 got 17 more of the 2,430 test clips right than FP32, less than one point, and plain rounding to INT8 already scored 86.1 percent, about the same as FP32 at 86.0. QAT then fine-tuned it for up to 30 more epochs with the rounding included, keeping the epoch-29 model, so 8 bits lose nothing measurable here. On the 200-clip subset INT4 happened to get one more clip right, 88.5 against 88.0 percent, while on the full test set INT8 leads, 86.7 against 85.1; those 200 clips prove that the hardware matches Python, not which model is better.

<span class="src">Sources: results/python/results.csv; results/python/confusion_FP32.csv and confusion_INT8-QAT.csv; results/python/history.csv; python/config.py; python/train.py; weights/int8/summary.txt; weights/int4/summary.txt; docs/report/EE5113_Final_Project_Report.docx (sections 2.1 and 4.1)</span>

</div>

<div class="qa">

**Q2. 86 percent seems low for only six words. Why?**

The network is deliberately tiny, one hidden layer of 32 neurons and 8,192 weights, so the hardware stays small and one word needs only about 8,000 multiply-accumulates; a bigger network would score higher. Our question was what INT4 saves against INT8 on the same network and the same 2,430 test clips. The biggest single error is left heard as yes, and on and off are the pair both models confuse most.

<span class="src">Sources: docs/report/EE5113_Final_Project_Report.docx (section 2.1); python/config.py; results/python/confusion_INT8-QAT.csv and confusion_INT4-QAT.csv</span>

</div>

<div class="qa">

**Q3. In the INT4 chip, are only the weights 4-bit, or the activations too? And how did you size the accumulator?**

Everything that goes into the multiplier has the same width, 8 or 4 bits: the weights, the 250 inputs and the 32 hidden values, so INT4 really uses a 4-by-4 multiplier; each layer's weights share one symmetric scale, so the largest weight maps to 127 or 7. Only the biases and the accumulator are wide, 23 or 15 bits, and the golden model sizes the accumulator for the worst case, all 250 products at their largest plus the largest bias and the rounding term: about 4.04 million for INT8, which fits in 23 signed bits, and 12,297 for INT4, which fits in 15. So no input can overflow it, and the Python model also checks for overflow every time it runs.

<span class="src">Sources: docs/report/EE5113_Final_Project_Report.docx (Table 2, section 2.2); rtl/kws_top.v; python/quant.py (weight_scale, build_int_model, int_forward); results/python/qmodel_int8.npz and qmodel_int4.npz; weights/int8/kws_params.vh and weights/int4/kws_params.vh</span>

</div>

<div class="qa">

**Q4. Why TSMC 180 nm and RTL Compiler instead of the proposal's 45 nm and Genus, and why are the weights in external memory?**

The class server, crosby3, is set up with the TSMC 180 nanometer library from HW7, and RTL Compiler is the synthesis tool used in class, with basically the same commands as Genus; both versions use the same library and flow, so the comparison is fair, but the absolute numbers are for 180 nanometers. That library has no memory compiler, and 64 kilobits of weights in flip-flops would be about 200 times the 314 flip-flops in our whole INT8 core, so the chip would be many times bigger and the difference between INT8 and INT4 would be hidden. So the weights sit in an external memory that the chip reads in the same cycle, and the cost is that its area and power are not in our numbers.

<span class="src">Sources: docs/report/EE5113_Final_Project_Report.docx (sections 2.3 and 3.6); rtl/kws_accel.v; results/RESULTS.md (flip-flops)</span>

</div>

<div class="qa">

**Q5. If INT8 reaches 268 MHz, why does the routed INT8 chip have only 0.079 ns of slack at 100 MHz? And why is INT4 faster?**

The two numbers use different constraints and different netlists. At 100 megahertz we keep 3 of the 10 nanoseconds for the external memory to return its data, the routed worst path runs from the x_data input through the multiply-add tree into the accumulator, and RTL Compiler's area recovery traded the spare slack for smaller cells, down to 1 picosecond in synthesis. The 268 and 315 megahertz come from separate synthesis-only runs at a 2 nanosecond target with no I/O delay, so they describe the core alone, and there INT4's narrower multiplier and adder shorten the critical path from 3.73 to 3.17 nanoseconds.

<span class="src">Sources: results/int8/kws_int8_final_timing.rpt; results/int8/kws_int8_time.rpt and kws_int8_fmax_time.rpt; flow/tsmc18/kws.sdc and kws_fast.sdc; results/RESULTS.md; docs/report/EE5113_Final_Project_Report.docx (Table 8, sections 3.4 and 4.2)</span>

</div>

<div class="qa">

**Q6. How realistic are the power numbers?**

They are estimates: Innovus used a default switching activity of 0.2 with no activity file from simulation, only the slow corner was checked, and the external weight memory, which in a real chip could use more power than the math, is not included. RTL Compiler's own estimate, made before placement and routing, is higher, 5.19 milliwatts for INT8 and 2.33 for INT4, but both tools agree that INT4 uses about half the power of INT8. So we trust the ratio more than the absolute milliwatts.

<span class="src">Sources: results/int8/kws_int8_innovus_power.rpt; results/RESULTS.md; docs/report/EE5113_Final_Project_Report.docx (sections 4.3 and 4.5)</span>

</div>

<div class="qa">

**Q7. Where does the power go, and why does INT4 halve it?**

About three quarters of the INT8 estimate is the flip-flops and the clock tree: the sequential cells take 2.29 of the 3.84 milliwatts and the clock network 0.58, because every flip-flop is clocked every cycle and there are no clock-gating cells. INT4 has 170 flip-flops instead of 314, a hidden buffer half as wide and a 4-by-4 multiplier, so its estimate halves, and leakage is only about 1 microwatt in this 180 nanometer library. One word takes only 82.7 microseconds, so gating the clock or switching the core off between words would save more in an always-on detector, but we haven't measured that.

<span class="src">Sources: results/int8/kws_int8_innovus_power.rpt; results/int4/kws_int4_innovus_power.rpt; results/int8/kws_int8_clock_tree.rpt; results/RESULTS.md; docs/report/EE5113_Final_Project_Report.docx (sections 2.4 and 4.3)</span>

</div>

<div class="qa">

**Q8. If the bit width halves, why does the chip area drop only 41 percent? Does it include I/O pads?**

Part of the logic doesn't shrink: the address counters, the state machine and the neuron counters are the same in both chips, because there are still 8,192 weights and 250 inputs, so the cell area drops about 46 percent, not 50. The chip area drops a bit less, 41 percent, because the 15 micrometer margin around the core, which holds the power ring, is the same on both and is a bigger share of the smaller one. There are no pads: each layout is a block with its 74 or 58 pins on the edge, placed from our pin files, so a packaged chip would add a pad ring.

<span class="src">Sources: docs/report/EE5113_Final_Project_Report.docx (sections 3.5 and 4.2); results/RESULTS.md; flow/tsmc18/pnr_flow.tcl; flow/tsmc18/kws_int8.io and kws_int4.io</span>

</div>

<div class="qa">

**Q9. What was the hardest problem in the ASIC flow?**

The first Innovus run stopped at clock tree synthesis with no buffers found; the real cause was much earlier in the log, where Innovus read 0 cells, because loading the MMMC file before the LEF made it drop every cell, and sourcing it after init_design, as in HW7, fixed it. The second run stopped at placement with IMPSP-9099, because RTL Compiler had used scan flip-flops for 68 percent of the registers as cheap enable flops, so we told synthesis to avoid them, which cost about 6 percent of cell area. The design has no scan chain at all, so a real tape-out would also need scan insertion and test patterns.

<span class="src">Sources: docs/report/EE5113_Final_Project_Report.docx (section 4.4); results/RESULTS.md; flow/tsmc18/pnr_flow.tcl and syn_flow.tcl</span>

</div>

<div class="qa">

**Q10. What does clean mean for the layouts? Did you run LVS, check hold at the fast corner, or test the netlist?**

Clean means the Innovus design-rule, connectivity and antenna checks found no violations, and both chips meet hold after routing, with 0.259 and 0.256 nanoseconds of slack, but our MMMC setup from HW7 uses slow.lib for both the setup and the hold views, so hold was checked only at the slow corner. We ran no LVS, no equivalence check and no IR-drop analysis, and no gate-level simulation either, because our testbench reads internal signals of the core. The FPGA demo runs the same RTL, not the tsmc18 netlist, and compares only the predicted word, so those checks would be needed before a tape-out.

<span class="src">Sources: results/int8/kws_int8.drc.rpt, kws_int8.conn.rpt, kws_int8.antenna.rpt and the int4 reports; results/int8/timing/kws_int8_postRoute_hold_hold.summary.txt and the int4 file; flow/tsmc18/pnr_flow.tcl; docs/progress/2026-11-20-design-comparison-board-check.md; tb/tb_kws.v; docs/slides/README.md (caveats); docs/report/EE5113_Final_Project_Report.docx (section 4.6)</span>

</div>

<div class="qa">

**Q11. Why does the FPGA run at 50 MHz instead of 100 MHz?**

The core needs same-cycle memory reads, so on the Artix-7 the weights and the 200 test clips sit in LUT-based ROMs, not block RAM, and an earlier build at 100 megahertz missed timing by 4.4 nanoseconds, so the board runs at 50 megahertz from an MMCM. In the current build the worst path, from the input counter through the test-clip ROM read and the multiply-add into the accumulator, takes 18.8 nanoseconds, about two thirds of it routing, which leaves 1.116 nanoseconds of setup slack. One word still takes only 165 microseconds.

<span class="src">Sources: results/fpga/nexys4ddr/timing_summary.rpt; fpga/kws_fpga_core.v; results/RESULTS.md; docs/progress/2026-11-19-combined-design.md</span>

</div>

<div class="qa">

**Q12. How accurate is the live microphone demo, and which precision was right in words 17 and 18?**

We haven't measured it yet, so we don't quote a number: the photos show the demo working, not its accuracy, and can't tell which precision was right in words 17 and 18. LED13 shows that each accelerator gave its own Python model's answer, so that split comes from the two quantized models, which confuse on and off more than any other pair, 54 test clips for INT8 and 66 for INT4. Even on the dataset's own test clips the models score 86.7 and 85.1 percent, and live audio differs from them: it comes from the laptop microphone in our room, and the PC's word finder triggers above three times the room noise, keeps the loudest second and scales it to the typical training loudness.

<span class="src">Sources: docs/progress/2026-11-20-fpga-microphone.md; docs/progress/2026-11-20-design-comparison-board-check.md; docs/slides/README.md (caveats, slide 12); fpga/kws_fpga_top.v (LED13); results/python/confusion_INT8-QAT.csv and confusion_INT4-QAT.csv; docs/report/EE5113_Final_Project_Report.docx (section 4.6)</span>

</div>
