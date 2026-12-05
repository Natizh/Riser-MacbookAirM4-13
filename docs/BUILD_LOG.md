# My build log

## v5 — first fit sample

The first small holder sample accepted the 8 mm thickness, but its roughly 57 mm width was too tight for the T7.

## v6 — local clearance correction

I widened the SSD cavity by about **0.8 mm per side**, keeping the thickness fit and outer support geometry.

## v7 — physical prototype

I printed the riser and flat positioning jig on a **Creality K2 Plus**, using Hyper PLA, a 0.4 mm nozzle and 0.20 mm layers. The T7 fitted. The flat jig helped center the riser but needed tape to stay aligned.

I mounted the riser using double-sided tape only on its two raised lateral pads; the tape I used is stated to resist up to 40 °C.

After mounting it, the **two front feet on the trackpad side no longer touched the desk**. Resting my hands near the front edge made the laptop rock. I added small shims of roughly **2 mm beneath each of those two feet**. With both shims fitted, the laptop is stable in my everyday use; this is the v7 setup I currently use. The three-image presentation gallery documents this physical v7 build, with backgrounds edited for privacy.

## Cable fit update — 2026-12-05

I bought two lengths of the linked short USB-C cable. The longer of the two fits my current MacBook Air M4 / Samsung T7 / v7 mounting. Exact ordered lengths, carrying-case fit and data-transfer performance have not yet been recorded.

## v8 — a family of height experiments

The v7 mounting test prompted me to try reducing the height of the two lateral contact pads. One possible contributor is the total stack height of the printed pads plus double-sided tape: I had not included the tape thickness in the initial sizing. I have not isolated its contribution from the other contact and angle factors.

The supplied package preserves the v7 reference and includes **−1, −1.5 and −2 mm** pad reductions, plus two upright-guide variants. All four risers retain approximately **4.40°** of support slope. These are not different inclination options.

The maximum CAD heights are 18.886, 17.886, 17.386 and 16.886 mm. The raised-pad step correspondingly falls from roughly 2 mm to 1, 0.5 and 0 mm. The **−2 mm TEST** variant therefore has no meaningful raised step above the central roof.

The supplied combined 3MF projects contain the **−2 mm TEST** riser and the guide with rear stops. The vertical K2 Plus project rotates the long axis into printer Z, about 208.7 mm high; this is build orientation, not a new part slope.

I have not physically confirmed these reduced-height variants. The earlier front-foot shims do not identify the correct rear height or prove that the inherited angle matches the laptop's contact geometry.

## Geometry documentation

The repository now includes the original STEP/STL variants and direct Blender renders with an explicit source-file map. The reference STEP and original v7 source STEP have zero-volume Boolean differences in both directions. See the [geometry measurements](GEOMETRY_AUDIT.md).
