import bpy, os
from .export_data import export_path

class CLOTH_OT_open_folder(bpy.types.Operator):
    bl_idname = "cloth.open_folder"
    bl_label = "Open export folder"
    bl_description = "Opens explorer location addon currently exports data onto"

    def execute(self, context):
        folder = os.path.dirname(export_path())
        bpy.ops.wm.path_open(filepath=folder)
        return {'FINISHED'}