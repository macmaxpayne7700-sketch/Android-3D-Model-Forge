"""Procedural chibi humanoid generator for Blender (run headless).

Usage (inside Blender):
  blender -b --factory-startup --python-exit-code 1 --python scripts/generate_model.py -- \
      --name "Forge Kid" --out out --blend --render

Coordinate convention: Blender Z-up, metres, character faces -Y (glTF exports this as +Z front, Y-up).
Character's LEFT side is +X. Every humanoid is built in a T-pose by construction.
"""
import argparse
import json
import math
import os
import re
import sys

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clay_chibi  # noqa: E402
import gorilla  # noqa: E402
import lizard_refined  # noqa: E402
import lizard_warrior  # noqa: E402
import round_buddy  # noqa: E402
import snow_buddy  # noqa: E402
import wolf  # noqa: E402
import export_model  # noqa: E402

GENERATOR_VERSION = "0.5.0"
DEFAULT_NAMES = {"chibi_humanoid": "Forge Kid", "clay_chibi": "Clay Chibi", "gorilla": "Gorilla", "round_buddy": "Round Buddy", "snow_buddy": "Snow Buddy", "lizard_warrior": "Lizard Warrior", "lizard_refined": "Lizard Warrior Refined", "wolf": "Nordic Wolf"}

# --- T-pose construction parameters (the validator re-checks these on the exported GLB) ---
SHOULDER_Z = 0.645
ARM_RADIUS = 0.055
HIP_X = 0.085

BONES = [
    # name, head, tail, parent
    ("root", (0, 0, 0), (0, 0, 0.10), None),
    ("pelvis", (0, 0, 0.36), (0, 0, 0.44), "root"),
    ("spine", (0, 0, 0.44), (0, 0, 0.68), "pelvis"),
    ("neck", (0, 0, 0.68), (0, 0, 0.74), "spine"),
    ("head", (0, 0, 0.74), (0, 0, 1.22), "neck"),
]
for _s, _x in (("L", 1), ("R", -1)):
    BONES += [
        (f"upper_arm.{_s}", (0.10 * _x, 0, SHOULDER_Z), (0.29 * _x, 0, SHOULDER_Z), "spine"),
        (f"forearm.{_s}", (0.29 * _x, 0, SHOULDER_Z), (0.45 * _x, 0, SHOULDER_Z), f"upper_arm.{_s}"),
        (f"hand.{_s}", (0.45 * _x, 0, SHOULDER_Z), (0.56 * _x, 0, SHOULDER_Z), f"forearm.{_s}"),
        (f"thigh.{_s}", (HIP_X * _x, 0, 0.38), (HIP_X * _x, 0, 0.24), "pelvis"),
        (f"shin.{_s}", (HIP_X * _x, 0, 0.24), (HIP_X * _x, 0, 0.06), f"thigh.{_s}"),
        (f"foot.{_s}", (HIP_X * _x, 0, 0.06), (HIP_X * _x, -0.12, 0.03), f"shin.{_s}"),
    ]


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--model-type", default="chibi_humanoid", choices=list(DEFAULT_NAMES))
    p.add_argument("--name", default="")
    p.add_argument("--skin", default="", help="skin/clay colour; empty = type default")
    p.add_argument("--hair", default="", help="hair/fur colour; empty = type default")
    p.add_argument("--shirt", default="#E8553D")
    p.add_argument("--shorts", default="#2F4A8A")
    p.add_argument("--shoes", default="#F4F1EA")
    p.add_argument("--out", default="out")
    p.add_argument("--blend", action="store_true", help="also save an editable .blend")
    p.add_argument("--render", action="store_true", help="render preview PNGs with Cycles (CPU)")
    p.add_argument("--no-rig", action="store_true")
    return p.parse_args(argv)


def slugify(name):
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s or "character"


def hex_to_linear(h):
    h = h.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"Bad colour '{h}', expected #RRGGBB")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255.0
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, 1.0)


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def material(name, hexcol, rough=0.6):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = hex_to_linear(hexcol)
    bsdf.inputs["Roughness"].default_value = rough
    m.diffuse_color = hex_to_linear(hexcol)
    return m


