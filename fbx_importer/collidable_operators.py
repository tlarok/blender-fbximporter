import bpy, os, numpy
from mathutils import Vector, Quaternion, Matrix
from math import radians, degrees
from .export_data import get_id, save_collidable, read_collidables, delete_collidable

# still there in case you'll want custom shape
top = list(range(33, 66))
buttom = list(range(0, 33))
collidable_distance = 0.342191
caps_height = 0.125

capsule_name = "collision_Bone001"
sphere_name = "Collidable_sphere"

folder = os.path.join(os.path.dirname(__file__), "collidables")
capsule = os.path.join(folder, "collidable.fbx")
sphere = os.path.join(folder, "sphere.fbx")

def toggle_length(obj, prev_length, length):
    step = (length - prev_length) / 2
    verts = obj.data.vertices
    for i in buttom:
        verts[i].co.z -= step
    for i in top:
        verts[i].co.z += step

    obj.data.update()

def place(obj, position, rotation=None):
    obj.location = position
    if rotation is not None:
        obj.rotation_mode = 'XYZ'
        obj.rotation_euler = [radians(a) for a in rotation]

top_loop = list(range(33, 41))
buttom_loop = list(range(0, 8))
collidable_radius = 0.0625

def resize_end(obj, indices, loop, prev_radius, radius):
    verts = obj.data.vertices
    center = sum((verts[i].co for i in loop), Vector()) / len(loop)
    scale = radius / prev_radius
    for i in indices:
        verts[i].co = center + (verts[i].co - center) * scale
    obj.data.update()

def set_name(obj, bone_name):
    base = f"collidable_{bone_name}"
    i = 1
    while f"{base}_{i:03d}" in bpy.data.objects:
        i += 1
    obj.name = f"{base}_{i:03d}"

def import_fbx(path):
    if bpy.app.version >= (4, 5, 0):
        bpy.ops.wm.fbx_import(filepath=path)
    else:
        bpy.ops.import_scene.fbx(filepath=path)

def find_sphere(obj):
    points = numpy.array([obj.matrix_world @ v.co for v in obj.data.vertices])
    farthest = 0.0
    center = points[0]
    for point in points:
        distances = numpy.linalg.norm(points - point, axis=1)
        i = distances.argmax()
        if distances[i] > farthest:
            farthest = distances[i]
            center = (point + points[i]) / 2
    return center, farthest / 2

def collidable_info(obj):
    bpy.context.view_layer.update()
    info = {
        "shape": obj["collidable_type"],
        "bone_name": obj["bone_name"],
        "location": list(obj.matrix_world.to_translation()),
        "rotation_quaternion": list(obj.matrix_world.to_quaternion()),
        "scale": list(obj.matrix_world.to_scale()),
    }
    if obj["collidable_type"] == "capsule" and "length" in obj:
        info["length"] = obj["length"] - caps_height
        info["radius_top"] = obj["size_top"] * collidable_radius
        info["radius_bottom"] = obj["size_bottom"] * collidable_radius
    elif obj["collidable_type"] == "sphere":
        center, radius = find_sphere(obj)
        info["location"] = center.tolist()
        info["radius"] = float(radius)
    return info

