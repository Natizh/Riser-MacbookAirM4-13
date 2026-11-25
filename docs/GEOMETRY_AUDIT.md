# Measured geometry and faithful renders

## What was measured

I checked the original STEP solids from `T7_M4_v08_Raiser.zip`, rather than inferring shape from an illustration or a filename. CadQuery 2.7.0 reports one valid solid for each riser and guide. The [machine-readable report](geometry-measurements.json) records file hashes, bounds, face normals, volumes and the measured pad step.

The reference STEP matches `cad/v07/Raiser_v07_provato.step`: the Boolean difference in each direction has zero volume. This confirms geometric identity, not the tolerances or performance of a printed part.

## Height is not inclination

| Original riser stem | Max height | Pad step above center | Left/right pad slope |
| --- | ---: | ---: | ---: |
| `Raiser_v08_RIFERIMENTO_IDENTICO_STAMPATO` | 18.885980 mm | ≈2.000 mm | ≈4.399816° |
| `Raiser_v08_appoggi_ridotti_1p0mm` | 17.885980 mm | ≈1.000 mm | ≈4.399816° |
| `Raiser_v08_appoggi_ridotti_1p5mm` | 17.385980 mm | ≈0.500 mm | ≈4.399816° |
| `Raiser_v08_appoggi_ridotti_2p0mm_TEST` | 16.886206 mm | ≈0.000 mm | ≈4.399816° |

All have roughly 208.7 × 70 mm plan dimensions. The central roof plane is approximately 4.400000°; the tiny sub-micrometre pad/roof residual in the −2 mm model is numerical/model precision, not a useful designed gap. At y = 35 mm the measured difference is about −0.000113 mm, rounded to zero above.

The angle is relative to the model's XY base plane, changing elevation along the **70 mm depth**. It does not measure the actual laptop pitch, which depends on the chassis, feet, location, tape and contacts. The height reductions leave this angle unchanged.

## Actual variants, same render setup

| Reference / v7 geometry — raised step ≈2 mm | v8 −1 mm — raised step ≈1 mm |
| :---: | :---: |
| ![Reference geometry rendered from its original STL](../assets/cad-reference.png) | ![Minus 1 mm geometry rendered from its original STL](../assets/cad-v08-minus1.png) |
| v8 −1.5 mm — raised step ≈0.5 mm | v8 −2 mm TEST — effectively flush |
| ![Minus 1.5 mm geometry rendered from its original STL](../assets/cad-v08-minus1p5.png) | ![Minus 2 mm geometry rendered from its original STL](../assets/cad-v08-mesh.png) |

The −2 mm file genuinely has no raised-pad step like the reference. Adding raised shoulders to its image would misrepresent that variant. The reference's tape-on-side-pads mounting description therefore cannot be treated as proof of equal center clearance for every v8.

## Underside and positioning guide

| Reference underside | v8 guide with rear stops |
| :---: | :---: |
| ![Actual underside ventilation geometry](../assets/cad-reference-underside.png) | ![Actual upright positioning guide with rear stops](../assets/cad-jig-v08.png) |

## Which geometry is in the combined 3MF?

The original `PIATTO_UNICO_K2Plus_v08_VERTICALE_PROTOTIPO.3mf` is the **−2 mm TEST** riser and the **side-plus-rear-stop guide**. The riser is rotated −90° about Y for printing; its 208.7 mm length becomes printer Z. This orientation does not modify the part's slope.

The original 3MF is byte-identical to the copy initially included in the repository. The earlier `riser-v08-minus2mm.stl` alias had the same vertex geometry as the original −2 mm STL after reorientation/translation, within the checked 0.0001 mm coordinate rounding. The problem was the missing variant context and the inconsistent generated illustrations, not a newly designed inclination.

## How the current images are made

The current figures are direct Blender 4.3.2 / Cycles CPU renders of the original supplied STL files. The only geometry transform for scene units is millimetres to metres; the underside view also uses a rigid 180° rotation. There are **no shape modifiers, no added pads, no regenerated holes, and no AI image editing**. Materials, lights and camera affect appearance only. STL tessellation is retained; the exact CAD surfaces remain in the STEP files.

The [render manifest](../assets/render-manifest.json) maps each image to its original STL and SHA-256 hashes. The files `hero-v08.png` and `hero-lateral-pads.png`, along with the previous schematic image set, have been removed from the current repository presentation.

To reproduce the measurements and views from the repository root:

```sh
python tools/measure_models.py
blender -b -t 8 --python tools/render_models.py
```

The measurement script needs CadQuery; the render script runs inside Blender and reads the binary STL files directly. These checks establish the digital geometry, not a successful v8 print or loaded thermal performance.