def build_bmesh(kind, taper=1.0, segments=24):
    bm = bmesh.new()
    if kind == "sphere":
        bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=segments * 2 // 3, radius=0.5)
    elif kind == "cyl":
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments,
                              radius1=0.5, radius2=0.5 * taper, depth=1.0)
    elif kind == "cone":
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments,
                              radius1=0.5, radius2=0.0, depth=1.0)
    elif kind == "cube":
        bmesh.ops.create_cube(bm, size=1.0)
    else:
        raise ValueError(kind)
    return bm


def part(name, kind, size, loc, mat, bone, rot=(0, 0, 0), taper=1.0, bevel=0.0,
         subsurf=0, solidify=0.0, cut=None, segments=24):
    """Create one mesh part with geometry baked in world space (identity object transform)."""
    bm = build_bmesh(kind, taper, segments)
    if cut:  # cut(v) -> True to delete vertex (in unit-primitive space)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if cut(v.co)], context="VERTS")
    m = (Matrix.Translation(loc) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()
         @ Matrix.Diagonal((*size, 1.0)))
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(obj)
    if solidify:
        mod = obj.modifiers.new("solid", "SOLIDIFY")
        mod.thickness = solidify
        mod.offset = 1.0
    if bevel:
        mod = obj.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        mod.limit_method = "ANGLE"
    if subsurf:
        mod = obj.modifiers.new("subsurf", "SUBSURF")
        mod.levels = subsurf
        mod.render_levels = subsurf
    if obj.modifiers:  # bake modifiers into the mesh so export == what we validate
        dg = bpy.context.evaluated_depsgraph_get()
        baked = bpy.data.meshes.new_from_object(obj.evaluated_get(dg))
        old = obj.data
        obj.modifiers.clear()
        obj.data = baked
        bpy.data.meshes.remove(old)
        baked.name = name
    for poly in obj.data.polygons:
        poly.use_smooth = True
    obj.data.materials.append(mat)
    obj["bone"] = bone
    return obj