class COLLIDABLE_OT_place(bpy.types.Operator):
    bl_idname = "collidable.place"
    bl_label = "Place collidable"
    bl_description = "One selected bone gives a sphere, two give a capsule between them"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'ARMATURE':
            self.report({'WARNING'}, "Select an armature first")
            return {'CANCELLED'}

        if obj.mode != 'POSE':
            bpy.ops.object.mode_set(mode='POSE')

        mw = obj.matrix_world
        bones = context.selected_pose_bones or []
        if not bones:
            self.report({'WARNING'}, "No bones selected")
            return {'CANCELLED'}

        if len(bones) == 1:
            pos = mw @ bones[0].head
            import_fbx(sphere)
            obj = bpy.data.objects[sphere_name]
            obj["collidable_type"] = "sphere"
            obj.collidable_type_list = "sphere"
            obj.collidable_bone = bones[0].name
            place(obj, pos)
            set_name(obj, bones[0].name)

        if len(bones) > 1:
            pos1 = mw @ bones[0].head
            pos2 = mw @ bones[-1].head
            pos = (pos1 + pos2) / 2
            quat = (pos2 - pos1).to_track_quat("X", "Z") @ Quaternion((0, 1, 0), radians(90))
            rot = [degrees(a) for a in quat.to_euler()]
            distance = (pos2 - pos1).length

            import_fbx(capsule)
            obj = bpy.data.objects[capsule_name]
            obj["collidable_type"] = "capsule"
            obj.collidable_type_list = "capsule"
            obj["length"] = distance
            obj.collidable_length = distance
            obj["size_top"] = 1.0
            obj["size_bottom"] = 1.0
            
            toggle_length(obj, collidable_distance, distance)
            place(obj, pos, rot)

            top_bone = bones[0] if len(bones[0].parent_recursive) <= len(bones[-1].parent_recursive) else bones[-1]
            set_name(obj, top_bone.name)
            
            obj.collidable_bone = top_bone.name
        
        get_id(obj)
        save_collidable(obj, collidable_info(obj))
        context.view_layer.objects.active = obj

        return {'FINISHED'}

class COLLIDABLE_OT_apply_length(bpy.types.Operator):
    bl_idname = "collidable.apply_length"
    bl_label = "Apply length"
    bl_description = "Change the capsule to the length above"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.object
        toggle_length(obj, obj["length"], obj.collidable_length)
        obj["length"] = obj.collidable_length
        save_collidable(obj, collidable_info(obj))
        return {'FINISHED'}


class COLLIDABLE_OT_apply_radius(bpy.types.Operator):
    bl_idname = "collidable.apply_radius"
    bl_label = "Apply radius"
    bl_description = "Resize both ends. Two different sizes make a tapered capsule"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.object
        resize_end(obj, top, top_loop, obj["size_top"], obj.collidable_size_top)
        resize_end(obj, buttom, buttom_loop, obj["size_bottom"], obj.collidable_size_bottom)
        obj["size_top"] = obj.collidable_size_top
        obj["size_bottom"] = obj.collidable_size_bottom
        save_collidable(obj, collidable_info(obj))
        return {'FINISHED'}

class COLLIDABLE_OT_set_type(bpy.types.Operator):
    bl_idname = "collidable.set_type"
    bl_label = "Set type"
    bl_description = "Make every selected mesh a collidable of this type"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        new_type = context.object.collidable_type_list
        for obj in context.selected_objects:
            if obj.type != 'MESH':
                continue
            obj["collidable_type"] = new_type
            obj.collidable_type_list = new_type
            if "bone_name" not in obj:
                obj["bone_name"] = ""
            save_collidable(obj, collidable_info(obj))
        return {'FINISHED'}

def recover_collidable(context, key, entry):
    is_capsule = entry["shape"] == "capsule" and "length" in entry
    if is_capsule:
        import_path, template_name = capsule, capsule_name
    elif entry["shape"] == "sphere":
        import_path, template_name = sphere, sphere_name
    else:
        return False

    old = [o for o in context.scene.objects if "collidable_type" in o and str(o.get("uid")) == key]
    collections = list(old[0].users_collection) if old else []
    for o in old:
        bpy.data.objects.remove(o)

    import_fbx(import_path)
    obj = bpy.data.objects[template_name]
    if collections:
        for c in list(obj.users_collection):
            c.objects.unlink(obj)
        for c in collections:
            c.objects.link(obj)

    if is_capsule:
        length = entry["length"] + caps_height
        size_top = entry["radius_top"] / collidable_radius
        size_bottom = entry["radius_bottom"] / collidable_radius
        toggle_length(obj, collidable_distance, length)
        resize_end(obj, top, top_loop, 1.0, size_top)
        resize_end(obj, buttom, buttom_loop, 1.0, size_bottom)
        obj["length"] = obj.collidable_length = length
        obj["size_top"] = obj.collidable_size_top = size_top
        obj["size_bottom"] = obj.collidable_size_bottom = size_bottom
    elif "radius" in entry:
        center, radius = find_sphere(obj)
        center = Vector(center)
        for v in obj.data.vertices:
            v.co = (v.co - center) * (entry["radius"] / radius)
        obj.data.update()

    obj["uid"] = int(key)
    obj["collidable_type"] = obj.collidable_type_list = entry["shape"]
    obj.name = entry["name"]
    obj.collidable_bone = entry["bone_name"]
    scale = Vector((1, 1, 1))
    if is_capsule and "scale" in entry:
        scale = Vector(entry["scale"])
    obj.matrix_world = Matrix.LocRotScale(Vector(entry["location"]), Quaternion(entry["rotation_quaternion"]), scale)
    return True

