import os, json
from .export_data import export_path

EXPORT_MODES = {"float": 0, "distance": 1, "angle": 2}

def read_color(color, low, high):
    r, g, b = color[0], color[1], color[2]
    if r * 0.999 > (g + b) / 2:
        value = -r
    else:
        value = (r + g + b) / 3
    return low + value * (high - low)

def read_floats(obj, name, info):
    low = info.get("min", 0.0)
    high = info.get("max", 1.0)
    if name in obj.data.color_attributes:
        return [read_color(d.color, low, high) for d in obj.data.color_attributes[name].data]

    index = obj.vertex_groups[name].index
    weights = [0.0] * len(obj.data.vertices)
    for v in obj.data.vertices:
        for g in v.groups:
            if g.group == index:
                weights[v.index] = g.weight
    return [low + w * (high - low) for w in weights]

def collidable_data(obj):
    shape = obj["collidable_type"]
    data = {"shape": shape}
    if shape == "capsule":
        scale = obj.matrix_world.to_scale()
        data["radius_top"] = obj.get("size_bottom", 1.0) * 0.0625 * scale.x
        data["radius_bottom"] = obj.get("size_top", 1.0) * 0.0625 * scale.x
        data["height"] = (obj.get("length", 0.342191) - 0.125) * scale.z
    return data

def write_json(folder, file_name, data):
    with open(os.path.join(folder, file_name), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def write_data(folder, objs):
    os.makedirs(folder, exist_ok=True)
    registered = {}
    if os.path.exists(export_path()):
        with open(export_path()) as f:
            registered = json.load(f)

    selections, faces, groups, collidables, problems = {}, {}, {}, {}, []
    for obj in objs:
        if obj.type != 'MESH':
            continue
        if "collidable_type" in obj:
            collidables[obj.name] = collidable_data(obj)
            continue

        attributes = registered.get(str(obj.get("uid")), {}).get("attributes", {})
        if not attributes:
            continue
        if any(len(p.vertices) != 3 for p in obj.data.polygons):
            problems.append(f"{obj.name} is not triangulated")
            continue

        corners = [loop.vertex_index for loop in obj.data.loops]
        for name, info in attributes.items():
            if name not in obj.data.attributes and name not in obj.vertex_groups:
                problems.append(f"{obj.name}: {name} is missing")
            elif info["subtype"] == "vertex":
                values = [d.value for d in obj.data.attributes[name].data]
                selections.setdefault(obj.name, {})[name] = [i for i, v in enumerate(corners) if values[v]]
            elif info["subtype"] == "face":
                faces.setdefault(obj.name, {})[name] = [i for i, d in enumerate(obj.data.attributes[name].data) if d.value]
            else:
                values = read_floats(obj, name, info)
                groups.setdefault(obj.name, {})[name] = {
                    "export_mode": EXPORT_MODES[info["subtype"]],
                    "weights": [values[v] for v in corners],
                }

    os.makedirs(os.path.join(folder, "selectionsets"), exist_ok=True)
    write_json(folder, os.path.join("selectionsets", "uv_faces.json"), faces)
    write_json(folder, "selection.json", selections)
    write_json(folder, "groups.json", groups)
    write_json(folder, "collidables.json", collidables)
    return problems