def build_character(a):
    M = {
        "Skin": material("Skin", a.skin or "#F2C9A0", 0.55),
        "Hair": material("Hair", a.hair or "#3B2417", 0.45),
        "Shirt": material("Shirt", a.shirt, 0.7),
        "Shorts": material("Shorts", a.shorts, 0.7),
        "Shoe": material("Shoe", a.shoes, 0.5),
        "Sole": material("Sole", "#3A3A3A", 0.8),
        "EyeWhite": material("EyeWhite", "#FFFFFF", 0.3),
        "Pupil": material("Pupil", "#1B1B2A", 0.15),
        "Brow": material("Brow", a.hair or "#3B2417", 0.6),
        "Mouth": material("Mouth", "#8E2B2B", 0.5),
    }
    P = []
    # Head (oversized, ~40% of height) and face. Head ellipsoid semi-axes: 0.26, 0.239, 0.247.
    P.append(part("Head", "sphere", (0.52, 0.478, 0.494), (0, 0, 0.98), M["Skin"], "head", segments=32))
    for s, x in (("L", 1), ("R", -1)):
        P.append(part(f"Ear_{s}", "sphere", (0.04, 0.07, 0.09), (0.255 * x, 0.0, 0.97), M["Skin"], "head", segments=16))
        P.append(part(f"Eye_{s}", "sphere", (0.085, 0.035, 0.105), (0.085 * x, -0.222, 0.99), M["EyeWhite"], "head", segments=20))
        P.append(part(f"Pupil_{s}", "sphere", (0.05, 0.02, 0.062), (0.083 * x, -0.236, 0.985), M["Pupil"], "head", segments=16))
        P.append(part(f"EyeShine_{s}", "sphere", (0.016, 0.008, 0.016), (0.072 * x, -0.2465, 1.0), M["EyeWhite"], "head", segments=10))
        P.append(part(f"Eyebrow_{s}", "cube", (0.075, 0.018, 0.017), (0.088 * x, -0.214, 1.068), M["Brow"], "head",
                      rot=(0, -2 * x, 0), bevel=0.006, subsurf=1))
    P.append(part("Nose", "sphere", (0.04, 0.03, 0.035), (0, -0.240, 0.945), M["Skin"], "head", segments=16))
    P.append(part("Mouth", "sphere", (0.10, 0.022, 0.035), (0, -0.222, 0.892), M["Mouth"], "head", segments=16))
    # Hair: a shell over the skull, cut higher at the front to expose the forehead, plus tufts.
    P.append(part("Hair", "sphere", (0.56, 0.53, 0.53), (0, 0.012, 1.0), M["Hair"], "head",
                  cut=lambda c: c.z < 0.06 - 0.5 * c.y, solidify=0.025, subsurf=1, segments=32))
    # Tufts sit on the hair surface, each pointing outward along its own direction (symmetric pairs).
    hc, hr = Vector((0, 0.012, 1.0)), Vector((0.29, 0.28, 0.28))
    tufts = [(0, -0.55, 0.83), (0.38, -0.42, 0.82), (-0.38, -0.42, 0.82), (0, 0.15, 1),
             (0.5, 0.15, 0.85), (-0.5, 0.15, 0.85), (0, 0.65, 0.75), (0.3, 0.55, 0.78), (-0.3, 0.55, 0.78)]
    for i, d in enumerate(tufts):
        d = Vector(d).normalized()
        loc = hc + Vector((d.x * hr.x, d.y * hr.y, d.z * hr.z)) * 1.02
        rot = [math.degrees(v) for v in d.to_track_quat("Z", "Y").to_euler()]
        P.append(part(f"HairTuft_{i}", "cone", (0.17, 0.17, 0.28), loc, M["Hair"], "head",
                      rot=rot, subsurf=1, segments=12))
    # Body
    P.append(part("Neck", "cyl", (0.1, 0.1, 0.09), (0, 0, 0.71), M["Skin"], "neck", segments=16))
    P.append(part("Torso", "cyl", (0.30, 0.234, 0.27), (0, 0, 0.56), M["Shirt"], "spine", taper=0.85,
                  bevel=0.03, subsurf=1))
    P.append(part("Shorts", "cyl", (0.29, 0.232, 0.13), (0, 0, 0.385), M["Shorts"], "pelvis", bevel=0.025, subsurf=1))
    for s, x in (("L", 1), ("R", -1)):
        # Arms: horizontal along X at shoulder height (T-pose).
        P.append(part(f"UpperArm_{s}", "cyl", (0.11, 0.11, 0.21), (0.20 * x, 0, SHOULDER_Z), M["Shirt"],
                      f"upper_arm.{s}", rot=(0, 90, 0), bevel=0.02, subsurf=1, segments=16))
        P.append(part(f"Forearm_{s}", "cyl", (0.084, 0.084, 0.17), (0.37 * x, 0, SHOULDER_Z), M["Skin"],
                      f"forearm.{s}", rot=(0, 90, 0), bevel=0.015, subsurf=1, segments=16))
        P.append(part(f"Hand_{s}", "sphere", (0.12, 0.085, 0.10), (0.50 * x, 0, SHOULDER_Z), M["Skin"],
                      f"hand.{s}", segments=20))
        P.append(part(f"Thumb_{s}", "sphere", (0.055, 0.035, 0.035), (0.475 * x, -0.04, SHOULDER_Z + 0.012),
                      M["Skin"], f"hand.{s}", rot=(0, 0, -30 * x), segments=12))
        # Legs: straight, vertical.
        P.append(part(f"ShortsLeg_{s}", "cyl", (0.13, 0.13, 0.15), (HIP_X * x, 0, 0.30), M["Shorts"],
                      f"thigh.{s}", bevel=0.02, subsurf=1, segments=16))
        P.append(part(f"Shin_{s}", "cyl", (0.09, 0.09, 0.19), (HIP_X * x, 0, 0.165), M["Skin"],
                      f"shin.{s}", segments=16))
        # Feet point forward (-Y).
        P.append(part(f"Shoe_{s}", "cube", (0.12, 0.22, 0.085), (HIP_X * x, -0.03, 0.0525), M["Shoe"],
                      f"foot.{s}", bevel=0.03, subsurf=1))
        P.append(part(f"Sole_{s}", "cube", (0.118, 0.215, 0.03), (HIP_X * x, -0.03, 0.015), M["Sole"],
                      f"foot.{s}", bevel=0.008, subsurf=1))
    return P


def _seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (p - (a + ab * t)).length


