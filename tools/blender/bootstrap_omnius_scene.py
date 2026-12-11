"""Idempotent Omnius Blender scene bootstrap.

Run:
  blender --background --python tools/blender/bootstrap_omnius_scene.py

Creates project organization and attachment markers only. It deliberately does
not invent a character mesh, cape mesh, hidden surfaces, or production rig.
"""
import bpy

ROOT = "OMNIUS_ASSET_ROOT"
COLLECTIONS = (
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
MARKERS = {
    "Omnius_Root": (0.0, 0.0, 0.0),
    "Cape_Attach_Left": (-0.34, 0.0, 1.72),
    "Cape_Attach_Right": (0.34, 0.0, 1.72),
}

def get_or_create_collection(name, parent):
    collection = bpy.data.collections.get(name)
    if collection is None:
        collection = bpy.data.collections.new(name)
    if collection.name not in [c.name for c in parent.children]:
        parent.children.link(collection)
    return collection

def ensure_empty(name, location, collection):
    obj = bpy.data.objects.get(name)
    if obj is None:
        obj = bpy.data.objects.new(name, None)
        obj.empty_display_type = "SPHERE"
        obj.empty_display_size = 0.08
    if obj.name not in [o.name for o in collection.objects]:
        for old_collection in list(obj.users_collection):
            old_collection.objects.unlink(obj)
        collection.objects.link(obj)
    obj.location = location
    obj["omnius_generated_marker"] = True
    return obj

root = bpy.data.collections.get(ROOT)
if root is None:
    root = bpy.data.collections.new(ROOT)
    bpy.context.scene.collection.children.link(root)

children = {}
for name in COLLECTIONS:
    children[name] = get_or_create_collection(name, root)

for name, location in MARKERS.items():
    ensure_empty(name, location, children["00_RIG_MARKERS"])

scene = bpy.context.scene
scene.render.fps = 24
scene.render.fps_base = 1.0
scene.unit_settings.system = "METRIC"
scene["omnius_project"] = "Omnius Game"
scene["omnius_scene_schema"] = 1
scene["omnius_source_policy"] = "Approved master artwork is reference; no generated placeholder character geometry."

print("OMNIUS_BOOTSTRAP_OK")
print("Collections:", ", ".join(COLLECTIONS))
print("Markers:", ", ".join(MARKERS))
