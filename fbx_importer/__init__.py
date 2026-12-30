from .properties import get_selection_items, fill_name, load_min_max, limit_min, limit_max, COLLIDABLE_TYPES, get_collidable_items, save_bone
from .selection_operators import CLOTH_OT_save_selection, CLOTH_OT_select_selection, CLOTH_OT_rename_selection, CLOTH_OT_delete_selection
from .float_operators import CLOTH_OT_save_float_group
from .folder_operators import CLOTH_OT_open_folder
from .panel import CLOTH_PT_main, COLLIDABLE_PT_main
from .preferences import CLOTH_AP_preferences
from .fbx_export import CLOTH_OT_export_fbx, CLOTH_OT_open_scene
from .collidable_operators import COLLIDABLE_OT_place, COLLIDABLE_OT_apply_length, COLLIDABLE_OT_apply_radius, COLLIDABLE_OT_set_type, COLLIDABLE_OT_delete_entry, COLLIDABLE_OT_recover, COLLIDABLE_OT_save_missing, POSE_OT_sphere_bone_shape
from .hko_export import CLOTH_OT_write_hko

bl_info = {
    "name": "Havok FBX Importer",
    "author": "Tlarok and OpheliaComplex",
    "version": (1, 0, 0),
    "blender": (3, 2, 0),
    "description": "Prepare cloth and collidables in Blender and open them in Havok's Filter Manager",
    "category": "Import-Export",
}

import bpy

classes = (CLOTH_AP_preferences, CLOTH_OT_save_selection, CLOTH_OT_select_selection,
           CLOTH_OT_rename_selection, CLOTH_OT_delete_selection, CLOTH_PT_main, COLLIDABLE_PT_main,
           CLOTH_OT_save_float_group, CLOTH_OT_export_fbx, CLOTH_OT_open_folder, COLLIDABLE_OT_place,
           COLLIDABLE_OT_apply_length, COLLIDABLE_OT_apply_radius, COLLIDABLE_OT_set_type,
           CLOTH_OT_open_scene, COLLIDABLE_OT_delete_entry, COLLIDABLE_OT_recover,
           COLLIDABLE_OT_save_missing, CLOTH_OT_write_hko, POSE_OT_sphere_bone_shape)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.cloth_selection_name = bpy.props.StringProperty(name="Name", default="")
    bpy.types.Scene.cloth_selection_list = bpy.props.EnumProperty(name="Selection", items=get_selection_items, update=fill_name)
    bpy.types.Object.normilize_max = bpy.props.FloatProperty(name="Max", default=1.0, update=limit_max, min = 0.0, step=1)
    bpy.types.Object.normilize_min = bpy.props.FloatProperty(name="Min", default=0.0, update=limit_min, min = 0.0, step=1)
    bpy.types.Scene.data_mode = bpy.props.EnumProperty(name="Type", description = "Chose what data to export", items=(("vertex_group", "Vertex group", ""), ("color", "Color", "")), update=load_min_max)
    bpy.types.Scene.float_mode = bpy.props.EnumProperty(name="Data Type", description = "Tells havok how to use data", items=(("float", "Float", ""), ("distance", "Distance", ""), ("angle", "Angle", "")))
    bpy.types.Scene.float_group = bpy.props.StringProperty(name="Vertex Group", update=load_min_max)
    bpy.types.Scene.float_color = bpy.props.StringProperty(name="Color", update=load_min_max)
    bpy.types.Scene.export_data_path = bpy.props.StringProperty(name="Export folder", description="(optional) Exports all the data in set location", subtype='DIR_PATH')
    bpy.types.Object.collidable_length = bpy.props.FloatProperty(name="Length", default=0.342191, min=0.125, precision=4, step=0.1)
    bpy.types.Object.collidable_size_top = bpy.props.FloatProperty(name="Top", default=1.0, min=0.01, step=1)
    bpy.types.Object.collidable_size_bottom = bpy.props.FloatProperty(name="Bottom", default=1.0, min=0.01, step=1)
    bpy.types.Object.collidable_type_list = bpy.props.EnumProperty(name="Type", items=COLLIDABLE_TYPES)
    bpy.types.Scene.validate_mesh = bpy.props.BoolProperty(name="Validate", description="Triangulate and normalize bone weights for the export \n Do check 'Issues:' for what it doesn't cover", default=False)
    bpy.types.Scene.collidable_list = bpy.props.EnumProperty(name="Saved", items=get_collidable_items)
    bpy.types.Object.collidable_bone = bpy.props.StringProperty(name="Bone", update=save_bone)
    
def unregister():
    del bpy.types.Scene.cloth_selection_name
    del bpy.types.Scene.cloth_selection_list
    del bpy.types.Object.normilize_max
    del bpy.types.Object.normilize_min
    del bpy.types.Scene.float_mode
    del bpy.types.Scene.float_group
    del bpy.types.Scene.float_color
    del bpy.types.Scene.data_mode
    del bpy.types.Scene.export_data_path
    del bpy.types.Object.collidable_length
    del bpy.types.Object.collidable_type_list
    del bpy.types.Object.collidable_size_top
    del bpy.types.Object.collidable_size_bottom
    del bpy.types.Scene.validate_mesh
    del bpy.types.Scene.collidable_list
    del bpy.types.Object.collidable_bone
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)