class COLLIDABLE_OT_delete_entry(bpy.types.Operator):
    bl_idname = "collidable.delete_entry"
    bl_label = "Delete"
    bl_description = "Remove it from the JSON. The object stays in the scene as a normal mesh"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        key = context.scene.collidable_list
        for obj in context.scene.objects:
            if str(obj.get("uid")) == key and "collidable_type" in obj:
                del obj["collidable_type"]
        delete_collidable(key)
        return {'FINISHED'}

class COLLIDABLE_OT_recover(bpy.types.Operator):
    bl_idname = "collidable.recover"
    bl_label = "Recover"
    bl_description = "Replace the collidables in the scene with their saved version"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        if context.object is not None and context.object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        skipped = []
        for key, entry in read_collidables().items():
            if not recover_collidable(context, key, entry):
                skipped.append(entry["name"])
        if skipped:
            self.report({'WARNING'}, "Not recovered, own mesh: " + ", ".join(skipped))
        return {'FINISHED'}

class COLLIDABLE_OT_save_missing(bpy.types.Operator):
    bl_idname = "collidable.save_missing"
    bl_label = "Save"
    bl_description = "Save every collidable in the scene with its current name, position and size"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        used = set()
        count = 0
        for obj in sorted(context.scene.objects, key=lambda o: o.name):
            if "collidable_type" not in obj:
                continue
            if obj.get("uid") in used:
                del obj["uid"]
            used.add(get_id(obj))
            save_collidable(obj, collidable_info(obj))
            count += 1
        self.report({'INFO'}, f"Saved {count} collidables")
        return {'FINISHED'}
    

