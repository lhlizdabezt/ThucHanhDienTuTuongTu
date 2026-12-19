#set document(title: "LM324 common-mode rejection and output clipping", date: datetime(year: 2026, month: 12, day: 19))
#set page(paper: "a4", margin: (x: 19mm, y: 18mm))
#set text(font: "Times New Roman", size: 11.8pt, lang: "en", region: "US", fill: rgb("#162733"))
#set par(leading: 0.55em)
#show math.equation: set text(font: "Cambria Math")
#let label(txt, size: 14pt) = text(font: "Linux Biolinum", weight: "bold", size: size, fill: rgb("#14596a"), txt)
#label[Analog Electronics Laboratory   /   06] #h(1fr) #label[LTspice 26.1.1]
#line(length: 100%, stroke: 0.7pt + rgb("#a3441e"))
#text(size: 21pt, weight: "bold")[LM324 common-mode rejection and output clipping]

Three LM324 amplifiers form an instrumentation amplifier on a single 5 V supply. Each 1 kHz input has a 2 V offset and a 10 mV peak amplitude. The simulation ran for 10 ms at 27 °C with a maximum step of 10 µs. The analysis excludes the first 2 ms.

#label[How resistor mismatch affects rejection]

The two input amplifiers use 99 kΩ feedback resistors and share a 2 kΩ gain resistor. The four 10 kΩ resistors in the difference stage give a nominal gain of one. With identical input signals, divide the peak-to-peak output voltage by the input swing to find the common-mode gain.

$ A_(d,0) = 1 + (2 times 99 "kΩ")/(2 "kΩ") = 100, quad A_"cm" = (V_("out","pp"))/(20 "mV"), quad "CMRR"_"est" = 20 log_10 (A_(d,0)/A_"cm") " dB" $

Across ten draws with a 5% tolerance on all seven resistors, estimated rejection ranged from 63.86 dB to 89.41 dB. The calculation uses nominal differential gain. Measuring the differential gain for each draw would require the same resistor values in a second simulation.

#image("lm324-response.png", width: 100%, alt: "Rejection for ten resistor draws and the clipped output for opposite inputs.")
#text(size: 10.4pt)[*Fig. 1.* Left, the estimates for identical inputs. Right, the circuit with nominal resistors and a phase difference of 180°. The dashed curve assumes a linear response with no supply limits.]

#label[Why the gain depends on the measurement]

With opposite phases, the input difference spans 39.99 mV. The output ranges from 4.43 mV to 1.987 V. The negative half-cycle clips near ground, which reduces the ratio of the two peak-to-peak swings to *49.58 V/V*. A sinusoidal fit at 2.1, 2.2, 2.3, and 2.4 ms gives *99.39 V/V* over the positive portion of the waveform.

With nominal resistors and identical inputs, the simulated output swing is about 86 nV. Solver settings and trace precision can affect such a small signal. All results describe the simulated circuit.

#line(length: 100%, stroke: 0.5pt + rgb("#14596a"))
#text(size: 10.4pt)[#link("https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.4/lab-06/rejection")[*Source data and method*] #h(1fr) Three schematics, three CSV files, and a Python check]
