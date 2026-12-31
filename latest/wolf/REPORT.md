# Model report: Nordic Wolf

**Validation: PASS** — 49/49 checks passed

| Property | Value |
|---|---|
| Generator | `wolf` v0.3.0 |
| Blender | 4.2.3 LTS |
| Pose | T-pose (verified) |
| Height | 1.1667 m |
| Size (x, y, z) | [0.6741, 2.0745, 1.1667] m |
| Mesh parts | 58 |
| Vertices / triangles (GLB) | 174654 / 349084 |
| Materials | Aged Norse gold, Charcoal details, Ear inner, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather |
| Rig | 21 bones, constrained blended per-vertex skinning |
| GLB size | 8901 KB |

## Checks

- ✅ `glb_exists_nonempty` out/nordic-wolf.glb
- ✅ `glb_structure_valid` 58 meshes, 174654 verts, 349084 tris
- ✅ `materials_present` Aged Norse gold, Charcoal details, Ear inner, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather
- ✅ `materials_assigned` 0 primitives without material
- ✅ `size_reasonable` 9115088 bytes
- ✅ `expected_parts_present` 18 parts
- ✅ `geometry_finite` 
- ✅ `bbox_nonzero` size (0.674, 2.075, 1.167) m
- ✅ `scale_usable` height 1.167 m (expected 0.5-3.0)
- ✅ `grounded` min z 0.0030
- ✅ `centered` center x -0.0000, y -0.0305
- ✅ `upright_or_quadruped_profile` height 1.167, depth 2.075 m
- ✅ `no_degenerate_parts` 
- ✅ `wolf_body_long_low` length 2.075, width 0.674, height 1.167 m
- ✅ `wolf_head_ahead_of_body` nose y -1.045, torso y -0.100
- ✅ `wolf_muzzle_ahead_of_head` nose y -1.045, fused skull/muzzle centre y -0.764
- ✅ `wolf_four_paws_present` four paws
- ✅ `wolf_paws_near_ground` FrontPaw_L zmin=0.028, FrontPaw_R zmin=0.028, HindPaw_L zmin=0.028, HindPaw_R zmin=0.028
- ✅ `wolf_front_hind_separation` front centre y -0.485, hind centre y 0.225
- ✅ `wolf_tail_behind_body` tail y 0.475, body y -0.100
- ✅ `wolf_nose_faces_forward` Blender -Y is the forward direction
- ✅ `wolf_adult_head_scale` head width 0.332 m; head height 0.260 m
- ✅ `wolf_muzzle_projection` nose-to-skull projection 0.281 m
- ✅ `wolf_harness_seated_on_chest` leather band and gold edging are present at the front of the chest
- ✅ `wolf_left_right_paw_separation` left and right paws remain on their respective sides
- ✅ `skin_in_glb` 1 skins, 58 skinned primitives
- ✅ `armature_present` 1 armatures
- ✅ `expected_bones` 21 bones
- ✅ `meshes_bound_to_armature` all meshes skinned
- ✅ `wolf_vertex_weights_normalized` all imported vertices sum to 1.0
- ✅ `quadruped_rig_structure` four articulated paw chains present
- ✅ `wolf_tail_chain` three independently articulated tail segments
- ✅ `wolf_deform_front_upper_L` 1740 weighted vertices; movement 0.0656 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_L` 2433 weighted vertices; movement 0.0712 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_L` 18382 weighted vertices; movement 0.0530 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_upper_R` 1740 weighted vertices; movement 0.0656 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_R` 2433 weighted vertices; movement 0.0712 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_R` 18382 weighted vertices; movement 0.0530 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_L` 2017 weighted vertices; movement 0.0649 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_L` 2574 weighted vertices; movement 0.0686 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_L` 18382 weighted vertices; movement 0.0507 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_R` 2017 weighted vertices; movement 0.0649 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_R` 2574 weighted vertices; movement 0.0686 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_R` 18382 weighted vertices; movement 0.0507 m; torso drift 0.0000 m
- ✅ `wolf_deform_head` 36607 weighted vertices; movement 0.0633 m; torso drift 0.0000 m
- ✅ `wolf_deform_jaw` 5233 weighted vertices; movement 0.0590 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail` 3823 weighted vertices; movement 0.0459 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_mid` 16600 weighted vertices; movement 0.0512 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_tip` 2076 weighted vertices; movement 0.0457 m; torso drift 0.0000 m
