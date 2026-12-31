# Model report: Nordic Wolf

**Validation: PASS** — 47/47 checks passed

| Property | Value |
|---|---|
| Generator | `wolf` v0.5.0 |
| Blender | 4.2.3 LTS |
| Pose | T-pose (verified) |
| Height | 1.1098 m |
| Size (x, y, z) | [0.81, 2.1312, 1.1098] m |
| Mesh parts | 19 |
| Vertices / triangles (GLB) | 240580 / 481004 |
| Materials | Aged Norse gold, Charcoal details, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather |
| Rig | 21 bones, constrained blended per-vertex skinning |
| GLB size | 15029 KB |

## Checks

- ✅ `glb_exists_nonempty` out/nordic-wolf.glb
- ✅ `glb_structure_valid` 19 meshes, 240580 verts, 481004 tris
- ✅ `materials_present` Aged Norse gold, Charcoal details, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather
- ✅ `materials_assigned` 0 primitives without material
- ✅ `size_reasonable` 15389556 bytes
- ✅ `expected_parts_present` fused anatomical meshes and all articulated paw/tail joints
- ✅ `geometry_finite` 
- ✅ `bbox_nonzero` size (0.81, 2.131, 1.11) m
- ✅ `scale_usable` height 1.110 m (expected 0.5-3.0)
- ✅ `grounded` min z 0.0055
- ✅ `centered` center x -0.0000, y -0.0212
- ✅ `upright_or_quadruped_profile` height 1.110, depth 2.131 m
- ✅ `no_degenerate_parts` 
- ✅ `wolf_body_long_low` length 2.131, width 0.810, height 1.110 m
- ✅ `wolf_head_ahead_of_body` nose y -1.065, torso y -0.100
- ✅ `wolf_muzzle_ahead_of_head` nose y -1.065, fused skull/muzzle centre y -0.775
- ✅ `wolf_four_paws_present` four fused but independently articulated paws
- ✅ `wolf_tail_behind_body` tail y 0.633, body y -0.100
- ✅ `wolf_nose_faces_forward` Blender -Y is the forward direction
- ✅ `wolf_adult_head_scale` head width 0.357 m; head height 0.339 m
- ✅ `wolf_muzzle_projection` nose-to-skull projection 0.290 m
- ✅ `wolf_harness_seated_on_chest` leather band and gold edging are present at the front of the chest
- ✅ `wolf_left_right_paw_separation` left/right paw chains are present and separately skinned
- ✅ `skin_in_glb` 1 skins, 19 skinned primitives
- ✅ `armature_present` 1 armatures
- ✅ `expected_bones` 21 bones
- ✅ `meshes_bound_to_armature` all meshes skinned
- ✅ `wolf_vertex_weights_normalized` all imported vertices sum to 1.0
- ✅ `quadruped_rig_structure` four articulated paw chains present
- ✅ `wolf_tail_chain` three independently articulated tail segments
- ✅ `wolf_deform_front_upper_L` 10411 weighted vertices; movement 0.0705 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_L` 8433 weighted vertices; movement 0.0424 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_L` 4858 weighted vertices; movement 0.0175 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_upper_R` 10411 weighted vertices; movement 0.0705 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_R` 8433 weighted vertices; movement 0.0424 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_R` 4858 weighted vertices; movement 0.0175 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_L` 9488 weighted vertices; movement 0.0531 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_L` 5278 weighted vertices; movement 0.0464 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_L` 2167 weighted vertices; movement 0.0037 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_R` 9488 weighted vertices; movement 0.0531 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_R` 5278 weighted vertices; movement 0.0464 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_R` 2167 weighted vertices; movement 0.0037 m; torso drift 0.0000 m
- ✅ `wolf_deform_head` 47751 weighted vertices; movement 0.0735 m; torso drift 0.0000 m
- ✅ `wolf_deform_jaw` 5233 weighted vertices; movement 0.0616 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail` 12838 weighted vertices; movement 0.0355 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_mid` 7464 weighted vertices; movement 0.0603 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_tip` 7438 weighted vertices; movement 0.0365 m; torso drift 0.0000 m
