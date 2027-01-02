# rF2fx

`rF2fx` is a native DirectX 11 graphics framework for rFactor 2, focused on
improving visual fidelity and performance:

- **fxUpscale** - DLSS, FSR, XeSS, FG, Nvidia Reflex and AMD Anti Lag support
- **fxNumosphere** - fully dynamic volumetric sky, clouds, and fog with real night sky and vortex-filament fluid simulation
- **fxIllumination** - modern physical based lighting and a physical camera replacing the ancient YEBIS system
- **fxFoliage** - procedurally rendered 3D grass and other foliage effects

This project aims to cater to the needs of competitive sim-racers by providing `e-sport` presets and offering full support for VR and triple-screen rendering.

## See it in action

**[Visit the rF2fx showcase and comparisons](https://penkaty.github.io/rf2fx/)** for
screenshots, feature details, and visual comparisons.

**[Support development on Patreon](https://www.patreon.com/cw/penkaty)** and unlock access to early alpha development builds. 
After reaching a stable milestone, beta versions will be **free** and available here, with Patreon serving only as access to test builds.

## Report a bug or request a feature

For the most useful report, use rF2fx in-game **Report Bug** functionality through ImGui.
It prepares the report details and opens a pre-filled GitHub issue; drag and drop both
`screenshot.png` and `report_bundle.zip` into the issue's attachment field
before submitting. The bundle provides diagnostic context, and the screenshot
helps show the problem as it appeared in-game.

You can also [open a bug report directly](https://github.com/penkaty/rF2fx/issues/new?template=bug_report.yml).
Include your build or Git hash, whether you are using Retail or ModDev, GPU and
driver, resolution, MSAA, post-processing level, track, car, active modules,
steps to reproduce, and relevant log lines. Attach the screenshot and report
bundle when available. Before uploading, check attachments for secrets,
personal information, or unrelated material.

For performance problems, choose the **Performance report** issue form.

### Feature requests

Have an idea for a visual improvement, module setting, or workflow feature?
[Open a feature request](https://github.com/penkaty/rF2fx/issues/new?template=feature_request.yml)
and select the target module along with your goal and proposed feature.
