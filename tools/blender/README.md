# Omnius Blender pipeline

Target: Blender 4.5 LTS on the Intel MacBook Pro (2019).

## First-time setup

From the repository root:

```bash
blender --background --python tools/blender/bootstrap_omnius_scene.py
blender --background --python tools/blender/validate_omnius_scene.py
```

Or open Blender, switch to the Scripting workspace, open each script, and click Run Script.

The bootstrap is idempotent: it creates the Omnius collection hierarchy and named attachment markers, and can be run again without duplicating those items.

## Scene organization

- `00_RIG_MARKERS`: root and cape attachment markers.
- `01_CHARACTER_BODY`: source-faithful body components.
- `02_ARMOR_COMPONENTS`: independently movable armor plates.
- `03_JOINTS_AND_HIDDEN_SURFACES`: joint covers and reconstructed occluded geometry.
- `04_CAPE_MANTLE`: shoulder mantle/attachment.
- `05_CAPE_CLOTH`: independent cape cloth surface.
- `06_CAPE_TRIM`: separate hem and trim.
- `07_CAMERAS`, `08_LIGHTING`, `09_EXPORT`: production support.

## Guardrails

These scripts do not generate a substitute Omnius model. They do not claim the flattened reference contains hidden rear surfaces. Real geometry, joint reconstruction, cloth simulation and visual approval remain separate production gates.

The validator is read-only and exits nonzero on structural failures. Warnings about the not-yet-built armature/meshes are expected at this scaffold stage.
