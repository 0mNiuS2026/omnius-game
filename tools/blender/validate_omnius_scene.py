"""Validate the Omnius Blender scene scaffold without modifying it.

Run:
  blender --background --python tools/blender/validate_omnius_scene.py
"""
import bpy
import json
import sys

ROOT = "OMNIUS_ASSET_ROOT"
REQUIRED_COLLECTIONS = (
    "00_RIG_MARKERS",
    "01_CHARACTER_BODY",
    "02_ARMOR_COMPONENTS",
    "03_JOINTS_AND_HIDDEN_SURFACES",
    "04_CAPE_MANTLE",
    "05_CAPE_CLOTH",
    "06_CAPE_TRIM",
    "07_CAMERAS",
    "08_LIGHTING",
    "09_EXPORT",
)
REQUIRED_MARKERS = ("Omnius_Root", "Cape_Attach_Left", "Cape_Attach_Right")

report = {"passed": [], "failed": [], "warnings": []}
root = bpy.data.collections.get(ROOT)
if root is None:
    report["failed"].append("Missing root collection: " + ROOT)
else:
    report["passed"].append("Root collection exists")
    for name in REQUIRED_COLLECTIONS:
        collection = bpy.data.collections.get(name)
        if collection is None or collection.name not in [c.name for c in root.children]:
            report["failed"].append("Missing child collection: " + name)
        else:
            report["passed"].append("Collection exists: " + name)

    for name in REQUIRED_MARKERS:
        obj = bpy.data.objects.get(name)
        if obj is None:
            report["failed"].append("Missing rig marker: " + name)
        elif not obj.get("omnius_generated_marker", False):
            report["failed"].append("Marker lacks generator tag: " + name)
        else:
            report["passed"].append("Rig marker exists: " + name)

scene = bpy.context.scene
if scene.render.fps != 24:
    report["failed"].append("Scene FPS must be 24")
else:
    report["passed"].append("Scene FPS is 24")
if scene.unit_settings.system != "METRIC":
    report["failed"].append("Scene units must be METRIC")
else:
    report["passed"].append("Scene units are METRIC")

if not any(obj.type == "ARMATURE" for obj in bpy.data.objects):
    report["warnings"].append("No armature yet: production rig has not been built.")
if not any(obj.type == "MESH" for obj in bpy.data.objects):
    report["warnings"].append("No mesh yet: this scaffold intentionally contains no placeholder character art.")

print(json.dumps(report, indent=2))
sys.exit(1 if report["failed"] else 0)
