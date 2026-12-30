"""Nordic Wolf: procedural quadruped with a silver coat, ice-blue eyes and restrained Norse tack.

Blender Z-up; the wolf faces -Y. Dimensions are kept near a real wolf's proportions:
long low torso, deep chest, four articulated legs, tapered muzzle and bushy tail.
"""
import math
from mathutils import Vector


def bones():
    b = [
        ("root", (0, 0, 0.18), (0, 0, 0.30), None),
        ("pelvis", (0, 0.38, 0.72), (0, 0.16, 0.76), "root"),
        ("spine", (0, 0.16, 0.76), (0, -0.22, 0.80), "pelvis"),
        ("neck", (0, -0.22, 0.80), (0, -0.52, 0.88), "spine"),
        ("head", (0, -0.52, 0.88), (0, -0.78, 0.84), "neck"),
        ("jaw", (0, -0.70, 0.72), (0, -0.88, 0.70), "head"),
        ("tail", (0, 0.38, 0.75), (0, 0.82, 0.48), "pelvis"),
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
    coat = material("Silver frost coat", a.skin or "#C9D4DF", 0.78)
    shadow = material("Slate underfur", "#647789", 0.88)
    white = material("Snow highlights", "#F1F6FA", 0.72)
    dark = material("Charcoal details", "#202B37", 0.48)
    gold = material("Aged Norse gold", "#B88A42", 0.34)
    blue = material("Glacial blue eyes", "#36C9F4", 0.18)
    inner = material("Ear inner", "#596A7C", 0.78)

    P = []

    def ell(name, size, loc, mat=coat, bone="spine", rot=(0, 0, 0)):
        P.append(part(name, "sphere", size, loc, mat, bone, rot=rot, segments=32, subsurf=1))
        return P[-1]

    def link(name, start, end, radius, mat, bone):
        a0, a1 = Vector(start), Vector(end)
        d = a1 - a0
        mid = (a0 + a1) * 0.5
        rot = [math.degrees(v) for v in d.to_track_quat("Z", "Y").to_euler()]
        # The primitive dimensions are full diameters; extend the capsule past both endpoints
        # so adjacent body segments overlap instead of appearing as floating beads.
        return ell(name, (radius * 1.65, radius * 1.65, d.length + radius * 1.4), mid, mat, bone, rot)

    # Long wolf torso and muscular chest/shoulder mass.
    ell("Body", (0.34, 0.67, 0.34), (0, 0.06, 0.73), coat, "spine")
    ell("Ribcage", (0.32, 0.39, 0.37), (0, -0.22, 0.76), white, "spine")
    ell("Hindquarters", (0.33, 0.34, 0.32), (0, 0.37, 0.72), coat, "pelvis")
    ell("Belly", (0.235, 0.48, 0.18), (0, 0.04, 0.51), shadow, "spine")
    ell("Shoulder_Mane", (0.36, 0.32, 0.35), (0, -0.37, 0.77), coat, "neck")

    # Neck slopes forward into a broad, angular wolf head.
    link("Neck", (0, -0.28, 0.80), (0, -0.58, 0.94), 0.235, coat, "neck")
    ell("Head", (0.36, 0.34, 0.27), (0, -0.65, 0.94), coat, "head", (8, 0, 0))
    ell("Cheek_L", (0.10, 0.12, 0.095), (0.13, -0.70, 0.87), white, "head")
    ell("Cheek_R", (0.10, 0.12, 0.095), (-0.13, -0.70, 0.87), white, "head")
    ell("Muzzle", (0.17, 0.205, 0.13), (0, -0.79, 0.87), white, "head", (5, 0, 0))
    # Nose sits directly on the muzzle tip; the jaw overlaps the lower muzzle.
    ell("Nose", (0.070, 0.050, 0.050), (0, -0.900, 0.89), dark, "head")
    ell("Jaw", (0.12, 0.15, 0.055), (0, -0.785, 0.785), shadow, "jaw")

    # Ears are pointed cones, set wide and swept slightly backward.
    for side, sx in (("L", 1), ("R", -1)):
        ell(f"EarBase_{side}", (0.095, 0.085, 0.12), (sx * 0.17, -0.58, 1.075), coat, "head", (sx * -12, 0, sx * -8))
        P.append(part(f"EarTip_{side}", "cone", (0.105, 0.11, 0.19),
                      (sx * 0.155, -0.57, 1.145), coat, "head",
                      rot=(sx * -10, 0, sx * -12), segments=16))
        ell(f"EarInner_{side}", (0.038, 0.026, 0.075), (sx * 0.155, -0.65, 1.095), inner, "head")
        # The skull is only 0.18 m wide (ellipsoid full dimensions), so eyes
        # must sit within its front-side surface rather than outside the head.
        ell(f"EyeSocket_{side}", (0.052, 0.032, 0.043), (sx * 0.125, -0.785, 0.985), dark, "head")
        ell(f"Eye_{side}", (0.028, 0.020, 0.026), (sx * 0.125, -0.802, 0.985), blue, "head")
        ell(f"EyeGlint_{side}", (0.007, 0.005, 0.008), (sx * 0.120, -0.815, 0.996), white, "head")

    # Four clearly separated, jointed legs with broad toes and dark claws.
    for side, sx in (("L", 1), ("R", -1)):
        for leg, hip_y, knee_y, knee_z, ankle_y in (
            ("Front", -0.34, -0.36, 0.39, -0.44),
            ("Hind", 0.34, 0.20, 0.37, 0.27),
        ):
            upper_bone = f"{leg.lower()}_upper.{side}"
            lower_bone = f"{leg.lower()}_lower.{side}"
            paw_bone = f"{leg.lower()}_paw.{side}"
            link(f"{leg}LegUpper_{side}", (sx * 0.20, hip_y, 0.68),
                 (sx * 0.22, knee_y, knee_z), 0.135, coat, upper_bone)
            link(f"{leg}LegLower_{side}", (sx * 0.22, knee_y, knee_z),
                 (sx * 0.22, ankle_y, 0.14), 0.095, coat, lower_bone)
            ell(f"{leg}Paw_{side}", (0.105, 0.17, 0.085),
                (sx * 0.22, ankle_y - 0.045, 0.070), shadow, paw_bone)
            for toe in (-1, 0, 1):
                ell(f"{leg}Toe_{side}_{toe}", (0.035, 0.075, 0.045),
                    (sx * 0.22 + toe * 0.052, ankle_y - 0.14, 0.035), coat, paw_bone)
                ell(f"{leg}Claw_{side}_{toe}", (0.018, 0.045, 0.018),
                    (sx * 0.22 + toe * 0.052, ankle_y - 0.19, 0.012), dark, paw_bone)

    # Bushy, tapered tail with layered fur tufts.
    link("Tail", (0, 0.38, 0.77), (0, 0.72, 0.54), 0.15, coat, "tail")
    link("TailTip", (0, 0.68, 0.56), (0, 0.90, 0.39), 0.105, white, "tail")
    for i in range(3):
        x = (i - 1) * 0.035
        ell(f"TailFur_{i}", (0.055, 0.12, 0.065),
            (x, 0.70 + abs(i - 1) * 0.012, 0.55), coat, "tail")

    # Layered ruff and spine fur gives a sculpted silhouette without particle systems.
    for i in range(7):
        x = (i - 3) * 0.085
        P.append(part(f"Ruff_{i}", "cone", (0.13, 0.13, 0.23),
                      (x, -0.40, 0.59 + (i % 2) * 0.025), white, "neck",
                      rot=(180, 0, x * 35), segments=16))
    for i in range(3):
        x = (i - 1) * 0.12
        ell(f"BackFur_{i}", (0.045, 0.12, 0.025), (x, 0.02, 0.87), white, "spine")

    # Norse leather chest harness, gold edging and rune-like medallion.
    link("Harness_Cross_L", (-0.25, -0.53, 0.80), (0.25, -0.53, 0.80), 0.026, dark, "neck")
    link("Harness_Band_L", (-0.25, -0.52, 0.82), (-0.22, -0.20, 0.76), 0.025, gold, "spine")
    link("Harness_Band_R", (0.25, -0.52, 0.82), (0.22, -0.20, 0.76), 0.025, gold, "spine")
    ell("RuneMedallion", (0.065, 0.030, 0.075), (0, -0.565, 0.79), gold, "neck")
    ell("RuneCore", (0.022, 0.014, 0.038), (0, -0.593, 0.79), dark, "neck")
    for side, sx in (("L", 1), ("R", -1)):
        ell(f"ShoulderClasp_{side}", (0.055, 0.045, 0.055),
            (sx * 0.245, -0.43, 0.85), gold, "neck")

    return P
