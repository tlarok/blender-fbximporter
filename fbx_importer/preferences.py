import bpy

AXES = [(a, a, "") for a in ("X", "Y", "Z", "-X", "-Y", "-Z")]
SCALE_OPTIONS = [(a, a, "") for a in ("FBX_SCALE_NONE", "FBX_SCALE_UNITS", "FBX_SCALE_CUSTOM", "FBX_SCALE_ALL")]
SMOOTH_TYPES = [(a, a, "") for a in ("OFF", "FACE", "EDGE")]

FBX_SETTINGS = (
    "global_scale", "apply_unit_scale", "apply_scale_options", "use_space_transform",
    "axis_forward", "axis_up", "use_mesh_modifiers", "mesh_smooth_type",
    "add_leaf_bones", "primary_bone_axis", "secondary_bone_axis",
    "use_armature_deform_only", "bake_anim",
)

TRANSFORM_TYPES = (
    ("NONE", "None (raw Havok)", ""),
    ("MIRROR_X", "Mirror X", ""),
    ("Z_UP", "Z-up", ""),
    ("Z_UP_MIRROR_X", "Z-up + mirror X", ""),
    ("CUSTOM", "Custom", ""),
)

def save_preferences(self, context):
    if self.filter_manager.startswith("//"):
        self.filter_manager = bpy.path.abspath(self.filter_manager)
        return
    bpy.ops.wm.save_userpref()

class CLOTH_AP_preferences(bpy.types.AddonPreferences):
    bl_idname = __package__

    filter_manager: bpy.props.StringProperty(name="Filter Manager", subtype='FILE_PATH', update=save_preferences)

    global_scale: bpy.props.FloatProperty(name="Scale", default=0.01, min=0.001, max=1000.0)
    apply_unit_scale: bpy.props.BoolProperty(name="Apply unit scale", default=True)
    apply_scale_options: bpy.props.EnumProperty(name="Apply scalings", items=SCALE_OPTIONS, default='FBX_SCALE_NONE')
    use_space_transform: bpy.props.BoolProperty(name="Use space transform", default=True)
    axis_forward: bpy.props.EnumProperty(name="Forward", items=AXES, default='-Z')
    axis_up: bpy.props.EnumProperty(name="Up", items=AXES, default='Y')
    use_mesh_modifiers: bpy.props.BoolProperty(name="Apply modifiers", default=True)
    mesh_smooth_type: bpy.props.EnumProperty(name="Smoothing", items=SMOOTH_TYPES, default='OFF')
    add_leaf_bones: bpy.props.BoolProperty(name="Add leaf bones", default=False)
    primary_bone_axis: bpy.props.EnumProperty(name="Primary bone axis", items=AXES, default='Y')
    secondary_bone_axis: bpy.props.EnumProperty(name="Secondary bone axis", items=AXES, default='X')
    use_armature_deform_only: bpy.props.BoolProperty(name="Only deform bones", default=False)
    bake_anim: bpy.props.BoolProperty(name="Bake animation", default=True)
    hko_transform: bpy.props.EnumProperty(name="Transform", items=TRANSFORM_TYPES, default="NONE")
    hko_row_x: bpy.props.FloatVectorProperty(name="X", size=3, default=(1, 0, 0))
    hko_row_y: bpy.props.FloatVectorProperty(name="Y", size=3, default=(0, 1, 0))
    hko_row_z: bpy.props.FloatVectorProperty(name="Z", size=3, default=(0, 0, 1))

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "hko_transform")
        if self.hko_transform == "CUSTOM":
            col = layout.column(align=True)
            col.row(align=True).prop(self, "hko_row_x", text="")
            col.row(align=True).prop(self, "hko_row_y", text="")
            col.row(align=True).prop(self, "hko_row_z", text="")
        layout.prop(self, "filter_manager")
        box = layout.box()
        box.label(text="FBX export")
        for name in FBX_SETTINGS:
            box.prop(self, name)