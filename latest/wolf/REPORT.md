# Model report: Nordic Wolf

**Validation: PASS** — 49/49 checks passed

| Property | Value |
|---|---|
| Generator | `wolf` v0.4.0 |
| Blender | 4.2.3 LTS |
| Pose | T-pose (verified) |
| Height | 1.1204 m |
| Size (x, y, z) | [0.6074, 2.101, 1.1204] m |
| Mesh parts | 58 |
| Vertices / triangles (GLB) | 167118 / 334004 |
| Materials | Aged Norse gold, Charcoal details, Ear inner, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather |
| Rig | 21 bones, constrained blended per-vertex skinning |
| GLB size | 8489 KB |

## Checks

- ✅ `glb_exists_nonempty` out/nordic-wolf.glb
- ✅ `glb_structure_valid` 58 meshes, 167118 verts, 334004 tris
- ✅ `materials_present` Aged Norse gold, Charcoal details, Ear inner, Glacial blue eyes, Silver frost coat, Slate underfur, Snow highlights, Weathered Norse leather
- ✅ `materials_assigned` 0 primitives without material
- ✅ `size_reasonable` 8693200 bytes
- ✅ `expected_parts_present` 18 parts
- ✅ `geometry_finite` 
- ✅ `bbox_nonzero` size (0.607, 2.101, 1.12) m
- ✅ `scale_usable` height 1.120 m (expected 0.5-3.0)
- ✅ `grounded` min z 0.0050
- ✅ `centered` center x -0.0000, y -0.0363
- ✅ `upright_or_quadruped_profile` height 1.120, depth 2.101 m
- ✅ `no_degenerate_parts` 
- ✅ `wolf_body_long_low` length 2.101, width 0.607, height 1.120 m
- ✅ `wolf_head_ahead_of_body` nose y -1.065, torso y -0.083
- ✅ `wolf_muzzle_ahead_of_head` nose y -1.065, fused skull/muzzle centre y -0.775
- ✅ `wolf_four_paws_present` four paws
- ✅ `wolf_paws_near_ground` FrontPaw_L zmin=0.035, FrontPaw_R zmin=0.035, HindPaw_L zmin=0.035, HindPaw_R zmin=0.035
- ✅ `wolf_front_hind_separation` front centre y -0.485, hind centre y 0.225
- ✅ `wolf_tail_behind_body` tail y 0.475, body y -0.083
- ✅ `wolf_nose_faces_forward` Blender -Y is the forward direction
- ✅ `wolf_adult_head_scale` head width 0.289 m; head height 0.213 m
- ✅ `wolf_muzzle_projection` nose-to-skull projection 0.290 m
- ✅ `wolf_harness_seated_on_chest` leather band and gold edging are present at the front of the chest
- ✅ `wolf_left_right_paw_separation` left and right paws remain on their respective sides
- ✅ `skin_in_glb` 1 skins, 58 skinned primitives
- ✅ `armature_present` 1 armatures
- ✅ `expected_bones` 21 bones
- ✅ `meshes_bound_to_armature` all meshes skinned
- ✅ `wolf_vertex_weights_normalized` all imported vertices sum to 1.0
- ✅ `quadruped_rig_structure` four articulated paw chains present
- ✅ `wolf_tail_chain` three independently articulated tail segments
- ✅ `wolf_deform_front_upper_L` 1229 weighted vertices; movement 0.0632 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_L` 2094 weighted vertices; movement 0.0735 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_L` 18382 weighted vertices; movement 0.0509 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_upper_R` 1229 weighted vertices; movement 0.0632 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_lower_R` 2094 weighted vertices; movement 0.0735 m; torso drift 0.0000 m
- ✅ `wolf_deform_front_paw_R` 18382 weighted vertices; movement 0.0509 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_L` 1550 weighted vertices; movement 0.0647 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_L` 2286 weighted vertices; movement 0.0701 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_L` 18382 weighted vertices; movement 0.0486 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_upper_R` 1550 weighted vertices; movement 0.0647 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_lower_R` 2286 weighted vertices; movement 0.0701 m; torso drift 0.0000 m
- ✅ `wolf_deform_hind_paw_R` 18382 weighted vertices; movement 0.0486 m; torso drift 0.0000 m
- ✅ `wolf_deform_head` 35859 weighted vertices; movement 0.0638 m; torso drift 0.0000 m
- ✅ `wolf_deform_jaw` 5233 weighted vertices; movement 0.0616 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail` 3648 weighted vertices; movement 0.0527 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_mid` 16631 weighted vertices; movement 0.0521 m; torso drift 0.0000 m
- ✅ `wolf_deform_tail_tip` 2211 weighted vertices; movement 0.0481 m; torso drift 0.0000 m
