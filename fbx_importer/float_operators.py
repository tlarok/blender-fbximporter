import bpy
from .export_data import save_entry

class CLOTH_OT_save_float_group(bpy.types.Operator):
    bl_idname = "cloth.save_float_group"
    bl_label = "Save float group"
    bl_description = "Saves selected group/color into set export path to_export.json or blend location + export_data/to_export.json"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        scene = context.scene
        active = context.object
        name = scene.float_color if scene.data_mode == "color" else scene.float_group
        info = {
            "subtype": scene.float_mode,
            "min": active.normilize_min,
            "max": active.normilize_max,
        }

        count = 0
        for obj in context.selected_objects:
            if obj.type != 'MESH':
                continue
            groups = obj.data.color_attributes if scene.data_mode == "color" else obj.vertex_groups
            if name in groups:
                save_entry(obj, {name: info})
                count += 1

        self.report({'INFO'}, f"Saved '{name}' on {count} meshes")
        return {'FINISHED'}
    
    @classmethod
    def poll(cls, context):
        return context.object is not None and context.object.type == 'MESH'