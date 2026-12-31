# Model report: Nordic Wolf

**Validation: PASS** — 47/47 checks passed

| Property | Value |
|---|---|
| Generator | `wolf` v0.5.0 |
| Blender | 4.2.3 LTS |
| Pose | T-pose (verified) |
| Height | 1.1191 m |
| Size (x, y, z) | [0.6078, 2.1003, 1.1191] m |
| Mesh parts | 17 |
| Vertices / triangles (GLB) | 175458 / 350760 |
| Materials | Aged Norse gold, Charcoal details, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather |
| Rig | 21 bones, constrained blended per-vertex skinning |
| GLB size | 10874 KB |

## Checks

- ✅ `glb_exists_nonempty` out/nordic-wolf.glb
- ✅ `glb_structure_valid` 17 meshes, 175458 verts, 350760 tris
- ✅ `materials_present` Aged Norse gold, Charcoal details, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather
- ✅ `materials_assigned` 0 primitives without material
- ✅ `size_reasonable` 11134628 bytes
- ✅ `expected_parts_present` fused anatomical meshes and all articulated paw/tail joints
- ✅ `geometry_finite` 
- ✅ `bbox_nonzero` size (0.608, 2.1, 1.119) m
- ✅ `scale_usable` height 1.119 m (expected 0.5-3.0)
- ✅ `grounded` min z 0.0055
- ✅ `centered` center x 0.0000, y -0.0366
- ✅ `upright_or_quadruped_profile` height 1.119, depth 2.100 m
- ✅ `no_degenerate_parts` 
- ✅ `wolf_body_long_low` length 2.100, width 0.608, height 1.119 m
- ✅ `wolf_head_ahead_of_body` nose y -1.065, torso y -0.083
- ✅ `wolf_muzzle_ahead_of_head` nose y -1.065, fused skull/muzzle centre y -0.775
- ✅ `wolf_four_paws_present` four fused but independently articulated paws
- ✅ `wolf_tail_behind_body` tail y 0.642, body y -0.083
- ✅ `wolf_nose_faces_forward` Blender -Y is the forward direction
- ✅ `wolf_adult_head_scale` head width 0.359 m; head height 0.348 m
- ✅ `wolf_muzzle_projection` nose-to-skull projection 0.290 m
- ✅ `wolf_harness_seated_on_chest` leather band and gold edging are present at the front of the chest
- ✅ `wolf_left_right_paw_separation` left/right paw chains are present and separately skinned
- ✅ `skin_in_glb` 1 skins, 17 skinned primitives
- ✅ `armature_present` 1 armatures
- ✅ `expected_bones` 21 bones
- ✅ `meshes_bound_to_armature` all meshes skinned
- ✅ `wolf_vertex_weights_normalized` all imported vertices sum to 1.0
- ✅ `quadruped_rig_structure` four articulated paw chains present
- ✅ `wolf_tail_chain` three independently articulated tail segments
- ✅ `wolf_deform_front_upper_L` 3360 weighted vertices; movement 0.0645 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_L` 3498 weighted vertices; movement 0.0489 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_L` 2916 weighted vertices; movement 0.0243 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_upper_R` 3360 weighted vertices; movement 0.0645 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_R` 3498 weighted vertices; movement 0.0489 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_R` 2916 weighted vertices; movement 0.0243 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_L` 3177 weighted vertices; movement 0.0500 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_L` 2193 weighted vertices; movement 0.0558 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_L` 1302 weighted vertices; movement 0.0043 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_R` 3177 weighted vertices; movement 0.0500 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_R` 2193 weighted vertices; movement 0.0558 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_R` 1302 weighted vertices; movement 0.0043 m; torso drift 0.0000 m
- ✅ `wolf_deform_head` 42947 weighted vertices; movement 0.0737 m; torso drift 0.0000 m
- ✅ `wolf_deform_jaw` 5233 weighted vertices; movement 0.0616 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail` 6286 weighted vertices; movement 0.0395 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_mid` 3576 weighted vertices; movement 0.0537 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_tip` 2724 weighted vertices; movement 0.0519 m; torso drift 0.0000 m