def auto_weights(obj, bone_list):
    """Blended skin weights: inverse distance^6 to each bone segment, top 3 bones, normalised.
    Deterministic and robust in headless runs (Blender's heat weighting can fail on dense meshes)."""
    segs = [(n, Vector(h), Vector(t)) for n, h, t, _ in bone_list if n != "root"]
    groups = {n: obj.vertex_groups.new(name=n) for n, _, _ in segs}
    for v in obj.data.vertices:
        ds = sorted((max(_seg_dist(v.co, h, t), 1e-4), n) for n, h, t in segs)[:3]
        ws = [(1.0 / d ** 6, n) for d, n in ds]
        total = sum(w for w, _ in ws)
        for w, n in ws:
            if w / total > 0.01:
                groups[n].add([v.index], w / total, "REPLACE")




def _wolf_weight_candidates(obj, vertex=None):
    """Return only the anatomically adjacent bones for this mesh or fused surface region."""
    region = obj.get("wolf_region", "")
    if region == "body_full":
        if vertex is None:
            return ["pelvis", "spine"]
        x, y, z = abs(vertex.co.x), vertex.co.y, vertex.co.z
        side = "L" if vertex.co.x > 0 else "R"
        # Restrict leg influences to the lateral limb corridors. Broad Y thresholds
        # also catch the underside/ribcage of the fused torso and cause body drift.
        front_corridor = x > 0.10 and y < -0.285
        hind_corridor = x > 0.10 and y > 0.235
        if x > 0.10 and z < 0.20:
            if y < -0.285:
                return [f"front_lower.{side}", f"front_paw.{side}"]
            if y > 0.235:
                return [f"hind_lower.{side}", f"hind_paw.{side}"]
        if front_corridor and z < 0.78:
            return ["spine", f"front_upper.{side}"] if z > 0.42 else [f"front_upper.{side}", f"front_lower.{side}"]
        if hind_corridor and z < 0.78:
            return ["pelvis", f"hind_upper.{side}"] if z > 0.40 else [f"hind_upper.{side}", f"hind_lower.{side}"]
        if y < -0.26 and z > 0.62:
            return ["spine", "neck"]
        return ["pelvis", "spine"]
    if region == "head":
        return ["neck", "head"]
    if region == "tail_full":
        if vertex is None:
            return ["tail", "tail_mid", "tail_tip"]
        y, z = vertex.co.y, vertex.co.z
        # The tapered tube follows a descending arc; identify its tip by
        # the lower tail profile as well as its rearward Y position.
        # The voxel-unioned tail loses the original part boundaries. Start the
        # final segment's influence where the TailTip mesh begins, with overlap
        # onto tail_mid so the joint remains smoothly blended after remeshing.
        # This region is explicitly checked by the wolf deformation test.
        if y > 0.68 and z < 0.68:
            return ["tail_mid", "tail_tip"]
        if y < 0.60:
            return ["pelvis", "tail"]
        return ["tail", "tail_mid"]

    n = obj.name
    side = "L" if "_L" in n else "R"
    if n in {"Body", "Belly", "Hindquarters"}:
        return ["pelvis", "spine"]
    if n == "Ribcage" or n == "Shoulder_Mane" or n == "Neck":
        return ["spine", "neck"]
    if n.startswith(("Cheek_", "Ear", "Eye")):
        return ["neck", "head"]
    if n.startswith(("Muzzle", "Nose")) or n == "Jaw":
        return ["head", "jaw"]
    if n.startswith(("FrontLegUpper_",)):
        return ["spine", f"front_upper.{side}"]
    if n.startswith(("FrontLegLower_",)):
        return [f"front_upper.{side}", f"front_lower.{side}"]
    if n.startswith(("FrontPaw_", "FrontToe_", "FrontClaw_")):
        return [f"front_lower.{side}", f"front_paw.{side}"]
    if n.startswith(("HindLegUpper_",)):
        return ["pelvis", f"hind_upper.{side}"]
    if n.startswith(("HindLegLower_",)):
        return [f"hind_upper.{side}", f"hind_lower.{side}"]
    if n.startswith(("HindPaw_", "HindToe_", "HindClaw_")):
        return [f"hind_lower.{side}", f"hind_paw.{side}"]
    if n == "Tail":
        return ["pelvis", "tail"]
    if n == "TailMid" or n.startswith("TailFur_"):
        return ["tail", "tail_mid"]
    if n == "TailTip":
        return ["tail_mid", "tail_tip"]
    if n.startswith(("Harness_", "Rune", "ShoulderClasp_", "Ruff_")):
        return ["spine", "neck"]
    if n.startswith("BackFur_"):
        return ["pelvis", "spine"]
    tag = obj.get("bone", "")
    return [tag] if tag else []


