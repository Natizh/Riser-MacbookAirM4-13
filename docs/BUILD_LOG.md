# My build log

## v5 — first SSD fit sample

I adapted a rear riser to house the T7 and printed a small holder sample first. The 8 mm thickness fit was usable, but the roughly 57 mm cavity was too narrow for the drive.

## v6 — local clearance correction

I widened the SSD cavity by about **0.8 mm on each side** while preserving the thickness fit and outer support geometry.

![Early cavity-clearance study](../assets/02-fit-relief-v06.png)

## v7 — physical prototype

I added a flat centering jig and printed the riser and jig on a **Creality K2 Plus**, using Hyper PLA, a 0.4 mm nozzle and 0.20 mm layers. The T7 fitted the widened cavity. The jig helped with positioning but needed tape to stay aligned.

The fit test exposed another issue: the front laptop feet did not sit correctly on the desk. Temporary shims of roughly **2 mm under each front foot** stopped the rocking. I am reserving the README photo slots for this physical v7 build.

## v8 — latest revision, physical test pending

I revised the jig with upright side tabs and rear stops, and explored lower support pads. The included 3MF is named `PIATTO_UNICO_K2Plus_v08_VERTICALE_PROTOTIPO.3mf`; its riser object identifies a **−2 mm correction**. Its mesh is about **208.70 × 70.00 × 16.89 mm** in assembly orientation.

I extracted separate STL meshes from that 3MF without changing their shape. The riser STL is laid in assembly orientation and must be oriented in the slicer; the 3MF retains its prepared vertical placement. The other earlier height studies are not included as printable files here.

I consider v8 the latest intended design, but I have not yet confirmed the physical fit. Reports of measured height, front-foot contact and rocking will help me decide whether it is ready to settle on.
