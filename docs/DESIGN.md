# Design notes

I started with a storage problem: I wanted my external SSD to travel with the laptop without becoming another loose item to manage.

## Storage under the laptop

Mounting the T7 under the Mac avoids adding its mass to the display and hinges. I chose that arrangement for everyday use and expected durability, without a comparative hinge-wear test. I bought both lengths of the linked short cable and use the **“Long model”**, with a seller-labelled 57 mm longitudinal body dimension. My current M4/T7/v7 assembly fits inside my own carrying case with the SSD and cable left attached. The T7 can also be slid out without detaching the riser from the Mac. [Cable dimensions and fit record](HARDWARE.md).

## Other laptops with the same published size

Apple lists the same 304.1 × 215 × 11.3 mm external dimensions for the 13-inch-class Air M2 (2022), M3 (2024) and M5 (2026). I have listed them as candidates for fit testing, with [official sources and test status](../README.md#other-models-with-the-same-dimensions). I have not verified the riser, jig or cable route on those models; identical published dimensions alone do not establish matching contact geometry.

## Lateral pads and mounting

The **v7/reference** geometry has two raised pads at the short ends. Each original upper pad face spans about 18 × 70 mm in XY projection, with a nominal 2 mm step above the central roof. The wider transitions beside those faces are part of the solid too.

In my physical v7 build, I put double-sided tape only on the lateral contact surfaces. The tape I used has a stated resistance up to 40 °C. I left the center and openings free of adhesive; the tape rating is not a measurement of the assembly temperature.

## Why I reduced the v8 contact pads

With v7 mounted using double-sided tape, the two front feet on the trackpad side stayed above the desk and the laptop rocked when I rested my hands near the front edge. Roughly 2 mm shims beneath both front feet made my current setup stable in everyday use.

That observation motivated the lower v8 lateral contact pads. I suspect the combined pad and tape height may have contributed: I had not included the tape thickness in the initial sizing. This is a proposed explanation, not an isolated measurement of the cause. The v8 variants still need physical testing.

## What v8 actually changes

The reduced-height files trim the two pads and their inward transitions, while keeping the support slope at about **4.40°**. The nominal 1 / 1.5 / 2 mm reductions leave approximately **1 / 0.5 / 0 mm** of raised step above the central roof.

In particular, **−2 mm makes the lateral contact planes effectively flush with the central roof**. The original recessed-center arrangement cannot be assumed for that variant. Tape thickness and the actual laptop underside also affect contact, so the physical v7 mounting result is not proof of a v8 fit.

The support-plane angle is measured against the model's XY base plane along the 70 mm depth. It is not the mounted Mac's measured inclination. Lowering the pads does not recalibrate that angle.

## Openings and desk clearance

The model has real rounded roof openings, internal slot geometry and underside ventilation slots. The current images render those exact features from the supplied STL files. The holes and lift leave space for passive heat dissipation; I have no measured cooling or performance result.

## Fit and positioning

The earlier SSD cavity was widened locally by roughly 0.8 mm per side after a failed sample fit. I kept the thickness fit that worked. The flat v7 positioning guide needed tape; the two v8 guides add upright side cheeks, either with or without rear stops.

| Reference | Nominal / measured CAD value |
| --- | ---: |
| MacBook Air 13″ M4 (2025) body | 304.1 × 215 × 11.3 mm |
| Samsung T7 | 85 × 57 × 8 mm |
| Riser plan size | about 208.7 × 70 mm |
| Maximum riser heights, reference / −1 / −1.5 / −2 | 18.886 / 17.886 / 17.386 / 16.886 mm |
| Nominal centering margin | about 47.7 mm per side |

[Actual variant views and measurements](GEOMETRY_AUDIT.md) · [File selection](MODEL_FILES.md)
