# Model report: Nordic Wolf

**Validation: PASS** — 47/47 checks passed

| Property | Value |
|---|---|
| Generator | `wolf` v0.5.0 |
| Blender | 4.2.3 LTS |
| Pose | T-pose (verified) |
| Height | 1.1091 m |
| Size (x, y, z) | [0.6501, 2.1637, 1.1091] m |
| Mesh parts | 19 |
| Vertices / triangles (GLB) | 348576 / 696988 |
| Materials | Aged Norse gold, Charcoal details, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather |
| Rig | 21 bones, constrained blended per-vertex skinning |
| GLB size | 22379 KB |

## Checks

- ✅ `glb_exists_nonempty` out/nordic-wolf.glb
- ✅ `glb_structure_valid` 19 meshes, 348576 verts, 696988 tris
- ✅ `materials_present` Aged Norse gold, Charcoal details, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather
- ✅ `materials_assigned` 0 primitives without material
- ✅ `size_reasonable` 22916220 bytes
- ✅ `expected_parts_present` fused anatomical meshes and all articulated paw/tail joints
- ✅ `geometry_finite` 
- ✅ `bbox_nonzero` size (0.65, 2.164, 1.109) m
- ✅ `scale_usable` height 1.109 m (expected 0.5-3.0)
- ✅ `grounded` min z 0.0086
- ✅ `centered` center x 0.0000, y -0.0049
- ✅ `upright_or_quadruped_profile` height 1.109, depth 2.164 m
- ✅ `no_degenerate_parts` 
- ✅ `wolf_body_long_low` length 2.164, width 0.650, height 1.109 m
- ✅ `wolf_head_ahead_of_body` nose y -1.065, torso y -0.146
- ✅ `wolf_muzzle_ahead_of_head` nose y -1.065, fused skull/muzzle centre y -0.783
- ✅ `wolf_four_paws_present` four fused but independently articulated paws
- ✅ `wolf_tail_behind_body` tail y 0.653, body y -0.146
- ✅ `wolf_nose_faces_forward` Blender -Y is the forward direction
- ✅ `wolf_adult_head_scale` head width 0.356 m; head height 0.341 m
- ✅ `wolf_muzzle_projection` nose-to-skull projection 0.282 m
- ✅ `wolf_harness_seated_on_chest` leather band and gold edging are present at the front of the chest
- ✅ `wolf_left_right_paw_separation` left/right paw chains are present and separately skinned
- ✅ `skin_in_glb` 1 skins, 19 skinned primitives
- ✅ `armature_present` 1 armatures
- ✅ `expected_bones` 21 bones
- ✅ `meshes_bound_to_armature` all meshes skinned
- ✅ `wolf_vertex_weights_normalized` all imported vertices sum to 1.0
- ✅ `quadruped_rig_structure` four articulated paw chains present
- ✅ `wolf_tail_chain` three independently articulated tail segments
- ✅ `wolf_deform_front_upper_L` 14999 weighted vertices; movement 0.0551 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_L` 9464 weighted vertices; movement 0.0395 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_L` 5665 weighted vertices; movement 0.0246 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_upper_R` 14999 weighted vertices; movement 0.0551 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_R` 9464 weighted vertices; movement 0.0395 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_R` 5665 weighted vertices; movement 0.0246 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_L` 12679 weighted vertices; movement 0.0395 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_L` 5657 weighted vertices; movement 0.0471 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_L` 2669 weighted vertices; movement 0.0030 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_R` 12678 weighted vertices; movement 0.0395 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_R` 5657 weighted vertices; movement 0.0471 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_R` 2669 weighted vertices; movement 0.0030 m; torso drift 0.0000 m
- ✅ `wolf_deform_head` 56153 weighted vertices; movement 0.0748 m; torso drift 0.0000 m
- ✅ `wolf_deform_jaw` 5233 weighted vertices; movement 0.0616 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail` 38754 weighted vertices; movement 0.0371 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_mid` 23404 weighted vertices; movement 0.0593 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_tip` 25578 weighted vertices; movement 0.0426 m; torso drift 0.0000 m
