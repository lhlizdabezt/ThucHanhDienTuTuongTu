#set document(title: "3-Bit R-2R DAC Verification", author: "Luong Hai Long")
#set page(paper: "a4", margin: (x: 20mm, y: 16mm))
#set text(font: "Times New Roman", size: 11pt, lang: "en", region: "US")
#set par(leading: 0.6em)

= 3-Bit R-2R DAC Verification

Luong Hai Long \
Analog Electronics Laboratory | December 2026

== Circuit and method

The DAC uses a 10 kΩ and 20 kΩ R–2R ladder with 0 V and 5 V logic levels. Two 1 kΩ feedback resistors set the LM324 non-inverting stage to a gain of 2. For binary code $D = 4 b_2 + 2 b_1 + b_0$, the ideal ladder node is $V_"DAC" = (5 " V" / 8) D$ and the ideal amplifier output is $V_"out, ideal" = (1.25 " V") D$.

LTspice 26.1.1 applied codes 000 through 111 in sequence and measured the output 0.5 ms into each 1 ms interval. The laboratory breadboard used a single 5 V supply. A separate simulation used +12 V and −1 V rails with the same logic voltages.

#figure(
  image("dac-code-sweep.png", width: 92%),
  caption: [Voltage by input code. Breadboard points use the readings recorded in the original laboratory worksheet.],
)

== Results

#table(
  columns: (auto, 1fr, 1fr, 1fr, 1fr),
  align: (center, right, right, right, right),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.35pt,
  table.header([*Code*], [*Ideal (V)*], [*5 V simulated (V)*], [*5 V breadboard (V)*], [*Headroom sim. (V)*]),
  [000], [0.00], [0.041], [0.30], [0.001],
  [001], [1.25], [1.251], [1.251], [1.251],
  [010], [2.50], [2.500], [2.47], [2.501],
  [011], [3.75], [3.494], [3.55], [3.751],
  [100], [5.00], [3.495], [3.60], [5.001],
  [101], [6.25], [3.495], [3.60], [6.251],
  [110], [7.50], [3.495], [3.60], [7.500],
  [111], [8.75], [3.495], [3.60], [8.750],
)

The 5 V circuit departed from the ideal slope at code 011. The breadboard plateaued at about 3.6 V and the model plateaued near 3.495 V. LM324 output swing and high-side input common-mode headroom constrain the single-supply circuit. The headroom simulation followed all eight ideal levels within 2 mV in this model. The worksheet records one breadboard reading per code, so it does not establish measurement uncertainty or repeatability.

#link("https://www.ti.com/product/LM324")[Texas Instruments LM324 product documentation and datasheet]
