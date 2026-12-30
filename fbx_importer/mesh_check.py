import numpy

MIN_EDGE = 0.0002

def read(items, name, size, dtype):
    values = numpy.zeros(len(items) * size, dtype=dtype)
    items.foreach_get(name, values)
    return values

def check_mesh(obj):
    mesh = obj.data
    problems = []

    corners = read(mesh.polygons, "loop_total", 1, numpy.int32)
    not_triangles = (corners != 3).sum()
    if not_triangles:
        problems.append(f"mesh is not triangular")

    if len(mesh.uv_layers) == 0:
        problems.append("no UV map")

    if len(mesh.materials) not in (0, 1):
        problems.append(f"{len(mesh.materials)} materials, must be 1 or none")

    positions = read(mesh.vertices, "co", 3, numpy.float32).reshape(-1, 3)
    edges = read(mesh.edges, "vertices", 2, numpy.int32).reshape(-1, 2)
    lengths = numpy.linalg.norm(positions[edges[:, 0]] - positions[edges[:, 1]], axis=1)
    short = (lengths < MIN_EDGE).sum()
    if short:
        problems.append(f"edges so short that vertices could be merged")

    used = numpy.unique(read(mesh.loops, "vertex_index", 1, numpy.int32))
    loose = len(mesh.vertices) - len(used)
    if loose:
        problems.append(f"vertices without a face")

    if any(m.type == 'ARMATURE' for m in obj.modifiers):
        unweighted = sum(1 for v in mesh.vertices if not v.groups)
        if unweighted:
            problems.append(f"{unweighted} vertices without weights")

    return problems