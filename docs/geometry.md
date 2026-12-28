# How long were the copper strips?

The ground plane was **1,000 × 1,000 mm**. Two numbers survived in the notebook for the long copper tracks. The distinction matters because a 110 mm change is large relative to this antenna.

![Housing on its ground plane, with an instrument at the lower right](../photos/assembly.jpg)

## A measured span and a drawing dimension

I used the distance between the **outer edges of the two end bridges** where the long tracks meet them. The centre-to-centre distance is slightly shorter. These are visible landmarks. The exact end of a conductor under a fold is harder to see.

The [reference paper, Fig. 1 and Table 1](https://doi.org/10.3390/app10051642) specifies 487 mm for L1. The same number appears alongside a 137 mm dimension marked L2′ on the [workbench photograph](../photos/bridge.jpg).

![Two columns of dimensions on graph paper](../photos/notebook.jpg)

The second set of notes gives a 67.5 mm arm in place of 55 mm. That ratio is about 1.227. Applying it to 487 mm gives **597.7 mm**, close to the apparent 597.5 mm entry. Two such arms with a 2.5 mm gap would span 137.5 mm. This would fit the 137 mm note if it referred to the full transverse span.

## Scaling two photographs

With the plate size recalled, the direct check is simple. The bench photograph puts the outer span at roughly **623 mm** and the centre span at **613 mm**. The outdoor photograph puts the outer span near **632 mm**. These projections use the sheet as the reference surface. The copper sits above it, so they can overestimate the true span.

For a cross-check I extended the four sheet edges to their intersections and mapped the resulting quadrilateral to unit coordinates. Horizontal distances are fractions of the sheet width. The vertical coordinate uses the other sheet dimension.

1. In the bench view, the copper covers about **62.3%** of the sheet width and the bridge centres span **61.3%**. The housing covers about 66.4% of the width and 14.1% of the depth.
2. I fitted both sheet dimensions to the four sides of the instrument. Its nominal case measures 130 × 75 mm. Repeating the fit with the 4.3-inch, 800 × 480 display gives an idea of the uncertainty. The two fits share the same photograph and the case is partly outside the frame.
3. In a separate outdoor view, the outer span covers **63.2%** of the sheet. One corner support is marked 100 mm. If the two rear supports are the same diameter, their apparent widths of 10.62% and 10.41% give about 595 and 608 mm. The near rim yields 569 mm and is especially sensitive to perspective and height.

![The rear supports in the outdoor view](../photos/supports.jpg)

The [marking on the near tube](../photos/pipe.jpg) gives the nominal diameter. Using it for the other supports assumes all four pieces came from the same size of pipe.

| Scale reference | Outer span | Centre span | Approximate body |
| --- | ---: | ---: | ---: |
| Display | 599 mm | 589 mm | 639 × 135 mm |
| Enclosure | 619 mm | 609 mm | 660 × 143 mm |
| Rear supports | 595–608 mm | — | — |

On a one-metre ground plane the two candidates would occupy 48.7% and 59.75% of the width. The measured fractions favour the longer version. The ends of the rails may also lie inside the outer edges of the bridges. The result I would use in a description is **about 600 mm across the copper**. A ruler or a fabrication drawing is still needed before cutting material. The bounds above describe sensitivity to the scale choice. They are not statistical confidence limits.

## Inside the housing

![Three body sections before the copper went on](../photos/housing.jpg)

The published antenna uses 44 ferrite tiles in two layers. The design notes identify the same candidate material, MP2106-0M0. The ferrites were placed under the black 3D-printed sections, which were fastened to the metal sheet. No photograph establishes the actual tile count, internal spacing or material grade. The [dimension table](../data/dimensions.csv) records the source of each value. The body appears to have different proportions from the published design, so scaling every published dimension by the same factor would be speculative.

[Instrument specifications, NanoVNA-F V2 user guide, sections 1–2](https://www.sysjoint.com/ueditor/php/upload/file/PDF/NanoVNA-F%20V2%20Portable%20Vector%20Network%20Analyzer%20User%20Guide%20V2.0.pdf#page=3) · [Back to project](../README.md)
