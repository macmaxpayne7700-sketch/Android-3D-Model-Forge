# Model report: Nordic Wolf

**Validation: PASS** — 47/47 checks passed

| Property | Value |
|---|---|
| Generator | `wolf` v0.5.0 |
| Blender | 4.2.3 LTS |
| Pose | T-pose (verified) |
| Height | 1.097 m |
| Size (x, y, z) | [0.6482, 2.0337, 1.097] m |
| Mesh parts | 19 |
| Vertices / triangles (GLB) | 310582 / 621000 |
| Materials | Aged Norse gold, Charcoal details, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather |
| Rig | 21 bones, constrained blended per-vertex skinning |
| GLB size | 19385 KB |

## Checks

- ✅ `glb_exists_nonempty` out/nordic-wolf.glb
- ✅ `glb_structure_valid` 19 meshes, 310582 verts, 621000 tris
- ✅ `materials_present` Aged Norse gold, Charcoal details, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather
- ✅ `materials_assigned` 0 primitives without material
- ✅ `size_reasonable` 19850148 bytes
- ✅ `expected_parts_present` fused anatomical meshes and all articulated paw/tail joints
- ✅ `geometry_finite` 
- ✅ `bbox_nonzero` size (0.648, 2.034, 1.097) m
- ✅ `scale_usable` height 1.097 m (expected 0.5-3.0)
- ✅ `grounded` min z -0.0000
- ✅ `centered` center x -0.0000, y -0.0699
- ✅ `upright_or_quadruped_profile` height 1.097, depth 2.034 m
- ✅ `no_degenerate_parts` 
- ✅ `wolf_body_long_low` length 2.034, width 0.648, height 1.097 m
- ✅ `wolf_head_ahead_of_body` nose y -1.065, torso y -0.144
- ✅ `wolf_muzzle_ahead_of_head` nose y -1.065, fused skull/muzzle centre y -0.790
- ✅ `wolf_four_paws_present` four fused but independently articulated paws
- ✅ `wolf_tail_behind_body` tail y 0.617, body y -0.144
- ✅ `wolf_nose_faces_forward` Blender -Y is the forward direction
- ✅ `wolf_adult_head_scale` head width 0.322 m; head height 0.320 m
- ✅ `wolf_muzzle_projection` nose-to-skull projection 0.275 m
- ✅ `wolf_harness_seated_on_chest` leather band and gold edging are present at the front of the chest
- ✅ `wolf_left_right_paw_separation` left/right paw chains are present and separately skinned
- ✅ `skin_in_glb` 1 skins, 19 skinned primitives
- ✅ `armature_present` 1 armatures
- ✅ `expected_bones` 21 bones
- ✅ `meshes_bound_to_armature` all meshes skinned
- ✅ `wolf_vertex_weights_normalized` all imported vertices sum to 1.0
- ✅ `quadruped_rig_structure` four articulated paw chains present
- ✅ `wolf_tail_chain` three independently articulated tail segments
- ✅ `wolf_deform_front_upper_L` 14988 weighted vertices; movement 0.0551 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_L` 9462 weighted vertices; movement 0.0393 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_L` 5632 weighted vertices; movement 0.0247 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_upper_R` 14988 weighted vertices; movement 0.0550 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_R` 9462 weighted vertices; movement 0.0393 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_R` 5632 weighted vertices; movement 0.0247 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_L` 12666 weighted vertices; movement 0.0394 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_L` 5652 weighted vertices; movement 0.0471 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_L` 2675 weighted vertices; movement 0.0030 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_R` 12666 weighted vertices; movement 0.0394 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_R` 5652 weighted vertices; movement 0.0471 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_R` 2675 weighted vertices; movement 0.0030 m; torso drift 0.0000 m
- ✅ `wolf_deform_head` 53221 weighted vertices; movement 0.0779 m; torso drift 0.0000 m
- ✅ `wolf_deform_jaw` 5233 weighted vertices; movement 0.0616 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail` 20586 weighted vertices; movement 0.0383 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_mid` 10538 weighted vertices; movement 0.0500 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_tip` 9702 weighted vertices; movement 0.0238 m; torso drift 0.0000 m
