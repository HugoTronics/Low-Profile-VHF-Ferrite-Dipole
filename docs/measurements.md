# Reading the instruments

## Reflection at the port

![NanoVNA marker table and Smith chart](../photos/vna.jpg)

The yellow trace is S11 log magnitude, 2 dB per division. The cyan overlay is a Smith chart. At the bottom of the dip the yellow trace runs out of grid. The numeric table still gives a value. The linear spacing is (500 − 1) / 100 = 4.99 MHz.

The [assembly view](../photos/assembly.jpg) shows a matching display and marker layout. The [first](../photos/control-18.jpg), [second](../photos/control-22.jpg) and [third](../photos/control-23.jpg) control photographs show small changes at the same four frequencies. At 375.25 MHz they span −20.39 to −20.33 dB including the main photograph. Those four screens could represent consecutive sweeps in one session. Their spread does not establish accuracy.

Photo 21 is the source for impedance. At 300.40 MHz the marker table reads about 17.2 Ω in its real part while the live header appears closer to 17.1 Ω. I kept the table value consistently. Empty impedance entries in the CSV refer to control photographs used only for the reflection magnitude.

The display appears to read **OSLT c\***. The [user guide](https://www.sysjoint.com/ueditor/php/upload/file/PDF/NanoVNA-F%20V2%20Portable%20Vector%20Network%20Analyzer%20User%20Guide%20V2.0.pdf#page=3) describes a lowercase c as interpolated calibration and an asterisk as data still in working memory. The reference plane, cable correction and calibration standards are unknown.

For a real reference impedance of 50 Ω the calculations are

```text
|Γ| = 10^(S11_dB / 20)
VSWR = (1 + |Γ|) / (1 − |Γ|)
Reflected percentage = 100 × |Γ|²
Cross-check in dB = 20 × log10 |(Z − 50) / (Z + 50)|
```

These describe reflection at the measurement plane. Power accepted there can be dissipated in the assembly and cable. S11 alone cannot give realized gain. No complex sweep file was recovered. There is no VNA marker at 215 MHz.

## Outdoor reception

![Generator output enabled at 215 MHz, 0 dBm](../photos/generator.jpg)

The generator shows 0 dBm, equivalent to 1 mW at its output under matched conditions. The photographs also show a wideband whip and a 50 Ω input connected by coax to the prototype. The software identifies a BB60C receiver. The source display identifies an SML03 generator. Cable loss and transmitted field strength are unknown. I started with the 1 m × 1 m sheet flat, then tried several orientations. The letters identify photographs, not a time sequence. I cannot assign individual angles to A and B.

The span is 175–225 MHz at 5 MHz per horizontal division. The 215 MHz line is two divisions from the right. Resolution and video bandwidths are both 30 kHz. Vertical spacing is 10 dB per division. Gain, attenuation and the preamplifier are in automatic mode in all three images. The settings show a flat-top filter, average detector and power units. Sweep times below come from the plot footer. Estimates are rounded from the screen grid and may be off by several decibels.

| Screen | Reference | Peak, approximate | Local background, approximate | Apparent separation |
| --- | ---: | ---: | ---: | ---: |
| A | −10 dBm | −61 dBm | −86 dBm | 25 dB |
| B | −10 dBm | −60 dBm | −86 dBm | 26 dB |
| C | 0 dBm | −67 dBm | −76 dBm | 9 dB |

### A · 13 ms sweep

![First screen, clear 215 MHz line](../photos/trace-a.jpg)

### B · 14 ms sweep

![Second screen, comparable line](../photos/trace-b.jpg)

### C · 14 ms sweep · ground plane probably facing the source

![Third screen, higher displayed background](../photos/trace-c.jpg)

I remember the weakest trace appearing when I turned the plate so the metal face was between the transmitter and the dipole. This is the probable setup for C. The photograph of the raised assembly establishes that the plate moved, but was not recorded in sync with a particular screen.

A and B look similar within the reading precision. C combines a weaker apparent peak with a higher displayed background. Its changed reference level matters when comparing vertical positions. From A to C the signal drops by roughly 6 dB, while the nearby displayed background rises by roughly 10 dB. The peak therefore stands out by about 16 dB less. Neither of these differences establishes a front-to-back ratio. At 215 MHz a free-space wavelength is about 1.39 m. A one-metre sheet is a finite reflector, and diffraction and reflections from the surroundings can also contribute. Source-off records, fixed receiver settings, a reference substitution and a record of the angles would help establish a radiation pattern.

[Screen data](../data/field.csv) · [Back to project](../README.md)
