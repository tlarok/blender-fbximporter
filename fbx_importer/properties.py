import bpy, os, json
from .export_data import export_path, read_collidables, save_collidable

selection_items = []

COLLIDABLE_TYPES = (
    ("sphere", "Sphere", ""),
    ("capsule", "Capsule", ""),
    ("plane", "Plane", ""),
    ("convexgeom", "Convex Geometry", ""),
    ("convexheight", "Convex Heightfield", ""),
)

collidable_items = []

def save_bone(self, context):
    self["bone_name"] = self.collidable_bone
    if str(self.get("uid")) in read_collidables():
        save_collidable(self, {"bone_name": self.collidable_bone})

def get_collidable_items(self, context):
    collidable_items.clear()
    if bpy.data.is_saved:
        for key, entry in read_collidables().items():
            collidable_items.append((key, entry["name"], ""))
    return collidable_items

def get_selection_items(self, context):
    selection_items.clear()
    obj = context.object
    registered = {}
    if bpy.data.is_saved and os.path.exists(export_path()):
        with open(export_path()) as f:
            registered = json.load(f).get(str(obj.get("uid")), {}).get("attributes", {})

    for a in obj.data.attributes:
        if a.name in registered and a.data_type == 'BOOLEAN' and a.domain in ('POINT', 'FACE'):
            selection_items.append((a.name, a.name, ""))
    return selection_items

def fill_name(self, context):
    self.cloth_selection_name = self.cloth_selection_list
    
def load_min_max(self, context):
    obj = context.object
    name = self.float_color if self.data_mode == "color" else self.float_group

    data = {}
    if bpy.data.is_saved and os.path.exists(export_path()):
        with open(export_path()) as f:
            data = json.load(f)
    info = data.get(str(obj.get("uid")), {}).get("attributes", {}).get(name, {})

    obj.normilize_max = info.get("max", 1.0)
    obj.normilize_min = info.get("min", 0.0)
    obj.normilize_max = info.get("max", 1.0)
    self.float_mode = info.get("subtype", "float")


def limit_min(self, context):
    if self.normilize_min > self.normilize_max:
        self.normilize_min = self.normilize_max

def limit_max(self, context):
    if self.normilize_max < self.normilize_min:
        self.normilize_max = self.normilize_min