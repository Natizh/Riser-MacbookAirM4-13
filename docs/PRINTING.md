# Printing

## Choose a height variant explicitly

The original riser STEP/STL files are all included: reference, **−1 mm**, **−1.5 mm**, and **−2 mm TEST**. Each has about **4.40°** support-plane slope. Reducing pad height does not change the inclination.

The **combined 3MF projects contain −2 mm TEST only**, with the guide that has rear stops. This riser has effectively flush pads and central roof, unlike the reference. For another height, use the corresponding original STL and set its orientation and profile in the slicer.

The K2 Plus combined 3MF places the long axis vertically: about **208.7 mm in printer Z**, using a 90° Y-axis rotation. Installed maximum model heights range from about **18.886 to 16.886 mm**. None of those numbers is layer height.

## My successful v7 print

| Setting | Historical v7 build |
| --- | --- |
| Printer | Creality K2 Plus |
| Nozzle | 0.4 mm |
| Material | Hyper PLA |
| Layer height | 0.20 mm |
| Slicer | Creality Print |

The original v8 3MFs contain preliminary machine/material settings, not G-code or a physically validated v8 preset. Check the actual profile and reslice. Do not globally scale the part to alter height: that changes the working SSD fit too.

The practical printing difficulty was support material entering the SSD cavity. The near-upright orientation kept it more accessible but produced a tall print. Check the layer preview, slot access, retaining features and bed contact for the selected file.

## What to include in a report

- Exact model filename and pad reduction.
- Measured maximum riser height in its assembly axes.
- Printer, filament and layer height, recorded separately.
- Foot contact, rocking, and any added tape/pad/shim thickness.

[Open a print report](https://github.com/Natizh/Riser-MacbookAirM4-13/issues/new?template=fit-report.yml) · [File matrix](MODEL_FILES.md)
