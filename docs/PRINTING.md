# Printing

## Included v8 files

The [v8 folder](../cad/v08/) contains the riser with **−2 mm support-pad correction** and the updated positioning jig. The 3MF retains a vertical riser placement: its long axis is about **208.7 mm along printer Z**. That is print orientation, not the installed support height.

The separate STL meshes are in millimetres, positioned at the origin. The riser STL is in assembly orientation; choose its print orientation yourself. The STL files carry geometry only, not a machine or material profile.

## My previous successful print

| Setting | v7 build |
| --- | --- |
| Printer | Creality K2 Plus |
| Nozzle | 0.4 mm |
| Material | Hyper PLA |
| Layer height | 0.20 mm |
| Slicer | Creality Print |

These describe the earlier print, not a validated v8 preset. Check the imported machine profile and reslice for your own printer.

The main practical difficulty was support material entering the SSD cavity. A near-upright orientation helped keep the opening accessible, at the cost of a taller, less forgiving print. Inspect the cavity, retaining features and bed contact in the sliced preview.

I previously explored 4 walls, 25–30% gyroid infill and an 8–12 mm brim for the riser. Treat those as starting points to review, rather than fixed requirements. I have not measured long-term material deformation under heat and load.

## Please report the height clearly

- **Variant/correction:** currently the included riser is −2 mm on the support pads.
- **Measured installed-orientation riser height:** maximum bottom-to-top dimension in mm; nominal mesh value is about 16.89 mm.
- **Layer height:** your separate slicer setting, for example 0.20 mm.
- **Result:** steady or rocking, front-foot contact, and any extra pads or shims.

[Open a v8 print report](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml).
