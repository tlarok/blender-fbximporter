import bpy, os, json

def export_folder():
    if not bpy.data.filepath:
        raise RuntimeError("Save the .blend file first")
    custom = bpy.context.scene.export_data_path
    if custom:
        return bpy.path.abspath(custom)
    return os.path.join(os.path.dirname(bpy.data.filepath), "export_data")

def export_path(file_name="to_export.json"):
    folder = export_folder()
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, file_name)

def get_id(obj):
    if "uid" not in obj:
        obj["uid"] = next_id()
    return obj["uid"]

def next_id():
    ids = [o["uid"] for o in bpy.data.objects if o.type == 'MESH' and "uid" in o]
    if bpy.data.is_saved:
        for file_name in ("to_export.json", "collidables.json"):
            path = export_path(file_name)
            if os.path.exists(path):
                with open(path) as f:
                    ids += [int(key) for key in json.load(f) if key.isdigit()]

    return max(ids, default=0) + 1

def save_entry(obj, attributes):
    path = export_path()

    data = {}
    if os.path.exists(path):
        with open(path, "r") as f:
            data = json.load(f)
    
    key = str(get_id(obj))
    entry = data.setdefault(key, {})
    entry["name"] = obj.name
    entry.setdefault("attributes", {}).update(attributes)

    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    return entry

def rename_entry(obj, old_name, new_name):
    path = export_path()

    data = {}
    if os.path.exists(path):
        with open(path, "r") as f:
            data = json.load(f)
    
    key = str(get_id(obj))
    entry = data[key]
    # dunno, what if user changes
    entry["name"] = obj.name
    entry["attributes"][new_name] = entry["attributes"].pop(old_name)

    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    return entry

def delete_entry(obj, name):
    path = export_path()

    data = {}
    if os.path.exists(path):
        with open(path, "r") as f:
            data = json.load(f)
    
    key = str(get_id(obj))
    entry = data[key]["attributes"].pop(name)

    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    return entry

def save_collidable(obj, info):
    path = export_path("collidables.json")

    data = {}
    if os.path.exists(path):
        with open(path, "r") as f:
            data = json.load(f)

    key = str(get_id(obj))
    entry = data.setdefault(key, {})
    entry["name"] = obj.name
    entry.update(info)

    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    return entry

def read_collidables():
    path = export_path("collidables.json")
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        return json.load(f)

def delete_collidable(key):
    data = read_collidables()
    entry = data.pop(key, None)
    with open(export_path("collidables.json"), "w") as f:
        json.dump(data, f, indent=2)
    return entry