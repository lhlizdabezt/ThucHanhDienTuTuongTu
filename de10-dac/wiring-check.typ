#set document(title: "LM324 converter | Breadboard and simulation checks", author: "Luong Hai Long")
#set page(paper: "a4", margin: (x: 18mm, y: 16mm))
#set text(font: "Times New Roman", size: 11.5pt, lang: "en", region: "US", fill: rgb("#132c3f"))
#set par(leading: 0.64em, spacing: 0.68em)
#let ink = rgb("#006964")
#show heading: set text(font: "Linux Biolinum", fill: ink)
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14pt)
#show heading: set block(above: 12pt, below: 6pt)
#show link: underline
#text(font: "Linux Biolinum", size: 10.5pt, weight: "bold")[ANALOG ELECTRONICS LABORATORY #h(1fr) ETC00083  /  EXERCISE 10]
#line(length: 100%, stroke: 0.8pt + ink)
= Where the 3-bit DAC clips
#text(size: 10.5pt)[Luong Hai Long #h(1fr) December 2026]

The ladder still produces eight distinct voltage levels when the LM324 output stops rising. The two test points below separate the behavior of the resistor network from the amplifier’s output swing.

== Breadboard connections
The lab drawing shows the LM324 in a 14-pin package across the center gap, with pin 1 at F21. Within a numbered column, A–E form one node and F–J form a separate node. The board uses shared 5~V and ground rails. The input code reads $b_2 b_1 b_0$, with 0~V for a zero and 5~V for a one.

#table(
 columns: (26%, 1fr), inset: (x: 6pt, y: 6pt), align: left,
 stroke: (x: none, y: 0.4pt + rgb("#aac2c2")),
 fill: (x, y) => if y == 0 {rgb("#def0ec")},
 table.header([*Network*], [*Connections in the original 5~V layout*]),
 [20~kΩ branches], [R8 from E2 to F2, R7 from E5 to F5, R6 from E11 to F11 and R5 from E17 to F17. Ground A2 and join J2 to J5.],
 [Code inputs], [A17 carries $b_2$, A11 carries $b_1$ and A5 carries $b_0$. The drawing shows 000.],
 [10~kΩ series arms], [R4 from H5 to H11 and R3 from G11 to G17. Join H17 to H23 at pin 3.],
 [Feedback], [R2 (1~kΩ) from J21 to J28. Join G28 to G22 at pin 2. R1 (1~kΩ) runs from I22 to I30. Ground G30.],
 [Supply and output], [H24 supplies +5~V to pin 4. A24 grounds pin 11. The meter reads H21 at pin 1 relative to the same ground.],
)

== Check the two nodes
For code $D = 4 b_2 + 2 b_1 + b_0$, the unloaded ladder gives $V_"DAC" = (5 " V") D / 8$. The nominal closed-loop gain is $1 + R_2 / R_1 = 2$, so code 011 calls for 3.75~V at the output.

#align(center)[#image("dac-midpoints.png", width: 98%)]
#text(size: 10pt)[*Fig. 1.* LTspice simulation with a 5~V supply. The dots are interpolated values 0.5~ms into each 1~ms code interval. The steps show the midpoint levels and omit transition detail.]


#v(4pt)
At code 011 the model gives 1.875~V at the ladder and 3.494~V at the output. The breadboard reading was 3.55~V. From 100 through 111 the model gives 3.495~V and the worksheet records 3.60~V. A separate simulation with +12~V and −1~V rails reproduced all eight ideal output levels within 1.05~mV. Only the 5~V circuit was measured.


#v(4pt)
#text(size: 10pt)[*Sources.* Exercise 10 wiring drawing, worksheet and archived transient files. Package pins follow Texas Instruments, #link("https://www.ti.com/lit/ds/symlink/lm324.pdf#page=3")[LM324 datasheet, Fig. 5-1]. #link("https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.3/de10-dac")[Code and data].]
