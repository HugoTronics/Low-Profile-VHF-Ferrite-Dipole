# Low-profile VHF ferrite dipole

I built a VHF receiving antenna that could sit flat on a metal surface. The ferrite sits under a black 3D-printed housing. Five pairs of copper strips cross the housing and two narrow tracks run along it. A coaxial cable enters at the centre.

![Low-profile ferrite dipole on the 1 m square ground plane](photos/installed.jpg)

**RF · 3D printing · Fabrication · NanoVNA · Field tests**

[Illustrated article on HugoTronics](https://hugotronics.github.io/vhf-ferrite-dipole/) · [Step-by-step build](docs/construction.md) · [Dimensions](docs/geometry.md) · [Measurements](docs/measurements.md) · [Recorded data](data/)

## From a flat sheet to a working prototype

The starting point was a [published ferrite dipole with a loop feed](https://doi.org/10.3390/app10051642). I wanted to try this approach on a **1 m × 1 m metal ground plane**. I made the carrier and covers in sections, placed the ferrites under the covers and used the printed tabs to screw the assembly to the plate.

![Exploded view of copper, 3D-printed components, ferrite and the ground plane](figures/assembly.svg)

| Printed parts over the ferrites | Fitting the copper tape |
| --- | --- |
| ![Positioning three printed sections on the plate](photos/housing.jpg) | ![Copper following the corner of the printed support](photos/copper.jpg) |

| Mechanical fixing | Central connection |
| --- | --- |
| ![Screw through the printed tab](photos/fixing.jpg) | ![Central coaxial feed and copper tracks](photos/feedpoint.jpg) |

The copper spans about **0.60 m** across the outer bridges. A separate [geometry note](docs/geometry.md) checks two possible dimensions against the photographs. The assembly drawing shows where the parts sit. The exact ferrite count and the original CAD files are missing.

## What the VNA shows

A NanoVNA-F V2 swept 1–500 MHz in 101 points. The readings below come from the marker table on [the clearest screen](photos/vna.jpg). The impedance and reflection readings agree within 0.01 dB when recalculated against 50 Ω.

| Marker | MHz | S11 (dB) | Impedance (Ω) | VSWR | Reflected power |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 100.80 | −0.57 | 3.94 + j59.6 | 30.49 | 87.70% |
| 3 | 200.60 | −3.10 | 9.10 + j8.41 | 5.66 | 48.98% |
| 4 | 300.40 | −4.66 | 17.2 − j26.6 | 3.82 | 34.20% |
| 1 | 375.25 | −20.36 | 59.8 + j3.86 | 1.21 | 0.92% |

![Four discrete readings with the target range shaded](figures/s11.svg)

I was targeting 30–300 MHz. The marker at 300.40 MHz is just outside the target range. The 375.25 MHz reading establishes a good match at that sampled frequency. The exact minimum, usable bandwidth, radiation efficiency and gain remain open questions.

## Outdoor check at 215 MHz

The SML03 generator was set to 215 MHz and 0 dBm. The first test used the sheet lying flat. I then tried several orientations, including a raised position. A narrow line is visible in all three spectrum photographs. The third screen has a higher background and a different reference level. Receiver gain and attenuation were automatic.

| Source setting | Raised sheet |
| --- | --- |
| ![215 MHz generator display](photos/generator.jpg) | ![Antenna on the raised sheet](photos/upright.jpg) |

I remember the weakest signal, **screen C**, occurring with the antenna turned away and the metal ground plane facing the source. The screen does not record an angle. The reference level also changed and the receiver used automatic gain, attenuation and preamp settings. [All three spectrum photos](docs/measurements.md) are preserved as a qualitative orientation test.

## Files and reproducibility

- [Dimensions](data/dimensions.csv) and [photo estimates](data/scale.csv) keep the paper, notebook and reconstruction separate.
- [Marker readings](data/markers.csv) contain 16 observations from four photographs. [Derived values](data/derived.csv) use the reference photograph.
- [Field readings](data/field.csv) are visual estimates from the spectrum grids.
- [Assembly photograph](photos/assembly.jpg), [housing](photos/housing.jpg) and [coaxial feed](photos/feed.jpg) show the physical build.

Run the calculation from the repository root with Python 3. It uses only the standard library and replaces the derived CSV.

```sh
python tools/markers.py
```

A new measurement session should start with the actual dimensions, a documented calibration plane and an exported complex S11 sweep. A fixed source, a reference antenna and a position log would make the outdoor comparison repeatable.