VERTS = [(0.0, 0.0, 0.25), (0.0957, 0.0, 0.231), (0.0676, 0.0676, 0.231), (0.0, 0.0957, 0.231), (-0.0676, 0.0676, 0.231), (-0.0957, 0.0, 0.231), (-0.0676, -0.0676, 0.231), (-0.0, -0.0957, 0.231), (0.0676, -0.0676, 0.231), (0.1768, 0.0, 0.1768), (0.125, 0.125, 0.1768), (0.0, 0.1768, 0.1768), (-0.125, 0.125, 0.1768), (-0.1768, 0.0, 0.1768), (-0.125, -0.125, 0.1768), (-0.0, -0.1768, 0.1768), (0.125, -0.125, 0.1768), (0.231, 0.0, 0.0957), (0.1633, 0.1633, 0.0957), (0.0, 0.231, 0.0957), (-0.1633, 0.1633, 0.0957), (-0.231, 0.0, 0.0957), (-0.1633, -0.1633, 0.0957), (-0.0, -0.231, 0.0957), (0.1633, -0.1633, 0.0957), (0.25, 0.0, 0.0), (0.1768, 0.1768, 0.0), (0.0, 0.25, 0.0), (-0.1768, 0.1768, 0.0), (-0.25, 0.0, 0.0), (-0.1768, -0.1768, 0.0), (-0.0, -0.25, 0.0), (0.1768, -0.1768, 0.0), (0.231, 0.0, -0.0957), (0.1633, 0.1633, -0.0957), (0.0, 0.231, -0.0957), (-0.1633, 0.1633, -0.0957), (-0.231, 0.0, -0.0957), (-0.1633, -0.1633, -0.0957), (-0.0, -0.231, -0.0957), (0.1633, -0.1633, -0.0957), (0.1768, 0.0, -0.1768), (0.125, 0.125, -0.1768), (0.0, 0.1768, -0.1768), (-0.125, 0.125, -0.1768), (-0.1768, 0.0, -0.1768), (-0.125, -0.125, -0.1768), (-0.0, -0.1768, -0.1768), (0.125, -0.125, -0.1768), (0.0957, 0.0, -0.231), (0.0676, 0.0676, -0.231), (0.0, 0.0957, -0.231), (-0.0676, 0.0676, -0.231), (-0.0957, 0.0, -0.231), (-0.0676, -0.0676, -0.231), (-0.0, -0.0957, -0.231), (0.0676, -0.0676, -0.231), (0.0, 0.0, -0.25)]
EDGES = [(0, 1), (1, 2), (0, 2), (2, 3), (0, 3), (3, 4), (0, 4), (4, 5), (0, 5), (5, 6), (0, 6), (6, 7), (0, 7), (7, 8), (0, 8), (8, 1), (1, 9), (9, 10), (2, 10), (10, 11), (3, 11), (11, 12), (4, 12), (12, 13), (5, 13), (13, 14), (6, 14), (14, 15), (7, 15), (15, 16), (8, 16), (16, 9), (9, 17), (17, 18), (10, 18), (18, 19), (11, 19), (19, 20), (12, 20), (20, 21), (13, 21), (21, 22), (14, 22), (22, 23), (15, 23), (23, 24), (16, 24), (24, 17), (17, 25), (25, 26), (18, 26), (26, 27), (19, 27), (27, 28), (20, 28), (28, 29), (21, 29), (29, 30), (22, 30), (30, 31), (23, 31), (31, 32), (24, 32), (32, 25), (25, 33), (33, 34), (26, 34), (34, 35), (27, 35), (35, 36), (28, 36), (36, 37), (29, 37), (37, 38), (30, 38), (38, 39), (31, 39), (39, 40), (32, 40), (40, 33), (33, 41), (41, 42), (34, 42), (42, 43), (35, 43), (43, 44), (36, 44), (44, 45), (37, 45), (45, 46), (38, 46), (46, 47), (39, 47), (47, 48), (40, 48), (48, 41), (41, 49), (49, 50), (42, 50), (50, 51), (43, 51), (51, 52), (44, 52), (52, 53), (45, 53), (53, 54), (46, 54), (54, 55), (47, 55), (55, 56), (48, 56), (56, 49), (49, 57), (50, 57), (51, 57), (52, 57), (53, 57), (54, 57), (55, 57), (56, 57)]

def get_widget(name, verts, edges):
    obj = bpy.data.objects.get(name)
    if obj is None:
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(verts, edges, [])
        obj = bpy.data.objects.new(name, mesh)
    return obj

class POSE_OT_sphere_bone_shape(bpy.types.Operator):
    bl_idname = "collidable.sphere_bone_shape"
    bl_label = "Sphere Bones"
    bl_description = "Turns bone shape into sphere"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = bpy.context.object

        if arm and arm.type == 'ARMATURE':
            shape = get_widget("WGT_Sphere", VERTS, EDGES)
            bones = context.selected_pose_bones or arm.pose.bones
            
            for pb in bones:
                pb.custom_shape = shape
                pb.use_custom_shape_bone_size = False
                pb.custom_shape_scale_xyz = (0.05, 0.05, 0.05)
        else:
            self.report({'ERROR'}, "Select an armature first")
            return {'CANCELLED'}
        return {'FINISHED'}
