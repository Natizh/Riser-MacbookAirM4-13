# Design notes

I started with a storage problem: I wanted my external SSD to travel with the laptop without becoming another loose item to manage.

## Why below the laptop

A drive on the back of the display adds mass and a lever arm to the lid and hinges. I chose an underside mount to avoid that extra lid load. I expect this arrangement to suit long-term use better, but I have not performed a hinge-wear comparison.

The rear support houses the Samsung T7 and leaves space for a short USB-C connection. I have ordered both variants of the [linked short USB-C cable](HARDWARE.md) and will test them when they arrive. The aim is a compact route close to the body so the cable can stay connected when put away; neither variant's fit has been confirmed yet.

## Openings and clearance

I included openings so the support would not form a completely closed block around the drive and laptop underside. The raised position also increases the gap above the desk compared with the stock feet. Both are intended to leave room for passive heat dissipation. I have no controlled temperature measurements yet, so I do not claim a cooling or performance gain.

## Fit and placement

I widened the SSD cavity locally by about 0.8 mm per side after a nominal-width sample failed. I kept the thickness fit that had worked, rather than scaling the entire support.

The removable jig helps center the part. The v7 flat guide needed tape; the v8 guide adds upright side tabs and rear locating stops.

| Reference | Nominal / model dimension |
| --- | ---: |
| MacBook Air 13″ M4 (2025) body | 304.1 × 215 × 11.3 mm |
| Samsung T7 | 85 × 57 × 8 mm |
| Included v8 riser, −2 mm pads | about 208.70 × 70.00 × 16.89 mm |
| Nominal centering margin | about 47.7 mm per side |

The v8 height is the mesh bounding height in assembly orientation, not the laptop's lift or a slicer layer height. The supplied 3MF places the riser vertically for printing, with its long axis about 208.7 mm high.

## Why I still need height feedback

My v7 fit test needed roughly 2 mm shims under the front feet to stop rocking. That observation prompted support-pad changes, but front shim height and rear pad correction are different measurements. Earlier design work explored −1, −1.5 and −2 mm; the file currently included is the **−2 mm** revision only.

![Exact v8 mesh preview](../assets/cad-v08-mesh.png)
