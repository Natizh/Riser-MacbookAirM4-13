# Files and variant selection

The STEP/STL/3MF files here are copied unchanged from the supplied `T7_M4_v08_Raiser.zip` package. I have kept their original names so that variant selection is explicit.

## Risers — each name is available as STEP and STL

| Stem in `cad/v08/` | Pad reduction | Max height | Pad-to-platform step | Support slope |
| --- | ---: | ---: | ---: | ---: |
| `Raiser_v08_RIFERIMENTO_IDENTICO_STAMPATO` | 0 mm | 18.886 mm | ≈2.0 mm | ≈4.40° |
| `Raiser_v08_appoggi_ridotti_1p0mm` | 1.0 mm | 17.886 mm | ≈1.0 mm | ≈4.40° |
| `Raiser_v08_appoggi_ridotti_1p5mm` | 1.5 mm | 17.386 mm | ≈0.5 mm | ≈4.40° |
| `Raiser_v08_appoggi_ridotti_2p0mm_TEST` | 2.0 mm | 16.886 mm | ≈0 mm | ≈4.40° |

All have approximately 208.7 × 70 mm plan dimensions. The reference STEP and the original v7 source STEP describe the same solid: both directional Boolean differences have zero volume in the audit. Their exported STL bytes need not match, because tessellation/export can differ.

The −2 mm variant removes the full nominal 2 mm raised step. It is a height experiment, not a corrected-angle release. The support-plane angle is measured relative to the model's XY base plane, along its 70 mm depth; it is not the actual laptop pitch in a mounted test.

## Positioning guides

Both variants have STEP and STL files:

- `Dima_v08_battute_verticali_lati_retro`: upright side cheeks and rear stops.
- `Dima_v08_battute_verticali_solo_lati`: upright side cheeks, without the added rear stops.

The **with-rear-stops** guide is the one in the prepared 3MF projects. Their bounding dimensions are both about 317 × 84.4 × 10 mm; this overall box alone does not distinguish the two shapes.

## 3MF projects

| File | Actual contents |
| --- | --- |
| `PIATTO_UNICO_K2Plus_v08_VERTICALE_PROTOTIPO.3mf` | −2 mm TEST riser, rotated vertically, and the guide with rear stops as separate objects. Printer Z height is about 208.7 mm. |
| `PIATTO_UNICO_v08_GEOMETRIA_SENZA_PROFILO.3mf` | The same −2 mm TEST riser and guide, in a geometry-only layout; no validated printer profile. |
| `SOLO_DIMA_v08_K2Plus.3mf` | Only the guide with rear stops. No riser. |

The vertical build rotation is **90° about the original Y axis**; it is a print-orientation transform. It does not alter the approximately 4.40° slope built into the part.

STL coordinates are in millimetres. STEP files retain the CAD surfaces; these are editable solids, not the original parametric feature history. The `cad/v07/` directory preserves the original v7 riser and flat-guide source STEP/STL files.

The earlier repository aliases `riser-v08-minus2mm.stl` and `positioning-jig-v08.stl` have been replaced by the original explicit filenames. The former represented the −2 mm TEST geometry; it was not a separate angle variant.

[CAD folder](../cad/v08/) · [Measurements and true renders](GEOMETRY_AUDIT.md) · [Printing](PRINTING.md) · [Attribution](ATTRIBUTION_AND_LICENSE.md)
