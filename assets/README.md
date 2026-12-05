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

`photos/v07/` contains the three presentation images used in both READMEs: `installed.jpg`, `ssd-detail.jpg` and `underside.jpg`. They are based on the physical v7 build, with home backgrounds replaced by neutral backgrounds for privacy. They remain separate from the CAD renders and do not establish dimensions or a physical v8 fit. See the [photo notes](photos/v07/README.md). The previous generated hero illustrations and schematic image set have been removed from the live presentation.
