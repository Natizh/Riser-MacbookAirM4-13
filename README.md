<div align="center">

# MacBook Air M4 × Samsung T7

**Integrated SSD storage, with a rear riser built around it.**

[Italiano](README.it.md) · [CAD files & variants](docs/MODEL_FILES.md) · [Design](docs/DESIGN.md) · [Share a print test](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml)

![Direct STL render of the reference geometry, with its two raised lateral pads](assets/cad-reference.png)

<sub>Actual reference geometry matching v7, rendered directly from its STL in Blender. The two raised lateral pads are part of that file. <a href="docs/GEOMETRY_AUDIT.md">Measurements and render sources</a>.</sub>

</div>

## Why I made it

I wanted to keep a **2 TB Samsung T7** with my **13-inch MacBook Air M4 (2025)** without complicating everyday use: no loose drive and minimal cable clutter.

I avoided mounting it behind the screen to keep extra weight and leverage off the display and hinges. Housing it **under the laptop**, inside a printed rear support, felt like the more durable approach for my use. The SSD mount is the main purpose; the lift makes room for it.

## Other models with the same dimensions

Apple lists **304.1 × 215 × 11.3 mm (width × depth × height)** for my [Air 13-inch M4 (2025)](https://support.apple.com/en-lamr/122209) and these other models:

| Model — official Apple specifications | External dimensions | Riser fit status |
| --- | --- | --- |
| [MacBook Air M2 (2022), 13.6-inch display](https://support.apple.com/en-ie/111867) | 304.1 × 215 × 11.3 mm | Same published dimensions; not tested by me. |
| [MacBook Air 13-inch M3 (2024)](https://support.apple.com/en-us/118551) | 304.1 × 215 × 11.3 mm | Same published dimensions; not tested by me. |
| [MacBook Air 13-inch M5 (2026)](https://support.apple.com/en-us/126320) | 304.1 × 215 × 11.3 mm | Same published dimensions; not tested by me. |

I consider these **candidates for a fit test**. The published size does not specify underside contact surfaces, foot positions or hinge clearances; the guide and cable route also need checking on each model. My physical test remains the M4/v7 build described below. Dimensions checked against Apple specifications on 25 November 2026.

## How my v7 is mounted

The Mac rests on **two raised lateral pads**. I put **double-sided tape only on those contact surfaces**, leaving the middle and openings clear. The tape I used has a stated resistance up to **40 °C**.

After mounting it, the **two front feet, on the trackpad side**, stayed above the desk: the Mac rocked when I rested my hands near the front edge. I added small shims of roughly **2 mm beneath both front feet**. With that correction, it is stable in my everyday use.

That test motivated v8's lower lateral pads. One possible cause is the combined height of the pads and double-sided tape: I had not included the tape thickness in the initial sizing. This remains a hypothesis to check with the reduced-height variants.

The openings and extra space above the desk leave room for passive heat dissipation. I have not measured a cooling improvement or the assembly's operating temperature.

## v8 variants

The v8 package contains **height variants, all with the same approximately 4.40° support-plane slope**. I have included all four original STEP/STL pairs:

| Variant | Pad reduction | Maximum CAD height | Step above the central platform |
| --- | ---: | ---: | ---: |
| Reference, identical geometry to v7 | 0 mm | 18.886 mm | ≈2.0 mm |
| v8 −1 mm | 1.0 mm | 17.886 mm | ≈1.0 mm |
| v8 −1.5 mm | 1.5 mm | 17.386 mm | ≈0.5 mm |
| v8 −2 mm **TEST** | 2.0 mm | 16.886 mm | ≈0 mm: effectively flush |

**The combined 3MF contains the −2 mm TEST variant**, not a differently inclined riser. It does not retain the reference model's raised-pad gap. These are CAD dimensions, not measured laptop pitch or proof of stable contact.

The **v7 with front-foot shims is my current setup**. The v8 height variants still need physical tests. [See the actual variants side by side](docs/GEOMETRY_AUDIT.md).

## A cable that stays out of the way

I bought both lengths of [this short U-shaped USB-C cable](https://it.aliexpress.com/item/1005009065780108.html). **The “Long model” is the one that fits my current MacBook Air M4 / Samsung T7 / v7 mounting.** The seller's diagram labels a **57 mm longitudinal body dimension**; this is a listing dimension, not my own measurement.

I can put the Mac in **my carrying case with the riser, SSD and cable left attached**. I can also **slide the T7 out without detaching the riser from the Mac**. I am still using v7 with the front-foot shims; these results do not establish a fit for v8. [Parts, cable dimensions and fit notes](docs/HARDWARE.md).

## My v7 build — photos

Three presentation images based on my physically printed and installed **v7 prototype**, with their home backgrounds replaced by neutral studio-style backgrounds for privacy. The v8 CAD variants pictured elsewhere are **not** physical test results.

| Installed profile | Samsung T7 and USB-C cable | Underside — vented riser |
| :---: | :---: | :---: |
| ![MacBook Air M4 resting on the white rear riser, side profile](assets/photos/v07/installed.jpg) | ![Close-up of the Samsung T7 in the riser and the short USB-C cable](assets/photos/v07/ssd-detail.jpg) | ![Square underside view of the white vented riser mounted near the rear long edge of the MacBook](assets/photos/v07/underside.jpg) |
| The rear riser houses the SSD without mounting anything to the display. | The T7 sits inside the printed slot, connected through a short low-profile USB-C cable. | The printed shell has elongated ventilation slots and sits along the laptop's **long rear edge**. |

**Important v7 fit note:** the two **front rubber feet nearest the user (trackpad side)** are outside these crops. In the actual v7 assembly I added approximately **2 mm shims beneath both front feet**, because the original raised rear pads (including tape thickness) left them hovering above the desk and the laptop rocked. With the shims it sits steadily in my use. The v8 lower-pad variants are intended to address this, but still require a physical fit test.

*These are edited presentation images, not dimensionally accurate CAD drawings. See [the geometry audit](docs/GEOMETRY_AUDIT.md) and [fit notes](docs/FIT_AND_ASSEMBLY.md) for measurements and test limitations.*

## If you print one, I would appreciate your feedback

Please [open a print report](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml) with the **exact filename/height variant**, measured riser height, tape/pad thickness, and whether the Mac sits steadily or rocks. A side photo showing front-foot contact would help. Please keep total riser height and slicer layer height separate.

[Build log](docs/BUILD_LOG.md) · [Printing](docs/PRINTING.md) · [Assembly](docs/FIT_AND_ASSEMBLY.md) · [Origin & attribution](docs/ATTRIBUTION_AND_LICENSE.md)
