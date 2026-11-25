# v8 — height variants, original files

All risers retain an approximately **4.40° support-plane inclination**. They differ in pad height, not angle.

| Variant | STEP | STL | Max height | Raised step |
| --- | --- | --- | ---: | ---: |
| Reference / v7 geometry | [STEP](Raiser_v08_RIFERIMENTO_IDENTICO_STAMPATO.step) | [STL](Raiser_v08_RIFERIMENTO_IDENTICO_STAMPATO.stl) | 18.886 mm | ≈2 mm |
| −1 mm | [STEP](Raiser_v08_appoggi_ridotti_1p0mm.step) | [STL](Raiser_v08_appoggi_ridotti_1p0mm.stl) | 17.886 mm | ≈1 mm |
| −1.5 mm | [STEP](Raiser_v08_appoggi_ridotti_1p5mm.step) | [STL](Raiser_v08_appoggi_ridotti_1p5mm.stl) | 17.386 mm | ≈0.5 mm |
| −2 mm TEST | [STEP](Raiser_v08_appoggi_ridotti_2p0mm_TEST.step) | [STL](Raiser_v08_appoggi_ridotti_2p0mm_TEST.stl) | 16.886 mm | ≈0 mm |

**The −2 mm variant has effectively flush pads and central roof.** It does not preserve the raised-pad clearance of the reference or the smaller reductions. None of the reduced-height variants has a confirmed physical fit here.

## Guides

| Shape | STEP | STL |
| --- | --- | --- |
| Side cheeks + rear stops | [STEP](Dima_v08_battute_verticali_lati_retro.step) | [STL](Dima_v08_battute_verticali_lati_retro.stl) |
| Side cheeks only | [STEP](Dima_v08_battute_verticali_solo_lati.step) | [STL](Dima_v08_battute_verticali_solo_lati.stl) |

## Projects

- [Vertical K2 Plus prototype](PIATTO_UNICO_K2Plus_v08_VERTICALE_PROTOTIPO.3mf): **−2 mm TEST** plus guide with rear stops. Riser long axis is printer Z, about 208.7 mm.
- [Geometry-only layout](PIATTO_UNICO_v08_GEOMETRIA_SENZA_PROFILO.3mf): **−2 mm TEST** plus the same guide.
- [Guide only](SOLO_DIMA_v08_K2Plus.3mf): guide with rear stops; no riser.

The projects retain their supplied configuration; they are not pre-sliced or physically validated v8 presets. Check the chosen file, machine settings and layer preview before printing.

[Measured geometry](../../docs/GEOMETRY_AUDIT.md) · [All file details](../../docs/MODEL_FILES.md)
