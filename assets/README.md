# Images and source geometry

All current CAD images are direct Blender renders of original supplied STL files. Geometry is not edited to make the presentation prettier.

| Image | Exact source in `cad/v08/` |
| --- | --- |
| `cad-reference.png` | `Raiser_v08_RIFERIMENTO_IDENTICO_STAMPATO.stl` |
| `cad-v08-minus1.png` | `Raiser_v08_appoggi_ridotti_1p0mm.stl` |
| `cad-v08-minus1p5.png` | `Raiser_v08_appoggi_ridotti_1p5mm.stl` |
| `cad-v08-mesh.png` | `Raiser_v08_appoggi_ridotti_2p0mm_TEST.stl` |
| `cad-reference-underside.png` | Reference STL, rigidly rotated for an underside view. |
| `cad-jig-v08.png` | `Dima_v08_battute_verticali_lati_retro.stl` |

The [manifest](render-manifest.json) records input and image hashes. The [audit](../docs/GEOMETRY_AUDIT.md) compares the actual height variants.

`photos/v07/` contains the three clearly labelled placeholders for future real-build v7 photos. Those remain separate from all CAD renders. The previous generated hero illustrations and schematic image set have been removed from the live presentation.
