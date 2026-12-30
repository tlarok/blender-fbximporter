import bpy, os, subprocess
from .export_data import export_folder
from .preferences import FBX_SETTINGS
from .data_files import write_data

def bin_folder():
    folder = os.path.join(export_folder(), "bin")
    os.makedirs(folder, exist_ok=True)
    return folder

def get_export_objects(scene):
    white = bpy.data.collections.get("white_list")
    black = bpy.data.collections.get("black_list")
    if white:
        objs = set(white.all_objects)
    elif black:
        objs = set(scene.objects) - set(black.all_objects)
    else:
        objs = set(scene.objects)

    for obj in list(objs):
        for mod in obj.modifiers:
            if mod.type == 'ARMATURE' and mod.object:
                objs.add(mod.object)
    return objs

def export_fbx(context, path, settings, validate):
    objs = get_export_objects(context.scene)
    hidden = [obj for obj in objs if obj.hide_viewport]
    if validate:
        validate_meshes(context, objs)
    
    temp = bpy.data.collections.new("cloth_export_temp")
    context.scene.collection.children.link(temp)
    for obj in objs:
        temp.objects.link(obj)
    for obj in hidden:
        obj.hide_viewport = False

    view_layer = context.view_layer
    prev = view_layer.active_layer_collection
    view_layer.active_layer_collection = view_layer.layer_collection.children[temp.name]
    try:
        bpy.ops.export_scene.fbx(filepath=path, use_active_collection=True, **settings)
    finally:
        view_layer.active_layer_collection = prev
        for obj in hidden:
            obj.hide_viewport = True
        
        bpy.data.collections.remove(temp)

def manager_command(folder, filter_manager):
    fbx_path = os.path.join(folder, "cloth.fbx")
    hkt_path = os.path.join(folder, "cloth.hkt")
    hko_path = os.path.join(folder, "defaults.hko")

    command = f'"{filter_manager}" --asset="{fbx_path}"'
    if os.path.isfile(hko_path):
        command += f' --settings="{hko_path}"'
    return command + f' -i "{hkt_path}"'

def write_bat(folder, filter_manager):
    bat_path = os.path.join(folder, "run_filter_manager.bat")
    with open(bat_path, "w", encoding="utf-8") as f:
        f.write("@echo off\n")
        f.write("chcp 65001 >nul\n")
        f.write('cd /d "%~dp0"\n')
        f.write(f'start "" {manager_command(folder, filter_manager)}\n')
    return bat_path

def normalize_weights(obj):
    bones = set()
    for mod in obj.modifiers:
        if mod.type == 'ARMATURE' and mod.object:
            bones.update(mod.object.data.bones.keys())
    bone_groups = {g.index for g in obj.vertex_groups if g.name in bones}

    for v in obj.data.vertices:
        weights = [g for g in v.groups if g.group in bone_groups]
        total = sum(g.weight for g in weights)
        if total > 0:
            for g in weights:
                g.weight = g.weight / total

def triangulate(context, obj):
    mod = obj.modifiers.new("Triangulate", 'TRIANGULATE')
    if hasattr(mod, "keep_custom_normals"):
        mod.keep_custom_normals = True
    with context.temp_override(object=obj, active_object=obj):
        bpy.ops.object.modifier_move_to_index(modifier=mod.name, index=0)
        bpy.ops.object.modifier_apply(modifier=mod.name)

def validate_meshes(context, objs):
    for obj in objs:
        if obj.type != 'MESH':
            continue
        normalize_weights(obj)
        if any(len(p.vertices) != 3 for p in obj.data.polygons):
            triangulate(context, obj)

class CLOTH_OT_export_fbx(bpy.types.Operator):
    bl_idname = "cloth.export_fbx"
    bl_label = "Export"
    bl_description = "Export the scene as cloth.fbx into the build folder"

    def execute(self, context):
        prefs = context.preferences.addons[__package__].preferences
        settings = {name: getattr(prefs, name) for name in FBX_SETTINGS}

        folder = bin_folder()
        path = os.path.join(folder, "cloth.fbx")

        if context.object is not None and context.object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        export_fbx(context, path, settings, context.scene.validate_mesh)

        problems = write_data(os.path.join(folder, "data"), get_export_objects(context.scene))
        for problem in problems:
            self.report({'WARNING'}, problem)
        
        converter = os.path.join(os.path.dirname(__file__), "bin", "FBXImporter.exe")
        result = subprocess.run([converter, "-t", path])
        if result.returncode != 0:
            self.report({'ERROR'}, "FBXImporter.exe failed")
            return {'CANCELLED'}
        
        if not os.path.isfile(prefs.filter_manager):
            self.report({'WARNING'}, "Exported, but the Filter Manager path is not set")
            return {'FINISHED'}

        write_bat(folder, prefs.filter_manager)
        subprocess.Popen(manager_command(folder, prefs.filter_manager), cwd=folder)
        
        self.report({'INFO'}, f"Exported {path}")
        return {'FINISHED'}

class CLOTH_OT_open_scene(bpy.types.Operator):
    bl_idname = "cloth.open_scene"
    bl_label = "Open Scene"
    bl_description = "opens existing scene in the build folder"
    
    def execute(self, context):
        prefs = context.preferences.addons[__package__].preferences
        folder = bin_folder()
        path = os.path.join(folder, "cloth.fbx")
        if not os.path.exists(path):
            self.report({'WARNING'}, "File was missing, export again")
            return {'CANCELLED'}

        hkt_path = os.path.join(folder, "cloth.hkt")
        if not os.path.exists(hkt_path):
            self.report({'WARNING'}, "File was missing, export again")
            return {'CANCELLED'}
        if not os.path.isfile(prefs.filter_manager):
            self.report({'WARNING'}, "Set the Filter Manager path in the addon settings")
            return {'CANCELLED'}
        subprocess.Popen(manager_command(folder, prefs.filter_manager), cwd=folder)
        
        self.report({'INFO'}, f"Opened {path}")
        return {'FINISHED'}