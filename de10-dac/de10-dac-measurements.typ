#set document(
  title: "3-Bit R-2R DAC Bench Measurements",
  author: "Luong Hai Long",
)
#set page(paper: "a4", margin: (x: 22mm, y: 20mm))
#set text(font: "Times New Roman", size: 11pt, lang: "en", region: "US")
#set par(leading: 0.65em)

= 3-Bit R-2R DAC Bench Measurements

Luong Hai Long \
Analog Electronics Laboratory (ETC00083), December 7, 2026

== Circuit operation

The R-2R resistor ladder converts a three-bit input code into a weighted analog voltage. The LM324 amplifies the ladder voltage by a factor of two in a non-inverting configuration. The ideal output increases by 1.25 V per code, from 0.00 V to 8.75 V.

== Recorded results

The breadboard and LTspice circuit used a single 5 V supply. Simulated voltages are rounded to 0.001 V. Each breadboard entry is the single recorded reading for that code.

#table(
  columns: (auto, 1fr, 1fr, 1fr),
  align: (center, right, right, right),
  inset: (x: 8pt, y: 5pt),
  stroke: 0.45pt,
  table.header([*Input code*], [*Ideal (V)*], [*LTspice (V)*], [*Breadboard (V)*]),
  [000], [0.00], [0.041], [0.30],
  [001], [1.25], [1.251], [1.251],
  [010], [2.50], [2.500], [2.47],
  [011], [3.75], [3.494], [3.55],
  [100], [5.00], [3.495], [3.60],
  [101], [6.25], [3.495], [3.60],
  [110], [7.50], [3.495], [3.60],
  [111], [8.75], [3.495], [3.60],
)

== Observations

At code 011, the measured 3.55 V and simulated 3.494 V both fell below the ideal 3.75 V. The simulated output leveled off at about 3.495 V, and the breadboard readings remained at 3.60 V from 100 through 111. These plateaus are consistent with the limited positive output swing of the LM324 on a 5 V supply.

At code 000, the measured 0.30 V exceeded the simulated 0.041 V. Check the logic-low input levels and measurement ground before assigning a cause to the offset.
