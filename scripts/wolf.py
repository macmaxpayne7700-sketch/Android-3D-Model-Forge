"""Nordic Wolf generator v0.5: fused anatomy, integrated paws/ears/tail and articulated quadruped rig.

Nordic Wolf: procedural quadruped with a silver coat, ice-blue eyes and restrained Norse tack.

Blender Z-up; the wolf faces -Y. Dimensions are kept near a real wolf's proportions:
long low torso, deep chest, four articulated legs, tapered muzzle and bushy tail.
"""
import math
import bpy
from mathutils import Vector


def bones():
    b = [
        ("root", (0, 0, 0.18), (0, 0, 0.30), None),
        ("pelvis", (0, 0.38, 0.72), (0, 0.16, 0.76), "root"),
        ("spine", (0, 0.16, 0.76), (0, -0.22, 0.80), "pelvis"),
        ("neck", (0, -0.22, 0.80), (0, -0.52, 0.88), "spine"),
        ("head", (0, -0.52, 0.88), (0, -0.78, 0.84), "neck"),
        ("jaw", (0, -0.70, 0.72), (0, -0.88, 0.70), "head"),
        ("tail", (0, 0.38, 0.75), (0, 0.57, 0.65), "pelvis"),
        ("tail_mid", (0, 0.57, 0.65), (0, 0.75, 0.52), "tail"),
        ("tail_tip", (0, 0.75, 0.52), (0, 0.94, 0.39), "tail_mid"),
    ]
    for side, sx in (("L", 1), ("R", -1)):
        for leg, y, parent, upper_z, knee_y, knee_z, paw_y in (
            ("front", -0.34, "spine", 0.72, -0.36, 0.38, -0.43),
            ("hind", 0.34, "pelvis", 0.70, 0.20, 0.36, 0.27),
        ):
            upper = f"{leg}_upper.{side}"
            lower = f"{leg}_lower.{side}"
            paw = f"{leg}_paw.{side}"
            b += [
                (upper, (sx * 0.22, y, upper_z), (sx * 0.22, knee_y, knee_z), parent),
                (lower, (sx * 0.22, knee_y, knee_z), (sx * 0.22, paw_y, 0.13), upper),
                (paw, (sx * 0.22, paw_y, 0.13), (sx * 0.22, paw_y - 0.10, 0.10), lower),
            ]
    return b


