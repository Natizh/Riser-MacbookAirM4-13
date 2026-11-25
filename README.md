<div align="center">

# MacBook Air M4 × Samsung T7

**Integrated SSD storage, with a rear riser built around it.**

[Italiano](README.it.md) · [Model files](cad/v08/) · [Design notes](docs/DESIGN.md) · [Share a v8 test](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml)

![Studio illustration showing the riser's two lateral contact pads](assets/hero-lateral-pads.png)

<sub>Illustrative studio render showing the two lateral contact pads, styled with AI. Exact model geometry: <a href="assets/cad-v08-mesh.png">CAD preview</a>. Physical build photos below will show v7.</sub>

</div>

## Why I made it

I wanted to keep a **2 TB Samsung T7** with my **13-inch MacBook Air M4 (2025)** without complicating everyday use: no loose drive and minimal cable clutter.

I avoided mounting it behind the screen to keep extra weight and leverage off the display and hinges. Housing it **under the laptop**, inside a printed rear support, felt like the more durable approach for my use.

The SSD mount is the main purpose. The slight lift is a consequence of giving it a place to live.

## A few design choices

| Choice | My reasoning |
| --- | --- |
| **SSD underneath** | Keep the drive with the laptop while leaving the display free of added weight. |
| **Openings through the body** | Avoid enclosing the underside and SSD in a solid block; leave paths for air and heat to escape. |
| **More clearance above the desk** | The lift leaves more space below the Mac than resting it directly on its feet. That may help passive cooling, but I have not measured a thermal improvement. |
| **One rear piece + removable jig** | Keep the assembly simple and make centered placement easier to repeat. |

## Two lateral contact pads

The Mac rests on the **two lateral support pads**. In my v7 build, I applied **double-sided tape only to those two contact surfaces**; the central platform and ventilation openings remain clear. The tape I used is rated for temperatures up to **40 °C**.

## A cable that stays out of the way

I have ordered both variants of [this short USB-C cable](https://it.aliexpress.com/item/1005009065780108.html) and will try them when they arrive. My aim is to route it close to the body, leave it connected between uses, and put the whole assembly in my carrying case without a loose cable loop.

For a similar build, I would look for a **short data cable with a low-profile angled or U-shaped connector**, long enough to follow the actual route without tension. A small amount of slack at the ports matters more than choosing the absolute shortest cable. I will compare the two variants for reach, connector protrusion and clearance inside my case before choosing which one to keep fitted.

[Parts, cable selection and fit notes](docs/HARDWARE.md).

## Where the project stands

| Version | What I have so far |
| --- | --- |
| **v7 — physical build** | Printed and fitted with the T7. In my fit test, the front feet needed roughly **2 mm shims** to stop rocking. The flat positioning jig also needed tape to stay aligned. |
| **v8 — latest design revision** | Updated jig with upright locating tabs and revised support pads. The included file uses the **−2 mm pad correction**; its overall model height is about **16.89 mm**. I still need a physical stability test before calling the fit settled. |

Fit corrections and earlier attempts are in my [build log](docs/BUILD_LOG.md).

## My v7 build

Photos of my **mounted v7 prototype** will go here. They document v7; v8 still needs its own fit test.

| Installed view | Underside & SSD | Side profile & feet |
| :---: | :---: | :---: |
| ![v7 installed-view photo placeholder](assets/photos/v07/installed.jpg) | ![v7 underside photo placeholder](assets/photos/v07/underside.jpg) | ![v7 side-profile photo placeholder](assets/photos/v07/side-profile.jpg) |

## Printing v8? I would appreciate your feedback

Please [open a fit report](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml) with **the file/correction, measured riser height in mm, and whether the Mac sits steadily or rocks**. Riser height and slicer layer height are separate measurements.

A side photo of foot contact, printer/material and any shims would help me refine the height. Front shim thickness does not directly determine the rear pad correction.

## Files & notes

- **[v8 3MF + STL files](cad/v08/)** — the 3MF includes the riser and updated positioning jig; the STL files contain the separate meshes.
- [Printing](docs/PRINTING.md) · [Fit & assembly](docs/FIT_AND_ASSEMBLY.md)
- [Origin & attribution](docs/ATTRIBUTION_AND_LICENSE.md) — I adapted an existing MakerWorld riser; redistribution terms still need checking before a public CAD release.

Feedback from real prints would be very welcome.