def wolf_auto_weights(obj, bone_list):
    """Apply normalised, two-bone skinning constrained to the wolf's anatomical chain."""
    bones = {n: (Vector(h), Vector(t)) for n, h, t, _ in bone_list}
    groups = {}
    for vertex in obj.data.vertices:
        candidates = [n for n in _wolf_weight_candidates(obj, vertex) if n in bones]
        if not candidates:
            raise RuntimeError(f"No anatomical skin influences for {obj.name!r} vertex {vertex.index}")
        for name in candidates:
            if name not in groups:
                groups[name] = obj.vertex_groups.new(name=name)
        distances = [(max(_seg_dist(vertex.co, *bones[n]), 1e-4), n) for n in candidates]
        distances.sort(key=lambda item: item[0])
        nearest = distances[:2]
        raw = [(1.0 / (d ** 4), n) for d, n in nearest]
        total = sum(w for w, _ in raw)
        for weight, name in raw:
            groups[name].add([vertex.index], weight / total, "REPLACE")


def _wolf_group_points(parts, group, min_weight=0.01):
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for obj in parts:
        vg = obj.vertex_groups.get(group)
        if vg is None:
            continue
        ev = obj.evaluated_get(dg)
        for vertex in obj.data.vertices:
            if any(g.group == vg.index and g.weight >= min_weight for g in vertex.groups):
                out.append(ev.matrix_world @ ev.data.vertices[vertex.index].co)
    return out


def _wolf_body_points(parts):
    """Sample torso vertices only; exclude leg-influenced vertices in the fused body shell."""
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for obj in parts:
        if obj.name != "Body":
            continue
        # Exclude every articulated limb group, including paw groups. Otherwise
        # paw vertices are incorrectly counted as torso and create false drift.
        leg_groups = {vg.index for vg in obj.vertex_groups
                      if vg.name.startswith(("front_upper.", "front_lower.", "front_paw.",
                                             "hind_upper.", "hind_lower.", "hind_paw."))}
        ev = obj.evaluated_get(dg)
        for vertex in obj.data.vertices:
            if any(g.group in leg_groups and g.weight > 1e-6 for g in vertex.groups):
                continue
            out.append(ev.matrix_world @ ev.data.vertices[vertex.index].co)
    return out


def _wolf_centroid(points):
    if not points:
        return Vector()
    return sum(points, Vector()) / len(points)


def wolf_deformation_selftest(rig, parts):
    """Exercise all four leg chains, head/jaw and three tail segments; torso must stay still."""
    joints = (
        "front_upper.L", "front_lower.L", "front_paw.L",
        "front_upper.R", "front_lower.R", "front_paw.R",
        "hind_upper.L", "hind_lower.L", "hind_paw.L",
        "hind_upper.R", "hind_lower.R", "hind_paw.R",
        "head", "jaw", "tail", "tail_mid", "tail_tip",
    )
    results = {}
    for name in joints:
        pb = rig.pose.bones.get(name)
        before = _wolf_group_points(parts, name)
        body_before = _wolf_body_points(parts)
        if pb is None or not before or not body_before:
            results[name] = {"pass": False, "reason": "missing bone, weighted vertices, or torso sample"}
            continue
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (math.radians(18), 0, 0)
        bpy.context.view_layer.update()
        after = _wolf_group_points(parts, name)
        body_after = _wolf_body_points(parts)
        pb.rotation_euler = (0, 0, 0)
        bpy.context.view_layer.update()
        moved = (_wolf_centroid(after) - _wolf_centroid(before)).length if after else 0.0
        drift_pairs = [((b - a).length, i, a, b)
                       for i, (a, b) in enumerate(zip(body_before, body_after))]
        drift, drift_index, drift_from, drift_to = max(
            drift_pairs, default=(0.0, -1, Vector(), Vector()), key=lambda item: item[0])
        ok = len(before) == len(after) and len(body_before) == len(body_after) and moved > 0.002 and drift < 0.002
        results[name] = {
            "pass": ok, "weighted_vertices": len(before),
            "torso_sample_vertices": len(body_before),
            "moved_m": round(moved, 5), "torso_drift_m": round(drift, 5),
            "drift_sample_index": drift_index,
            "drift_from": [round(v, 5) for v in drift_from],
            "drift_to": [round(v, 5) for v in drift_to],
        }
    return {"joints": results, "pass": all(v.get("pass", False) for v in results.values())}


