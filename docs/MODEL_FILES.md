# Model files

The [v8 CAD folder](../cad/v08/) contains:

| File | Contents |
| --- | --- |
| `PIATTO_UNICO_K2Plus_v08_VERTICALE_PROTOTIPO.3mf` | Supplied project with the −2 mm riser and upright positioning jig; riser placed vertically. |
| `riser-v08-minus2mm.stl` | Riser mesh extracted from the 3MF, in assembly orientation. |
| `positioning-jig-v08.stl` | Positioning jig mesh extracted from the same 3MF. |

STL coordinates are in millimetres. Mesh shape was preserved; the extracted meshes were translated to the origin and the riser was rigidly reoriented. STL is not an editable parametric CAD source. No STEP or source build script is included.

Riser bounding dimensions in assembly orientation: about **208.70 × 70.00 × 16.89 mm**. The 3MF's vertical placement is about **208.7 mm in printer Z**. Neither value is slicer layer height.

Only the −2 mm variant is currently supplied. v8 is the latest design revision, with physical fit and stability still awaiting confirmation. See [attribution](ATTRIBUTION_AND_LICENSE.md) for source-model rights.
