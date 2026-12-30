import bpy, numpy
from .export_data import get_id, save_entry, rename_entry, delete_entry

class CLOTH_OT_save_selection(bpy.types.Operator):
    bl_idname = "cloth.save_selection"
    bl_label = "Save selection"
    bl_description = "Creates boolean attribute and register it in json by created object id, \n located at export folder or blend path + export_data in to_export.json"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        name = context.scene.cloth_selection_name
        objs = [o for o in context.selected_objects if o.type == 'MESH']

        face_mode = tuple(context.tool_settings.mesh_select_mode) == (False, False, True)
        domain = 'FACE' if face_mode else 'POINT'
        subtype = "face" if face_mode else "vertex"

        prev = context.object.mode
        bpy.ops.object.mode_set(mode='OBJECT')
        for obj in objs:
            get_id(obj)

            items = obj.data.polygons if face_mode else obj.data.vertices
            selected = numpy.zeros(len(items), dtype=bool)
            items.foreach_get("select", selected)

            attr = obj.data.attributes.get(name)
            if attr is not None and (attr.data_type != 'BOOLEAN' or attr.domain != domain):
                obj.data.attributes.remove(attr)
                attr = None
            if attr is None:
                attr = obj.data.attributes.new(name, 'BOOLEAN', domain)
            attr.data.foreach_set("value", selected)

            save_entry(obj, {name: {"subtype": subtype}})

        bpy.ops.object.mode_set(mode=prev)
        self.report({'INFO'}, f"Saved '{name}' selection on {len(objs)} meshes")
        return {'FINISHED'}
    
    @classmethod
    def poll(cls, context):
        return context.object is not None and context.object.type == 'MESH'
    
    
class CLOTH_OT_select_selection(bpy.types.Operator):
    bl_idname = "cloth.select_selection"
    bl_label = "Select selection"
    bl_description = "Selects vertices for selected meshes by attribute name given in 'Selection'"
    bl_options = {'REGISTER', 'UNDO'}
    
    def execute(self, context):
        bpy.ops.object.mode_set(mode='OBJECT')
        objs = [o for o in context.selected_objects if o.type == 'MESH']
        
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='DESELECT')
        bpy.ops.object.mode_set(mode='OBJECT')
        
        name = context.scene.cloth_selection_list
        for obj in objs:
            if name not in obj.data.attributes:
                continue
            attr = obj.data.attributes[name]
            values = [d.value for d in attr.data]
            if attr.domain == 'FACE':
                context.tool_settings.mesh_select_mode = (False, False, True)
                obj.data.polygons.foreach_set("select", values)
            else:
                context.tool_settings.mesh_select_mode = (True, False, False)
                obj.data.vertices.foreach_set("select", values)
            
        bpy.ops.object.mode_set(mode='EDIT')
        return {'FINISHED'}
    
    @classmethod
    def poll(cls, context):
        return context.object is not None and context.object.type == 'MESH'
    

class CLOTH_OT_rename_selection(bpy.types.Operator):
    bl_idname = "cloth.rename_selection"
    bl_label = "Rename selection"
    bl_description = "let's you rename  selected 'Selection'"
    bl_options = {'REGISTER', 'UNDO'}
    
    new_name: bpy.props.StringProperty(name="New name")
    
    def invoke(self, context, event):
        self.new_name = context.scene.cloth_selection_list
        return context.window_manager.invoke_props_dialog(self)
    
    def execute(self, context):
        obj = context.object
        old_name = context.scene.cloth_selection_list
        attr = obj.data.attributes[old_name]
        attr.name = self.new_name
        rename_entry(obj, old_name, attr.name)
        context.scene.cloth_selection_list = attr.name
        return {'FINISHED'}

class CLOTH_OT_delete_selection(bpy.types.Operator):
    bl_idname = "cloth.delete_selection"
    bl_label = "Deletes selection"
    bl_description = "Deletes attribute and json entry for selected 'Selection'"
    bl_options = {'REGISTER', 'UNDO'}
    
    def execute(self, context):
        obj = context.object
        name = context.scene.cloth_selection_list
        obj.data.attributes.remove(obj.data.attributes[name])
        delete_entry(obj, name)
        return {'FINISHED'}