def build(a, material, part):
    coat = material("Silver frost coat", a.skin or "#B5C2CE", 0.84)
    # Subtle micro-grain and sheen suggest short winter guard fur without visible rings.
    coat_nodes = coat.node_tree.nodes
    coat_links = coat.node_tree.links
    coat_bsdf = coat_nodes.get("Principled BSDF")
    fur_noise = coat_nodes.new("ShaderNodeTexNoise")
    fur_noise.inputs["Scale"].default_value = 92.0
    fur_noise.inputs["Detail"].default_value = 2.0
    fur_noise.inputs["Roughness"].default_value = 0.68
    fur_bump = coat_nodes.new("ShaderNodeBump")
    fur_bump.inputs["Strength"].default_value = 0.045
    fur_bump.inputs["Distance"].default_value = 0.0018
    fur_coord = coat_nodes.new("ShaderNodeTexCoord")
    coat_links.new(fur_coord.outputs["Generated"], fur_noise.inputs["Vector"])
    coat_links.new(fur_noise.outputs["Fac"], fur_bump.inputs["Height"])
    coat_links.new(fur_bump.outputs["Normal"], coat_bsdf.inputs["Normal"])
    if "Sheen Weight" in coat_bsdf.inputs:
        coat_bsdf.inputs["Sheen Weight"].default_value = 0.22
    if "Sheen Roughness" in coat_bsdf.inputs:
        coat_bsdf.inputs["Sheen Roughness"].default_value = 0.72
    shadow = material("Slate underfur", "#536A7D", 0.88)
    white = material("Snow highlights", "#DCE6EF", 0.76)
    dark = material("Charcoal details", "#202B37", 0.48)
    leather = material("Weathered Norse leather", "#563B2C", 0.58)
    gold = material("Aged Norse gold", "#B88A42", 0.34)
    blue = material("Glacial blue eyes", "#36C9F4", 0.18)
    inner = material("Ear inner", "#596A7C", 0.78)

    P = []

    def ell(name, size, loc, mat=coat, bone="spine", rot=(0, 0, 0)):
        P.append(part(name, "sphere", size, loc, mat, bone, rot=rot, segments=32, subsurf=1))
        return P[-1]

    def link(name, start, end, radius, mat, bone):
        # Build a tapered anatomical tube instead of a stretched sphere. The changing
        # cross-section gives shoulders, forearms, neck and tail a continuous muscle line.
        a0, a1 = Vector(start), Vector(end)
        d = a1 - a0
        length = d.length + radius * 1.25
        mid = (a0 + a1) * 0.5
        quat = d.to_track_quat("Z", "Y")
        profile = [
            (-0.50, 0.70), (-0.39, 0.88), (-0.20, 1.02),
            (0.02, 1.08), (0.24, 0.94), (0.40, 0.78), (0.50, 0.62),
        ]
        sides = 24
        verts, faces = [], []
        for t, scale in profile:
            z = t * length
            rx, ry = radius * 1.42 * scale, radius * 1.18 * scale
            for j in range(sides):
                angle = 2.0 * math.pi * j / sides
                local = Vector((rx * math.cos(angle), ry * math.sin(angle), z))
                verts.append(tuple(mid + quat @ local))
        for ring in range(len(profile) - 1):
            for j in range(sides):
                a = ring * sides + j
                b = ring * sides + (j + 1) % sides
                c = (ring + 1) * sides + (j + 1) % sides
                e = (ring + 1) * sides + j
                faces.append((a, b, c, e))
        faces.append(tuple(range(sides - 1, -1, -1)))
        faces.append(tuple((len(profile) - 1) * sides + j for j in range(sides)))
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(obj)
        for poly in mesh.polygons:
            poly.use_smooth = True
        mesh.materials.append(mat)
        obj["bone"] = bone
        P.append(obj)
        return obj

    # Long wolf torso and muscular chest/shoulder mass.
    # One continuous torso volume replaces three overlapping barrel-like masses.
    # This removes the visible transverse bands while preserving a deep chest
    # and long adult-wolf back silhouette.
    ell("Body", (0.275, 0.825, 0.255), (0, 0.045, 0.705), coat, "spine")
    ell("Belly", (0.185, 0.515, 0.105), (0, 0.035, 0.535), shadow, "spine")

    # Neck slopes forward into a broad, angular wolf head.
    link("Neck", (0, -0.28, 0.77), (0, -0.60, 0.91), 0.170, coat, "neck")
    ell("Head", (0.185, 0.335, 0.132), (0, -0.675, 0.905), coat, "head", (0, 0, 0))
    # Low cheek planes blend into the longer skull instead of reading as separate balls.
    ell("Cheek_L", (0.045, 0.060, 0.032), (0.105, -0.710, 0.855), coat, "head")
    ell("Cheek_R", (0.045, 0.060, 0.032), (-0.105, -0.710, 0.855), coat, "head")

    # A single tapered, ring-built muzzle replaces the detached pill-shaped primitive.
    def muzzle_mesh():
        rings = [
            (-0.785, 0.000, 0.850, 0.132, 0.074),
            (-0.855, 0.000, 0.847, 0.118, 0.067),
            (-0.925, 0.000, 0.850, 0.096, 0.057),
            (-0.995, 0.000, 0.858, 0.070, 0.046),
            (-1.055, 0.000, 0.865, 0.046, 0.034),
        ]
        verts, faces, sides = [], [], 24
        for y, cx, cz, rx, rz in rings:
            for j in range(sides):
                a0 = 2.0 * math.pi * j / sides
                verts.append((cx + rx * math.cos(a0), y, cz + rz * math.sin(a0)))
        for r in range(len(rings) - 1):
            for j in range(sides):
                a1, a2 = r * sides + j, r * sides + (j + 1) % sides
                b1, b2 = (r + 1) * sides + j, (r + 1) * sides + (j + 1) % sides
                faces.append((a1, a2, b2, b1))
        faces.append(tuple(range(sides - 1, -1, -1)))
        faces.append(tuple((len(rings) - 1) * sides + j for j in range(sides)))
        mesh = bpy.data.meshes.new("Muzzle")
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        obj = bpy.data.objects.new("Muzzle", mesh)
        bpy.context.scene.collection.objects.link(obj)
        for poly in mesh.polygons:
            poly.use_smooth = True
        mesh.materials.append(white)
        obj["bone"] = "head"
        return obj
    P.append(muzzle_mesh())
    # Nose overlaps the tapered tip instead of floating ahead of it.
    ell("Nose", (0.060, 0.044, 0.036), (0, -1.065, 0.872), dark, "head")
    ell("Jaw", (0.112, 0.155, 0.052), (0, -0.895, 0.790), shadow, "jaw")

    # Ears are pointed cones, set wide and swept slightly backward.
    for side, sx in (("L", 1), ("R", -1)):
        # One deeply embedded tapered ear per side: avoid a separate oval root
        # that reads as a second, detached ear in the rendered silhouette.
        P.append(part(f"EarTip_{side}", "cone", (0.090, 0.095, 0.205),
                      (sx * 0.150, -0.585, 1.045), coat, "head",
                      rot=(sx * -10, 0, sx * -10), segments=32, subsurf=2))
        # Recessed eye cluster follows the actual ellipsoid surface at this x/z.
        ell(f"EyeSocket_{side}", (0.025, 0.010, 0.017), (sx * 0.102, -0.748, 0.958), dark, "head")
        ell(f"Eye_{side}", (0.010, 0.006, 0.009), (sx * 0.102, -0.756, 0.959), blue, "head")
        ell(f"EyeGlint_{side}", (0.0025, 0.0015, 0.0025), (sx * 0.099, -0.762, 0.963), white, "head")
        ell(f"Brow_{side}", (0.052, 0.092, 0.026), (sx * 0.105, -0.720, 0.982), coat, "head", (sx * -8, 0, sx * -12))

    # Four clearly separated, jointed legs with broad toes and dark claws.
    for side, sx in (("L", 1), ("R", -1)):
        for leg, hip_y, knee_y, knee_z, ankle_y in (
            ("Front", -0.34, -0.36, 0.39, -0.44),
            ("Hind", 0.34, 0.20, 0.37, 0.27),
        ):
            upper_bone = f"{leg.lower()}_upper.{side}"
            lower_bone = f"{leg.lower()}_lower.{side}"
            paw_bone = f"{leg.lower()}_paw.{side}"
            upper_radius = 0.072 if leg == "Front" else 0.080
            lower_radius = 0.043 if leg == "Front" else 0.047
            link(f"{leg}LegUpper_{side}", (sx * 0.19, hip_y, 0.755),
                 (sx * 0.22, knee_y, knee_z), upper_radius, coat, upper_bone)
            link(f"{leg}LegLower_{side}", (sx * 0.22, knee_y, knee_z),
                 (sx * 0.22, ankle_y, 0.14), lower_radius, coat, lower_bone)
            ell(f"{leg}Paw_{side}", (0.084, 0.14, 0.060),
                (sx * 0.22, ankle_y - 0.045, 0.070), shadow, paw_bone)
            for toe in (-1, 0, 1):
                ell(f"{leg}Toe_{side}_{toe}", (0.030, 0.062, 0.038),
                    (sx * 0.22 + toe * 0.046, ankle_y - 0.13, 0.035), coat, paw_bone)
                ell(f"{leg}Claw_{side}_{toe}", (0.014, 0.036, 0.014),
                    (sx * 0.22 + toe * 0.046, ankle_y - 0.174, 0.012), dark, paw_bone)

    # Bushy tail built as three overlapping anatomical segments, each independently rigged.
    link("Tail", (0, 0.38, 0.73), (0, 0.64, 0.56), 0.158, coat, "tail")
    link("TailMid", (0, 0.50, 0.65), (0, 0.79, 0.45), 0.140, coat, "tail_mid")
    link("TailTip", (0, 0.70, 0.51), (0, 0.98, 0.32), 0.108, white, "tail_tip")
    # Avoid overlapping oval tufts: they create visible transverse tail rings.

    # Surface fur is carried by the directional coat shader; avoid detached decorative tufts.

    # Norse leather chest harness, gold edging and rune-like medallion.
    # Curved leather ribbons follow the chest surface; no straight rods through the torso.
    def strap(name, path, width, mat, bone):
        # Closed, volumetric leather ribbon. A zero-thickness strip can lose its
        # joint weights during glTF export, so give it a real 12 mm thickness.
        thickness = 0.012
        verts, faces = [], []
        for x, y, z in path:
            verts.extend([
                (x, y - thickness * 0.5, z - width * 0.5),
                (x, y - thickness * 0.5, z + width * 0.5),
                (x, y + thickness * 0.5, z - width * 0.5),
                (x, y + thickness * 0.5, z + width * 0.5),
            ])
        for i in range(len(path) - 1):
            a = 4 * i
            b = a + 4
            faces.extend([
                (a, a + 1, b + 1, b),
                (a + 2, b + 2, b + 3, a + 3),
                (a, b, b + 2, a + 2),
                (a + 1, a + 3, b + 3, b + 1),
            ])
        faces.extend([(0, 2, 3, 1),
                      tuple(4 * (len(path) - 1) + j for j in (0, 1, 3, 2))])
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(obj)
        for poly in mesh.polygons:
            poly.use_smooth = True
        mesh.materials.append(mat)
        obj["bone"] = bone
        return obj
    P.append(strap("Harness_Chest_Band",
          [(-0.24, -0.520, 0.880), (-0.18, -0.600, 0.830),
           (-0.10, -0.660, 0.770), (0, -0.680, 0.745),
           (0.10, -0.660, 0.770), (0.18, -0.600, 0.830),
           (0.24, -0.520, 0.880)], 0.028, leather, "neck"))
    P.append(strap("Harness_Gold_Edge",
          [(-0.235, -0.530, 0.865), (-0.175, -0.610, 0.815),
           (-0.095, -0.670, 0.755), (0, -0.690, 0.730),
           (0.095, -0.670, 0.755), (0.175, -0.610, 0.815),
           (0.235, -0.530, 0.865)], 0.008, gold, "neck"))
    ell("RuneMedallion", (0.055, 0.024, 0.060), (0, -0.695, 0.745), gold, "neck")
    ell("RuneCore", (0.018, 0.012, 0.030), (0, -0.720, 0.745), dark, "neck")
    for side, sx in (("L", 1), ("R", -1)):
        ell(f"ShoulderClasp_{side}", (0.055, 0.045, 0.055),
            (sx * 0.245, -0.43, 0.85), gold, "neck")

    return P