def build_rig(parts, bone_list, model_type=None):
    arm_data = bpy.data.armatures.new("Armature")
    rig = bpy.data.objects.new("Armature", arm_data)
    bpy.context.scene.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for name, head, tail, parent in bone_list:
        b = arm_data.edit_bones.new(name)
        b.head, b.tail = Vector(head), Vector(tail)
        if parent:
            b.parent = arm_data.edit_bones[parent]
            b.use_connect = (Vector(head) - arm_data.edit_bones[parent].tail).length < 1e-6
    bpy.ops.object.mode_set(mode="OBJECT")
    for obj in parts:
        if model_type == "wolf":
            wolf_auto_weights(obj, bone_list)
        elif obj["bone"]:  # existing non-wolf models retain their established binding
            vg = obj.vertex_groups.new(name=obj["bone"])
            vg.add(range(len(obj.data.vertices)), 1.0, "REPLACE")
        else:
            auto_weights(obj, bone_list)
        mod = obj.modifiers.new("Armature", "ARMATURE")
        mod.object = rig
        obj.parent = rig
    return rig


def world_bbox(obj):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = obj.evaluated_get(dg)
    pts = [ev.matrix_world @ v.co for v in ev.data.vertices]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi


def _verts_by_group(parts, group, min_w=0.5):
    """World positions (evaluated, i.e. posed) of vertices mostly weighted to `group`."""
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for o in parts:
        vg = o.vertex_groups.get(group)
        if not vg:
            continue
        ev = o.evaluated_get(dg)
        for v in o.data.vertices:
            if any(g.group == vg.index and g.weight >= min_w for g in v.groups):
                out.append(ev.matrix_world @ ev.data.vertices[v.index].co)
    return out


def _verts_unaffected_by(parts, groups):
    """World positions of vertices with no weight at all on any of `groups`."""
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for o in parts:
        idx = {vg.index for vg in o.vertex_groups if vg.name in groups}
        ev = o.evaluated_get(dg)
        out += [ev.matrix_world @ ev.data.vertices[v.index].co for v in o.data.vertices
                if not any(g.group in idx and g.weight > 0 for g in v.groups)]
    return out


def _centroid(pts):
    return sum(pts, Vector()) / len(pts)


def deformation_selftest(rig, parts):
    """Pose the left arm, confirm the hand follows and the spine region does not, then restore rest pose."""
    arm = {"upper_arm.L", "forearm.L", "hand.L"}
    hand0, spine0 = _verts_by_group(parts, "hand.L"), _verts_unaffected_by(parts, arm)
    pb = rig.pose.bones["upper_arm.L"]
    pb.rotation_mode = "XYZ"
    pb.rotation_euler = (0, 0, math.radians(-45))
    bpy.context.view_layer.update()
    hand1, spine1 = _verts_by_group(parts, "hand.L"), _verts_unaffected_by(parts, arm)
    pb.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update()
    moved = (_centroid(hand1) - _centroid(hand0)).length
    drift = max((p1 - p0).length for p0, p1 in zip(spine0, spine1))
    ok = moved > 0.05 and drift < 1e-4 and all(math.isfinite(c) for p in hand1 for c in p)
    return {"hand_moved_m": round(moved, 4), "rest_of_body_drift_m": round(drift, 6),
            "hand_verts": len(hand0), "pass": ok}


