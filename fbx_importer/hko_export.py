import bpy, os, re, struct
from .fbx_export import bin_folder
from mathutils import Matrix

TRANSFORMS = {
    "NONE": ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    "MIRROR_X": ((-1, 0, 0), (0, 1, 0), (0, 0, 1)),
    "Z_UP": ((1, 0, 0), (0, 0, -1), (0, 1, 0)),
    "Z_UP_MIRROR_X": ((-1, 0, 0), (0, 0, -1), (0, 1, 0)),
}

def get_matrix(prefs):
    if prefs.hko_transform == "CUSTOM":
        return prefs.hko_row_x, prefs.hko_row_y, prefs.hko_row_z
    return TRANSFORMS[prefs.hko_transform]

def real_line(value):
    number = "0" if value == 0 else struct.pack(">d", value).hex()
    return f'<real dec="{value}" hex="#{number}"/>'

def write_hko(template, path, matrix):
    with open(template, encoding="utf-8", newline="") as f:
        text = f.read()

    a, b, c = matrix
    values = iter([*a, 0, *b, 0, *c, 0, 0, 0, 0, 1])

    start = text.index("<real", text.index('<field name="matrix">'))
    end = text.index("</array>", start)
    numbers = re.sub(r"<real[^>]*/>", lambda m: real_line(next(values)), text[start:end])
    text = text[:start] + numbers + text[end:]
    
    flip = "true" if Matrix(matrix).determinant() < 0 else "false"
    text = re.sub(r'(<field name="flipWinding"><bool value=")\w+', rf"\g<1>{flip}", text)
    
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    
class CLOTH_OT_write_hko(bpy.types.Operator):
    bl_idname = "cloth.write_hko"
    bl_label = "Create HKO"
    bl_description = "Write defaults.hko with the transform from the addon settings. Overwrites the old one"

    @classmethod
    def poll(cls, context):
        return bpy.data.is_saved

    def execute(self, context):
        prefs = context.preferences.addons[__package__].preferences
        template = os.path.join(os.path.dirname(__file__), "hko", "defaults.hko")
        path = os.path.join(bin_folder(), "defaults.hko")
        write_hko(template, path, get_matrix(prefs))

        self.report({'INFO'}, f"Saved {path}")
        return {'FINISHED'}