def fuse_anatomy(parts):
    """Voxel-union the torso and four leg segments into one continuous animal shell."""
    coat = next((mat for obj in parts for mat in obj.data.materials
                 if mat and mat.name == "Silver frost coat"), None)
    if coat is None:
        raise RuntimeError("Silver frost coat material is missing")

    def merge(names, merged_name, region, voxel_size):
        selected_names = set(names)
        selected = [obj for obj in parts if obj.name in selected_names]
        if len(selected) < 2:
            raise RuntimeError(f"Cannot fuse {merged_name}: missing source meshes")
        bpy.ops.object.select_all(action="DESELECT")
        for obj in selected:
            obj.select_set(True)
        active = selected[0]
        bpy.context.view_layer.objects.active = active
        bpy.ops.object.join()
        active.name = merged_name
        active.data.name = merged_name
        active.data.remesh_mode = "VOXEL"
        active.data.remesh_voxel_size = voxel_size
        active.data.remesh_voxel_adaptivity = 0.0
        bpy.ops.object.voxel_remesh()
        if not active.data.vertices:
            raise RuntimeError(f"Voxel union produced an empty mesh: {merged_name}")
        active.data.materials.clear()
        active.data.materials.append(coat)
        for poly in active.data.polygons:
            poly.material_index = 0
            poly.use_smooth = True
        # Recalculate voxel-shell normals before relaxation and export.
        bpy.context.view_layer.objects.active = active
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.normals_make_consistent(inside=False)
        bpy.ops.object.mode_set(mode="OBJECT")
        relax = active.modifiers.new("Anatomical surface relax", "SMOOTH")
        relax.factor = 0.68
        # The continuous torso still shows broad remesh transitions in the six-view render.
        # Apply a longer low-strength relax only to the body shell; preserve skull and tail.
        relax.iterations = 40 if merged_name == "Body" else (30 if merged_name == "Tail" else 12)
        bpy.context.view_layer.objects.active = active
        bpy.ops.object.modifier_apply(modifier=relax.name)
        active["wolf_region"] = region
        active["bone"] = "spine"
        parts[:] = [obj for obj in parts if obj not in selected]
        parts.append(active)

    body_parts = [
        "Body", "Belly", "Neck",
        "FrontLegUpper_L", "FrontLegLower_L", "FrontLegUpper_R", "FrontLegLower_R",
        "HindLegUpper_L", "HindLegLower_L", "HindLegUpper_R", "HindLegLower_R",
        "FrontPaw_L", "FrontPaw_R", "HindPaw_L", "HindPaw_R",
    ]
    body_parts += [
        f"{leg}Toe_{side}_{toe}"
        for leg in ("Front", "Hind")
        for side in ("L", "R")
        for toe in (-1, 0, 1)
    ]
    body_parts += [
        f"{leg}Claw_{side}_{toe}"
        for leg in ("Front", "Hind")
        for side in ("L", "R")
        for toe in (-1, 0, 1)
    ]
    merge(body_parts, "Body", "body_full", 0.0045)
    merge(["Head", "Cheek_L", "Cheek_R", "Muzzle",
           "EarBase_L", "EarBase_R", "EarTip_L", "EarTip_R",
           "EarInner_L", "EarInner_R"],
          "Head", "head", 0.004)
    merge(["Tail", "TailMid", "TailTip"],
          "Tail", "tail_full", 0.0050)
    bpy.ops.object.select_all(action="DESELECT")
    return parts