def tpose_selfcheck(parts):
    """Arm band (just outside the torso) vs hand band (outer 15%) must be level: arms horizontal."""
    pts = [o.matrix_world @ v.co for o in parts for v in o.data.vertices]
    res = {}
    for s, sign in (("L", 1), ("R", -1)):
        side = [p for p in pts if p.x * sign > 0]
        reach = max(abs(p.x) for p in side)
        root = _centroid([p for p in side if 0.55 * reach <= abs(p.x) <= 0.65 * reach])  # outside head/torso width
        hand = _centroid([p for p in side if abs(p.x) >= 0.85 * reach])
        res[f"arm_angle_deg_{s}"] = round(math.degrees(math.atan2(abs(hand.z - root.z), abs(hand.x - root.x))), 3)
    res["pass"] = all(v <= 5.0 for v in res.values())
    return res


def main():
    a = parse_args()
    a.name = a.name or DEFAULT_NAMES[a.model_type]
    slug = slugify(a.name)
    os.makedirs(a.out, exist_ok=True)
    reset_scene()
    if a.model_type == "clay_chibi":
        parts, bone_list = clay_chibi.build(a, material), clay_chibi.bones()
    elif a.model_type == "round_buddy":
        parts, bone_list = round_buddy.build(a, material, part), round_buddy.bones()
    elif a.model_type == "lizard_refined":
        parts, bone_list = lizard_refined.build(a, material, part), lizard_refined.bones()
    elif a.model_type == "lizard_warrior":
        parts, bone_list = lizard_warrior.build(a, material, part), lizard_warrior.bones()
    elif a.model_type == "gorilla":
        parts, bone_list = gorilla.build(a, material, part), gorilla.bones()
    elif a.model_type == "snow_buddy":
        parts, bone_list = snow_buddy.build(a, material), snow_buddy.bones()
    elif a.model_type == "wolf":
        parts, bone_list = wolf.build(a, material, part), wolf.bones()
        parts = wolf.fuse_anatomy(parts)
    else:
        parts, bone_list = build_character(a), BONES
    rig = None if a.no_rig else build_rig(parts, bone_list, a.model_type)
    if a.model_type == "wolf":
        tpose = {"pass": None, "type": "quadruped",
                 "note": "geometry and rest-pose checks run against the exported GLB"}
        deform = wolf_deformation_selftest(rig, parts) if rig else None
        if deform and not deform["pass"]:
            raise SystemExit(f"Wolf deformation self-test failed: {deform}")
    else:
        tpose = tpose_selfcheck(parts)
        if not tpose["pass"]:
            raise SystemExit(f"T-pose self-check failed: {tpose}")
        deform = deformation_selftest(rig, parts) if rig else None
        if deform and not deform["pass"]:
            raise SystemExit(f"Rig deformation self-test failed: {deform}")

    files = {"glb": export_model.export_glb(os.path.join(a.out, f"{slug}.glb"))}
    if a.blend:
        files["blend"] = export_model.save_blend(os.path.join(a.out, f"{slug}.blend"))
    if a.render:
        files["previews"] = export_model.render_previews(parts, a.out, slug)

    tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in parts)
    lo = Vector((1e9,) * 3)
    hi = Vector((-1e9,) * 3)
    for o in parts:
        l, h = world_bbox(o)
        lo = Vector(map(min, lo, l))
        hi = Vector(map(max, hi, h))
    info = {
        "generator": a.model_type, "generator_version": GENERATOR_VERSION,
        "blender": bpy.app.version_string, "name": a.name, "slug": slug,
        "colors": {"skin": a.skin or "default", "hair": a.hair or "default", "shirt": a.shirt, "shorts": a.shorts, "shoes": a.shoes},
        "parts": len(parts), "triangles": tris,
        "vertices": sum(len(o.data.vertices) for o in parts),
        "materials": sorted({o.data.materials[0].name for o in parts}),
        "bbox_min_m": [round(c, 4) for c in lo], "bbox_max_m": [round(c, 4) for c in hi],
        "rig": {"bones": len(bone_list), "skinning": "constrained blended per-vertex" if a.model_type == "wolf" else ("rigid per-part" if all(o["bone"] for o in parts) else "blended distance weights")} if rig else None,
        "tpose_selfcheck": tpose, "deformation_selftest": deform, "files": files,
    }
    with open(os.path.join(a.out, "generation.json"), "w") as f:
        json.dump(info, f, indent=2)
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
