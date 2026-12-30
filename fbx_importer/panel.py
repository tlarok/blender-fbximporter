import bpy
from .mesh_check import check_mesh

class CLOTH_PT_main(bpy.types.Panel):
    bl_label = "Cloth Data"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Havok Cloth"

    def draw(self, context):
        layout = self.layout
        obj = context.object
        if obj is not None and context.object.type == 'MESH' and "collidable_type" not in obj:
            layout.prop(context.scene, "cloth_selection_name")
            layout.operator("cloth.save_selection")
            layout.label(text="Manage:")
            layout.prop(context.scene, "cloth_selection_list")
            layout.operator("cloth.select_selection")
            layout.operator("cloth.rename_selection")
            layout.operator("cloth.delete_selection")
            layout.operator("cloth.open_folder")
            layout.label(text="Floats:")
            box = layout.box()
            box.label(text="normilize settings")
            box.prop(context.object, "normilize_min")
            box.prop(context.object, "normilize_max")
            layout.prop(context.scene, "data_mode")
            layout.prop(context.scene, "float_mode")
            if context.scene.data_mode == "color":
                layout.prop_search(context.scene, "float_color", context.object.data, "color_attributes")
            else:
                layout.prop_search(context.scene, "float_group", context.object, "vertex_groups")
            layout.operator("cloth.save_float_group")
            
        layout.label(text="Export:")
        layout.prop(context.scene, "export_data_path")
        split = layout.split(factor=0.75)
        split.operator("cloth.export_fbx")
        split.prop(context.scene, "validate_mesh")
        layout.operator("cloth.open_scene")
        layout.operator("cloth.write_hko")
        
        if obj is not None and context.object.type == 'MESH' and "collidable_type" not in obj:
            if context.object is not None and context.object.type == 'MESH':
                problems = check_mesh(context.object)
                if problems:
                    box = layout.box()
                    box.label(text="Issues:", icon='ERROR')
                    for problem in problems:
                        box.label(text=problem)

# yes, you suppose to have only single armature in scene
def find_armature(context):
    armatures = [o for o in context.scene.objects if o.type == 'ARMATURE']
    for obj in armatures:
        if obj.name == "Master":
            return obj
    return armatures[0] if armatures else None


class COLLIDABLE_PT_main(bpy.types.Panel):
    bl_label = "Cloth Collidables"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Havok Cloth"

    def draw(self, context):
        layout = self.layout
        obj = context.object
    
        if obj is not None and obj.type == 'ARMATURE':
            layout.operator("collidable.place")
            layout.operator("collidable.sphere_bone_shape")
        
        if obj is not None and obj.type == 'MESH':
            layout.prop(obj, "collidable_type_list")
            layout.operator("collidable.set_type")
        
        if obj is not None and "collidable_type" in obj:
            if obj["collidable_type"] == "capsule" and "length" in obj:
                box = layout.box()
                box.label(text="capsule settings")
                box.prop(obj, "collidable_length")
                box.operator("collidable.apply_length")
                box.label(text="size settings")
                box.prop(obj, "collidable_size_top")
                box.prop(obj, "collidable_size_bottom")
                box.operator("collidable.apply_radius")
            armature = find_armature(context)
            if armature:
                layout.prop_search(obj, "collidable_bone", armature.data, "bones")
            else:
                layout.prop(obj, "collidable_bone")
        
        box = layout.box()
        box.label(text="Manage:")
        box.prop(context.scene, "collidable_list")
        box.operator("collidable.delete_entry")
        box.operator("collidable.recover")
        box.operator("collidable.save_missing")
