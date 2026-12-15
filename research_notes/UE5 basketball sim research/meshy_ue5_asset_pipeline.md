# Meshy to Unreal Engine 5 Asset Pipeline for a Basketball Game (as of 15 December 2026)

Versions this note covers:

- **Meshy.** The current default model is **Meshy 7.5**: the Image to 3D default since November 2026, and what the API alias `latest` points to since early December 2026. **Meshy T3 Preview** (Smart Topology, quads by default) arrived in December 2026. **API v2** became generally available in December 2026, and v1 is deprecated.
- **Unreal Engine.** The latest release is **UE 5.9**, released 10 December 2026. **UE 5.8** came out in June 2026 and was billed by Epic as "the last planned major UE5 release". Epic's online documentation now defaults to 5.9 pages.
- **Labels.** Older behavior is marked "(older)" or given a date.

---

## 1. Meshy's features and export options, and the end-to-end pipeline

### Takeaway
As of December 2026, Meshy covers the whole chain for a character:
- generation: Meshy 7.5 or 7.1 standard meshes, or Smart Topology T2.5 / T3 Preview low-poly
- an optional baked low-poly mesh with a normal map
- PBR textures at 2K, 4K or 8K
- free remesh (quad or triangle, 100–300k faces)
- free auto-rigging, now with **skeleton templates that include `ue5_mannequin`** and an **optional finger-bone flag**
- an animation library, plus Text to Motion and Video to Motion
- export as GLB, FBX, OBJ, USDZ, STL, 3MF or BLEND
- a Pro-only "DCC Bridge" plugin that sends FBX straight into Unreal

The key settings for a basketball game are `pose_mode: t-pose` or `a-pose` at generation, `enable_pbr: true`, `skeleton_template: ue5_mannequin`, `include_fingers: true`, and a `height_meters` value set to each player's real height.

### Cited Findings

**Versions and timeline**
- **Meshy 7.5 (November 2026).** Launched for Image to 3D. With "Add Low-Poly" on, one generation returns a high-poly model *and* a baked low-poly model with UVs and a normal map. It is the default for Image to 3D, and Ultra 4K supports multi-image input. — [Meshy web app changelog](https://docs.meshy.ai/en/webapp/changelog)
- **API, December 2026:**
  - Meshy 7.5 added, and `latest` now resolves to it.
  - `add_low_poly` added.
  - Meshy T3 Preview added, "outputting quads by default".
  - API v2 is GA. API v1 is deprecated: no new features after 15 January 2027, and v1 endpoints that have v2 versions stop working on 15 March 2027.
  - `meshy-7` retires as a generation model on 31 December 2026 but stays available for texturing.
  - Meshy CLI 1.0 released.
  - Rigging accepts Convert and Resize tasks as input.
  - Text to Motion `prime` is restricted in the EU, UK and South Korea.
  - Source: [Meshy API changelog](https://docs.meshy.ai/en/api/changelog)
- **Earlier 2026 releases:**
  - September 2026: Meshy 7.1, with geometry resolutions Standard / Ultra 2K / Ultra 4K.
  - October 2026: Meshy T2.5 became the default Smart Topology model (up to 30,000 faces). Meshy N1 texture model for stylized and low-poly assets. Meshy Edit, which changes one selected part from a text description (works on untextured Meshy 6 and 7 models). Auto Split works on textured models.
  - August 2026: Meshy 7 Texture ("cleaner PBR materials"), and Semantic Segmentation (head, limbs, torso).
  - July 2026: Smart Topology (low-poly with native part segmentation and a polycount control), **8K base color maps**, and "a new multiview diffusion method that removes lighting more cleanly from realistic textures". Text to Motion also launched.
  - Source: [Meshy web app changelog](https://docs.meshy.ai/en/webapp/changelog)

**Image to 3D API parameters (v1 docs)**
- **Models.** `ai_model` takes `latest`/`meshy-7.5`, `meshy-7.1`, `meshy-6`, `meshy-6-lite` or `meshy-7` (deprecated). With `model_type: smart-topology` it takes `meshy-t2`, `meshy-t2.5` or `meshy-t3-preview`. `geometry_resolution` is `standard`, `2k` or `4k`.
- **Topology.** `topology` is `quad` or `triangle`. The default is `quad` for T3 Preview and `triangle` otherwise; T2 and T2.5 produce triangles only.
- **Polycount.** `target_polycount` ranges:
  - remesh: 100–300,000 (default 30,000)
  - `meshy-t2.5`: 100–30,000 (default 15,000)
  - `meshy-t3-preview` quad: 100–15,000 quads (default 7,500)
  - `meshy-t3-preview` triangle: 100–30,000
- **Texturing.** `enable_pbr` adds metallic, roughness and normal maps (not supported with `meshy-n1`). `texture_resolution` is `2k`, `4k` or `8k`; 4K and 8K need the Meshy 7 or Meshy 6 texture model. `remove_lighting` defaults to `true` but "works only with the Meshy 6 texture model".
- **Pose.** `pose_mode` is `a-pose` or `t-pose`; omit it for no pose.
- **Output formats.** `target_formats` takes `glb`, `obj`, `fbx`, `stl`, `usdz` or `3mf`.
- **Low-poly.** `add_low_poly` requires Meshy 7.5. `low_poly_detail` is `high` or `low`. `low_poly_target_formats` takes `glb`, `fbx` or `usdz`.
- **Sizing.** `auto_size` and `origin_at` (`bottom` or `center`) are available.
- **Texture outputs.** `texture_urls` always includes `base_color`. Metallic, normal and roughness appear when PBR is enabled. Emission appears only with the Meshy 6 texture model plus PBR at 2K or 4K.
- **Deprecations.** `symmetry_mode` now has no effect, and `is_a_t_pose` is replaced by `pose_mode`.
- Source: [Meshy Image to 3D API](https://docs.meshy.ai/en/api/image-to-3d)

**Remesh API**
- `topology`: `quad` (quad-dominant) or `triangle` (decimated); default `triangle`.
- `target_polycount`: 100–300,000, default 30,000. Meshy notes the result may differ from the target.
- `decimation_mode`: 1–4 (ultra, high, medium, low). Overrides `target_polycount`.
- `target_formats`: `glb`, `fbx`, `obj`, `usdz`, `blend`, `stl`, `3mf`.
- The resize parameters (`resize_height`, `resize_longest_side`, `auto_size`, `origin_at`) are in **meters** and are now deprecated in favor of the separate Resize API.
- Input formats: GLB, glTF, OBJ, FBX or STL. FBX must be binary 7.1 or newer.
- `texture_urls` returns `base_color` plus optional `metallic`, `roughness`, `normal`, `emission` and `metallic_roughness`.
- Source: [Meshy Remesh API](https://docs.meshy.ai/en/api/remesh)

**Rigging API**
- **Input requirements:**
  - A textured humanoid or quadruped, supplied as GLB only.
  - "The character's face must point toward the +Z axis."
  - At most **380,000 triangles**. Above that, remesh to 300k or fewer, or 150k or fewer with `topology: quad`.
- **Parameters:**
  - `animation_type` is `biped` or `quadruped`.
  - `height_meters` defaults to **1.7** for bipeds.
  - `skeleton_template` (biped only) takes `meshyrig`, `mixamo`, **`ue5_mannequin`**, `max_biped`, `unity_humanoid`, `maya_human_ik`, `blender_rigify_basic_human`, `cc5_hd_neutral_base` or `daz_genesis9`.
  - `include_fingers` defaults to `false`. With `meshyrig`, finger bones use Mixamo names such as `LeftHandThumb1`. "Hands modeled as one shape, like mittens, may get fewer finger bones."
- **Skeleton and units.**
  - The default `meshyrig` skeleton has **24 bones**, and its files are in **centimeters**.
  - "Any non-`meshyrig` skeleton, or `include_fingers: true`, produces files in meters."
- **T3 quad meshes.** They can be rigged as bipeds "only with `skeleton_template` omitted or set to `meshyrig`".
- **Outputs.** `rigged_character_fbx_url` and `rigged_character_glb_url`. Basic walking and running clips, each as a skinned GLB, a skinned FBX and an armature-only GLB.
- Source: [Meshy Rigging API](https://docs.meshy.ai/en/api/rigging-and-animation)
- **Rigging changes, November–December 2026:**
  - `skeleton_template` and `include_fingers` were added in November 2026. The default is `mixamo` in API v2 and `meshyrig` in v1.
  - A Rigging Check API was added.
  - In December the pose check moved into the rigging task itself.
  - Source: [Meshy API changelog](https://docs.meshy.ai/en/api/changelog)
- **Web app rigging:**
  - Uploads can be FBX, OBJ, STL, glTF or GLB, up to 100 MB. Textures are not required.
  - Best results come from a T-pose or A-pose "with clear gaps between the limbs and body". Models over **300,000 faces** must be remeshed first.
  - Height is set in meters.
  - Humanoid markers go on the chin, shoulders, elbows, wrists, groin, knees and ankles. Symmetry is on by default.
  - Download as FBX or GLB. Download Settings has a skeleton template choice, with **Mixamo as the default**.
  - Meshy "cannot rig facial expressions or tail physics".
  - Source: [Meshy web app rigging guide](https://docs.meshy.ai/en/webapp/guides/3d-model/rigging)
- **Meshy's auto-rig tutorial:**
  - Position the model centered at the origin, facing forward, with feet at ground level (Y = 0).
  - Animations export as FBX, GLB or USDZ via "Download → Animation → All Added → Single File".
  - "T-pose works best for rigging; A-pose gives more natural shoulder skinning." Pose is set before generation and locked afterward. Custom Pose Control requires Pro or above.
  - Source: [Meshy auto-rigging tutorial](https://www.meshy.ai/tutorials/character-auto-rigging-workflow)

**Animation**
- **Text to Motion API (August 2026).** `prime` costs 10 credits and outputs FBX; `swift` costs 3 credits and outputs BVH; clips are 2–10 seconds.
- **Library requests.** `action_ids` allows up to 10 library clips per request (September 2026). There is an Animation Library endpoint.
- **Video to Motion API (December 2026).** 5 credits per second of video.
- **USDZ** files switched to meters in October 2026.
- Source for the above: [Meshy API changelog](https://docs.meshy.ai/en/api/changelog)
- **Library catalog.** Available as JSON at `GET /openapi/v1/animations/library` (v2: `/openapi/v2/animations/library`). Example IDs: 0 Idle, 1 Walking_Woman, 5 BackLeft_run. Up to 10 `action_id`s can be combined, with each one charged. — [Meshy Animation Library reference](https://docs.meshy.ai/en/api/animation-library)

**Credits (web app)**
- Remesh: **0** credits. Rigging: **0**. Animate: 0 per clip within the free set.
- Image to 3D: 20 credits (25 at Ultra). Texture: 10 (15 at 8K). Add Low-Poly: 10. Smart Topology: 15.
- Free plan: 100 credits per month.
- Source: [Meshy pricing docs](https://docs.meshy.ai/en/webapp/pricing)

**Unreal bridge**
- **Requirements and setup.** Pro plan or higher. In Unreal, open **Window > Meshy Bridge**; it must be restarted every editor session. It uses **port 5327**.
- **What it imports.** Meshy sends the model as **FBX**. The plugin imports it into `Content/MeshyImports` and places it at the origin.
- **Limitations.** Smart Rig results and Ultra 4K models can't be sent.
- **Troubleshooting.** Port conflicts, or the browser blocking local network access.
- **Other plugins.** The docs navigation also lists Blender, Maya, Unity, Godot, 3ds Max, Roblox, Omniverse, ZBrush, Cascadeur, OrcaSlicer, Fusion 360 and "Meshy DCC Core".
- Source: [Meshy Bridge to Unreal docs](https://docs.meshy.ai/en/webapp/plugins/unreal/bridge-to-unreal)
- **Blurry textures after import.** Fix with the console command `r.Streaming.FullyLoadUsedTextures 1`. — [Meshy Unreal troubleshooting](https://docs.meshy.ai/en/webapp/plugins/unreal/troubleshooting)
- **Supported UE versions conflict across Meshy pages:**
  - "Requires Pro plan, UE5.1+" — [Meshy UE use-case page](https://www.meshy.ai/use-cases/free-game-assets/unreal-engine)
  - UE 5.4–5.9 — [Meshy integrations (ph)](https://www.meshy.ai/ph/integrations/unreal-engine)
  - UE 5.4–5.8 — [Meshy integrations (cs)](https://www.meshy.ai/cs/integrations/unreal-engine)
  - A help article says the plugin supports UE 5.6, and describes a known failure where the download sticks at 0%. — [Meshy help](https://help.meshy.ai/en/articles/11936631-my-model-failed-to-import-in-unreal-engine-with-meshy-bridge-plugin)
- **Manual import.** A GLB can be imported through the Content Browser; Unreal detects it as glTF. — [Meshy help: integrating assets](https://help.meshy.ai/en/articles/11973241-integrating-meshy-assets-into-unity-unreal-engine)

### Inferences

#### Recommended end-to-end pipeline (synthesis across all sections; settings marked "verify" were not confirmed in sources)

**1. Generate the players**
- Use Image to 3D on Meshy 7.5 or 7.1 with a clean full-body reference image: front-facing, with fingers visibly separated and spread.
- Set `pose_mode: a-pose`. UE5 Manny/Quinn use an A-pose reference, and A-pose gives better shoulder skinning. Use `t-pose` only if the A-pose output fuses the arms to the torso.
- Set `enable_pbr: true` and `texture_resolution: 4k`. Downsample in UE later.
- On Meshy 7.5, turn on `add_low_poly: true` with `low_poly_detail: high` to get a game-ready low-poly mesh plus a baked normal map.
- Alternatively, generate a Smart Topology T2.5 mesh at about 20–30k faces.
- Don't use T3 Preview quads for players that must use the UE5 Mannequin skeleton: T3 quad meshes can only be rigged with `meshyrig`.

**2. Clean up in a DCC (Blender recommended)**
- Merge by distance and recalculate normals.
- Check that the hands have five distinct fingers (see Section 2).
- Separate the jersey, shorts and shoes if they will be swapped (Auto Split or Semantic Segmentation can help).
- Fix delighting (lighting baked into textures).
- Re-export as GLB facing +Z, as the rigging API requires.

**3. Rig in Meshy**
- Set `skeleton_template: ue5_mannequin`, `include_fingers: true`, and `height_meters` to the player's listed height (for example 2.11 for a center, 1.85 for a guard).
- Output is in meters, so check the scale on import.
- Download the FBX.

**4. Import into UE 5.8 or 5.9 as a skeletal mesh**
- Either assign the existing SK_Mannequin skeleton (only if the bone hierarchy matches exactly), or import with a new skeleton and retarget with IK Rig/Retargeter. The second route is the safer default (Section 4).
- After import, check that the bounds match the player's height in cm (1 UU = 1 cm). If the mesh comes in at 1/100 scale, re-import with Import Uniform Scale = 100 (verify on your Interchange version).

**5. Fix the skin weights**
- Use the UE Skeletal Mesh Editing Tools (Bind Skin / Edit Weights), or Blender, to fix the armpits, fingers and jersey hem.

**6. Retarget the shared basketball animation set**
- Retarget from Manny to each player, or to height-class proxies, with the IK Retargeter op stack.
- Use Pin Bones or a ball IK bone for ball contact.
- Finish ball contact at runtime with Control Rig / IK.

**7. Materials**
- One master material per character, with material instances per team.
- Jersey number and name via texture parameters, decals or render targets.

**8. Optimize**
- Build LODs with the Skeletal Mesh Reduction plugin and remove finger bones at far LODs.
- Use non-Nanite skeletal meshes for the players.
- Use Leader Pose or merged meshes for modular parts.

**9. Props**
- Build the court, hoop and ball to regulation size in cm.
- The arena can be Meshy-generated static meshes (Nanite on).
- The crowd uses instanced or low-cost techniques.

#### Other inferences
- The `ue5_mannequin` template is the most direct way to get a Manny-named skeleton out of Meshy. However, no source confirms that Meshy's version includes Manny's IK bones (`ik_hand_root`, `ik_hand_gun`, `ik_foot_*`), twist bones, or the full set of 5 finger chains of 3 bones each (15 per hand). Treat it as "Mannequin-named" rather than "drop-in identical" until you have inspected the FBX.
- Because Meshy's `include_fingers` and non-default templates output meters while `meshyrig` outputs centimeters, mixing rigs from both paths is a likely source of 100× scale errors in UE.

### Gaps
- No primary source lists the exact bone names or count of Meshy's `ue5_mannequin` template, or whether it includes IK and twist bones. Inspect a test export.
- No source confirms Meshy FBX up-axis or forward-axis conventions, or how Unreal's Interchange importer treats Meshy's meter-unit FBX files.
- The size of Meshy's animation library and whether it has basketball-specific clips (dribble, shot, layup) could not be confirmed. The JSON catalog needs to be queried directly.
- No `.blend` export is documented for Image to 3D. BLEND appears only in the Remesh and Auto Split `target_formats`.
- The installation steps and supported UE range for the Meshy Unreal plugin are inconsistent across Meshy's own pages, and no plugin changelog was found.

---

## 2. Quality issues to expect with Meshy characters for animation

### Takeaway
Most of the problems are known and are acknowledged by Meshy itself:
- poses that fuse the limbs or collapse the shoulders and hips
- asymmetry that breaks one side of the rig
- fused parts moving as one block
- loose clothing stretching with the bones, since there is no cloth simulation
- lighting baked into the textures
- "mitten" hands that get fewer finger bones

For ball handling, the reliable fix is to get five separated fingers into the mesh before rigging: regenerate from a better reference, or replace the hands with modeled or kitbashed hands. Auto-riggers cannot repair fused finger geometry.

### Cited Findings

**Meshy's own list of pitfalls**
- Collapsed shoulders or hips usually trace back to the generation pose, so "regenerate rather than repair".
- Asymmetric geometry can break one side of a humanoid rig.
- Fused parts, such as a cape touching the spine, "can move as one block".
- Models that float above or sink below the ground produce offset animation.
- There is "no cloth physics. Loose clothing deforms with its bones and may stretch."
- Hero characters may still need manual weight cleanup.
- Source: [Meshy auto-rigging tutorial](https://www.meshy.ai/tutorials/character-auto-rigging-workflow)

**Pose, proportions and finger bones**
- Poor proportions, and poses far from T or A, cause bad bone placement or limb deformation. Every rigging marker must sit on the body. — [Meshy web app rigging guide](https://docs.meshy.ai/en/webapp/guides/3d-model/rigging)
- Hands modeled as one shape (mittens or stylized hands) "may get fewer finger bones". — [Meshy Rigging API](https://docs.meshy.ai/en/api/rigging-and-animation)

**Symmetry, lighting and segmentation**
- **Symmetry.** `symmetry_mode` was deprecated in May 2026 and no longer affects output. — [Meshy API changelog](https://docs.meshy.ai/en/api/changelog)
- **Baked lighting.** `remove_lighting` exists (default true) but works only with the Meshy 6 texture model. — [Meshy Image to 3D API](https://docs.meshy.ai/en/api/image-to-3d)
- **Lighting and PBR improvements.** July 2026 added a multiview diffusion method that removes lighting "more cleanly from realistic textures", and the Meshy 7 Texture model (August 2026) produces "cleaner PBR materials". — [Meshy web app changelog](https://docs.meshy.ai/en/webapp/changelog)
- **Splitting parts.** Semantic Segmentation (August 2026) splits along head, limbs and torso. Auto Split accepts directions such as named parts (September 2026) and keeps textures (October 2026). Meshy Edit edits a selected part from a prompt, on untextured Meshy 6 and 7 models only. — [Meshy web app changelog](https://docs.meshy.ai/en/webapp/changelog)

**Hands and fused fingers (general AI-3D guidance, not Meshy-specific)**
- Auto-rigging "cannot fully fix unclear anatomy, hidden joints, fused geometry". Fix hands before rigging if they'll be seen up close; for far-camera characters the hand shape can be simplified. — [Tripo: How to rig an AI-generated character](https://www.tripo3d.ai/blog/how-to-rig-an-ai-generated-character) (competitor blog; general advice)
- Artists report regenerating with an adjusted prompt or reference when the hands are "fundamentally broken (fused, wrong count)", or replacing the AI hands with hand-modeled or kitbashed hands. — [Tripo: hands and feet anatomy errors](https://www.tripo3d.ai/blog/explore/ai-3d-model-generator-and-hands-feet-anatomy-common-errors) (competitor blog)
- Mixamo users also report the auto-rigger "messing up hands, not including all fingers". — [Adobe community thread](https://community.adobe.com/questions-696/mixamo-auto-rig-messing-up-hands-not-including-all-fingers-589141)

### Inferences

**Hands for ball handling.** Treat hands as a separate sub-asset:
1. Generate the reference image with open, spread fingers (a "starfish" hand) in an A or T pose.
2. If the fingers are still fused, cut the hands off in Blender and attach a clean, game-ready hand mesh. This can be one stock hand reused across all players and re-tinted for skin tone, with finger topology of three edge loops per knuckle.
3. Re-export, then rig with `include_fingers: true`.

One shared hand mesh also guarantees that finger bone lengths match the shared animation set, which keeps ball-contact poses consistent.

**Mitten hands are a fallback.** If you accept mitten-like hands (fewer finger bones), ball-handling animations will show the ball floating against a paddle-shaped hand. That is acceptable only at broadcast-camera distance.

**Jerseys.** A Meshy character comes out as a single fused mesh with the jersey "painted on". A jersey that should swing needs a separate jersey mesh: split it out, or remodel it with a shrinkwrap offset, then add Chaos Cloth (Section 5). Fused jersey hems will otherwise stretch with the hip bones.

**Pose choice.** Use the A-pose for UE5 Manny compatibility. Switch to the T-pose only if the arms touch the torso in A-pose output. Fix any T/A mismatch in the IK Retargeter (Auto Align or the Copy Base Pose op; see Section 4).

**Topology at joints.** Meshy's decimated triangle remesh doesn't produce edge loops at the elbows and knees. For hero quality, use `topology: quad` remesh, or retopologize the joints by hand. For on-court distance, triangle meshes at about 30k faces with good weights are usually acceptable. This is a quality judgement, not sourced.

### Gaps
- I found no Meshy-specific documentation or community guide on fixing fused fingers, and no quantified failure rate for hands.
- I could not confirm whether Meshy Edit can reliably separate fingers ("separate fingers" as a part-edit prompt); this needs testing.
- No source describes how Meshy handles the topology density at joints in remesh output.

---

## 3. Rigging options when Meshy's auto-rig is insufficient, and getting a Mannequin-compatible skeleton with fingers

### Takeaway
The best path is to rig with Meshy's own `ue5_mannequin` template with `include_fingers: true`, which has been available since November 2026, then fix the weights in UE's Skeletal Mesh Editing Tools or in Blender.

The fallbacks are:
- **AccuRIG:** exports in A-pose for UE5, but users report bone-name and hierarchy mismatches.
- **Mixamo:** free, but users reported reliability problems in 2025, and its official Blender add-on is unmaintained.
- **Blender rigs:** Rigify or Auto-Rig Pro, or "Unreal Rigging Pro"-type add-ons that build the UE5 hierarchy directly.
- **UE's own tools:** the Skeletal Mesh Editing Tools can convert a static mesh to a skeletal mesh, create bones, bind skin and paint weights. Joint locking was added in 5.8, and quads are kept in 5.9.

UE has no one-click auto-rigger for arbitrary meshes in 5.9, as far as the sources show.

### Cited Findings

**Meshy's own templates**
- Meshy's templates include `ue5_mannequin`, `mixamo`, `unity_humanoid`, `blender_rigify_basic_human`, `cc5_hd_neutral_base`, `daz_genesis9` and others. `include_fingers` adds finger bones at no extra credit cost. — [Meshy Rigging API](https://docs.meshy.ai/en/api/rigging-and-animation)

**UE's built-in skeletal editing**
- To use it: enable the **Skeletal Mesh Editing Tools** plugin, then restart the editor.
- Any static mesh can be turned into a skeletal mesh with right-click > **Convert to Skeletal Mesh**.
- The **Bind Skin** tool sets baseline weights, including for bones added later. **Edit Weights** in Skin mode opens the painting tools.
- Weights are auto-normalized to 1.
- Source: [UE Skeleton Editing docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/skeleton-editing-in-unreal-engine)
- UE 5.8 release notes list "joint locking support during skinning workflows" and other quality-of-life improvements to the Skeletal Editor. — [UE 5.8 release notes](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-8-release-notes) (as summarized by search; the page now serves 5.9 content)
- UE 5.9: with **Retain Polygons** enabled on import, quads stay intact on skeletal meshes. You can select and paint quads in the Skeletal Mesh Editor, and they export back to FBX. — [UE 5.9 release forum post](https://forums.unrealengine.com/t/unreal-engine-5-9-released/2880274)

**AI-assisted tools in UE 5.9 (both Experimental)**
- **GaiA plugin:** AI-assisted animation generation in Sequencer, with NVIDIA Kimodo as the pose generator. — [UE 5.9 release forum post](https://forums.unrealengine.com/t/unreal-engine-5-9-released/2880274)
- **Unreal Canvas:** generates 3D meshes from prompts. — [UE 5.9 release forum post](https://forums.unrealengine.com/t/unreal-engine-5-9-released/2880274)

**UE5 Mannequin IK bones**
- The skeleton has an IK hand root and an IK gun bone; the left and right hand IK bones are children of the gun bone. There is also an IK foot root. `ik_hand_gun` is constrained to the right hand. — [UE forum: mannequin IK bones](https://forums.unrealengine.com/t/explanation-of-the-mannequin-ik-bones/45166) (community)
- In UE4-to-UE5 retargeting, `ik_hand_gun` gets snapped to the hand bone. — [UE forum](https://forums.unrealengine.com/t/how-can-i-retarget-ik-bones-in-ue4-skeleton-to-ue5-skeleton/2498817)
- Epic has no official page documenting the skeleton structure. — [UE forum docs complaint](https://forums.unrealengine.com/t/epic-rant-about-the-state-of-the-unreal-engine-documentation-about-animation/564939)
- The UE5 Mannequin has 5 fingers per hand, so extra fingers can't map. For bad hand deformation, adjust the finger guides and touch up the weights. — [Unreal Rigging Pro docs](https://superhivemarket.com/products/rig-to-unreal-engine/docs) (third-party Blender add-on)

**AccuRIG (ActorCore)**
- Community tutorials cover AccuRIG to UE 5.5 export and retargeting — [UE forum tutorial (5.5)](https://forums.unrealengine.com/t/community-tutorial-how-to-export-a-character-from-accurig-to-unreal-engine-5-5/2379573) — and UE 5.6. The 5.6 tutorial says "Make sure you use the A-Pose to export the character." — [J.S. Abbott tutorial (5.6)](https://jsabbott.artstation.com/blog/v32az/tutorial-importing-a-character-from-accurig-into-unreal-engine-5-6-and-retargeting-animation)
- Reallusion feedback-tracker reports describe exports whose bone names and hierarchy "are in a mismatch with standard ue skeleton". — [Reallusion tracker](https://www.reallusion.com/FeedBackTracker/Issue/Wrong-bone-names-and-hierachy-mismatch-from-AccuRig-on-exporting-to-Unreal)
- A user reported that AccuRIG's Unreal export produced a UE4-style skeleton. — [Reallusion forum](https://forum.reallusion.com/PrintTopic546685.aspx) (user report; version unclear)

**Mixamo**
- Mixamo is free with an Adobe ID. The auto-rigger "only works for humanoid characters". — [Adobe Mixamo FAQ](https://helpx.adobe.com/ca/creative-cloud/faq/mixamo-faq.html)
- Users reported broken auto-rigging from June to December 2025. — [Adobe community](https://community.adobe.com/questions-696/mixamo-is-not-end-of-life-it-s-broken-and-fixable-589870); [Adobe community](https://community.adobe.com/questions-696/mixamo-auto-rigging-not-working-1614892)
- A third-party "Mixamo Rig" Blender add-on describes itself as an upgrade to the official add-on "because it is no longer supported". Its latest version is dated April 2026. — [Blender Extensions: Mixamo Rig](https://extensions.blender.org/add-ons/mixamo-rig/)

### Inferences

**Recommended order of preference**
1. Meshy `ue5_mannequin` with fingers.
2. A Blender UE5-hierarchy rig (an Unreal Rigging Pro-style add-on, or Auto-Rig Pro's UE export) on Meshy's mesh. Use this when you need exact Manny bone names, including the IK and twist bones.
3. AccuRIG, followed by IK Retargeter. It produces fingers, but plan on a bone-mapping step.
4. Mixamo, followed by IK Retargeter. It is free and produces fingers (`mixamorig:` prefix), but is unreliable.
5. UE's Skeletal Editor, for weight fixes and adding helper bones: a ball or prop bone, or an IK bone.

**Add a ball bone.** Whatever rig is used, add a dedicated "ball" prop bone. For example, mirror Manny's `ik_hand_gun` as `ik_ball` under `ik_hand_root`, or add a socket on `hand_r` and `hand_l`. This gives the retargeter (Pin Bones op) and the runtime IK a stable target for ball-in-hand poses.

**Shared skeleton or not.** If every player uses the same Meshy `ue5_mannequin` output, they could in principle share one Skeleton asset with differing reference poses. Even so, using IK Retargeter from a single Manny source is more robust to Meshy's per-character bone placement differences.

### Gaps
- No source documents Rigify or Auto-Rig Pro behavior specifically for Meshy meshes in 2026. Auto-Rig Pro's current UE5 export options were not checked.
- I found no source confirming a fully automatic "auto-rig any mesh" feature inside UE 5.8 or 5.9. The editing tools are manual or semi-automatic (Bind Skin).
- The AccuRIG version current as of December 2026, and whether it now exports native UE5 Manny names, were not confirmed.
- No official Epic list of UE5 Manny bone names was found.

---

## 4. Retargeting in UE5: IK Rig, IK Retargeter, the op stack, different heights, ball-hand contact and runtime retargeting

### Takeaway
Since UE 5.6 the IK Retargeter is an **op stack**. In the 5.8 docs:
- The default ops are Pelvis Motion (formerly "Root Phase"), FK Chains, Root Motion, Remap Curves and Run IK Rig.
- Optional ops include Scale Source, Stretch Chains, Pole Vector Alignment, Pin Bones, Copy Base Pose, Additive Pose, Filter Bones and Retarget Pose. IK sub-ops include Stride Warp, Floor Constraint, Speed Plant and Blend to Source.

UE 5.7 added a stretch-limb solver, the "Copy Local" FK mode, and per-op profiling and LOD thresholds. The 5.9 docs replace Retarget Profiles with **Override Sets**. Runtime retargeting uses the **Retarget Pose From Mesh** node.

To keep tall centers and small guards in contact with the ball, combine three things:
- Scale Source, Pelvis Motion scaling and Stretch Chains
- Pin Bones for a ball or IK bone
- runtime hand IK

For hands, there are also the Experimental "Spatially Aware Retarget Ops": Body Intersect Goals and Relative IK, which uses hands as contact bodies.

### Cited Findings

**The 5.8 op stack**
- **Default ops** (Add Default Ops): Pelvis Motion, FK Chains, Root Motion, Remap Curves, Run IK Rig.
- **Rename.** Pelvis Motion was "formerly known as Root Phase".
- **Ops that are not defaults:**
  - **Retarget Pose:** must be first in the stack.
  - **Additive Pose:** has an Alpha control.
  - **Pin Bones:** "locks one bone to another, such as `ik_hand_weapon` to `hand_r`". Pairs well with Scale Source.
  - **Filter Bones:** One Euro filter.
  - **Scale Source:** placed near the top; can be used only once.
  - **Stretch Chains:** Match Source Length, Scale Chain Length.
  - **Pole Vector Alignment.**
  - **Copy Base Pose:** for T-pose versus A-pose.
- **Settings for different proportions:**
  - Pelvis Motion: Scale Horizontal and Scale Vertical, and Affect IK Horizontal/Vertical.
  - Floor Constraint.
  - Stride Warp: Warp Forwards, Sideways Offset, Warp Splay.
  - Blend to Source.
  - Offset Goals and Scale Goals.
  - Speed Plant IK Goals.
- **Fingers.** Use **One to One** rotation mode for finger chains.
- **Experimental (Spatially Aware Retarget Ops plugin):** Body Intersect Goals, with hands set as Intersect Goals, and Relative IK Retarget, whose example uses the hands as the contact bodies.
- Source: [UE 5.8 Retargeting Operation Stack docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/retargeting-operation-stack-in-unreal-engine-5-8)

**Earlier changes and API**
- **UE 5.7 additions:** the stretch limb solver in IK Rig "for performant runtime retargets"; FK rotation mode "Copy Local" for faster per-chain transfer; performance profiling on the retarget stack; and a LOD threshold per retarget operator. — [UE 5.7 release notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-7-release-notes) (via search summary)
- **Python API.** The old `op_stack` property is "the pre 5.6 stack of UObject based solvers. Use RetargetOps instead". — [UE Python API: IKRetargeter](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/IKRetargeter)

**Workflow (5.9 docs)**
- **Chains.** "Auto Create Retarget Chains" in the IK Rig Editor; chain names are fuzzy-matched. Set the pelvis with **Set Pelvis**.
- **Retarget pose.** Edit it in Edit Retarget Pose mode, or import it from an Animation Sequence or Pose Asset. **Auto Align** works by direction, local or global axes, or mesh direction. **Snap Character to Ground** adjusts height.
- **Batch export.** **Export Selected Animations**, with prefix, suffix and renaming options.
- **Runtime.** The **Retarget Pose From Mesh** AnimNode (or its UAF equivalent), with Override Sets chosen at runtime. Override Sets **replace Retarget Profiles** and can turn ops on or off per state (for example "holding a weapon"). Variables and anim curves can drive them.
- **Previewing proportions.** Swap preview meshes; Target Mesh Scale.
- **IK goals.** Optional; used for stabilization, Speed Planting, Stride Warping and Blend to Source.
- Source: [UE IK Rig Animation Retargeting docs (5.9)](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine)

### Inferences

**Setup steps for the basketball game**
1. Create **IK_Mannequin**: the source, using Epic's shipped IK Rig for Manny.
2. Create one IK Rig per Meshy player, or one per height class.
   - Run Auto Create Retarget Chains.
   - Set Pelvis.
   - Make sure the finger chains are named so they match Manny's: thumb, index, middle, ring, pinky.
   - Add IK goals on the hands and feet.
3. In the IK Retargeter:
   - Run Add Default Ops, then add **Scale Source** at the top if the player is a different size and the animations should keep absolute world-space ball positions.
   - Use Auto Align to fix A-pose versus T-pose, or add Copy Base Pose.
   - Set finger chains to One to One.
   - Use **Pin Bones** to keep a prop or ball IK bone glued to `hand_r`.
4. Choose between offline and runtime retargeting:
   - **Offline.** Bake per-height-class animation sets with Export Selected Animations: for example "guard 1.85 m", "wing 2.01 m" and "big 2.13 m" proxies. This gives the lowest runtime cost, which is good for 10 players at 60 fps.
   - **Runtime.** Drive each player from a hidden Manny with Retarget Pose From Mesh. This needs one extra skeletal evaluation per player. Use the 5.7 stretch limb solver and the per-op LOD thresholds to cut cost on distant players.

**Ball-hand contact after retargeting.** Retargeting can't guarantee contact, because arm length differs between players. Keep the ball as a physics or kinematic object driven by gameplay, not by the hand bone. Then:
- Run hand IK in post-process, using Control Rig or a Two Bone IK in the anim blueprint, toward ball-surface targets (palm offset plus ball radius) during dribble and gather phases.
- Alternatively, during "possession" states, attach the ball to a socket on the dominant hand, and release it to physics on dribble or shot events.
- The Experimental Relative IK and Body Intersect ops are designed for this kind of contact, but they are Experimental. Use them for offline baking only until they are proven stable.

**Root motion.** Pelvis Motion scaling plus Stride Warp keeps a tall center's stride from "ice-skating" against the root motion authored for Manny. Gameplay that depends on exact ball handoff timing should still use runtime IK.

### Gaps
- I couldn't confirm whether "Add Default Ops" in 5.9 matches the 5.8 list exactly. One search snippet gave an older order: "Pelvis Motion, FK Chains, IK Chains, IK Solve and Root Motion".
- No source quantifies the runtime cost of Retarget Pose From Mesh per character in 5.8 or 5.9.
- I couldn't find whether Epic ships an "auto-retarget" (auto-generated retargeter) path in 5.9 that handles non-Epic skeletons with fingers. The 5.9 doc mentions using "an existing retargeter rather than an auto-generated one" for batch retargeting, which implies auto-generated retargeters exist, but they aren't detailed.

---

## 5. Materials and customization: PBR, baked lighting, team colors, numbers and names, skin tones, swaps, modular assembly and cloth

### Takeaway
Meshy provides base color, metallic, roughness and normal maps (plus emission in some modes) at up to 8K. The bridge imports models "with materials pre-connected".

For team customization, a master material with instance parameters is the standard UE approach. For modular players, the UE 5.9 docs compare three methods: **Leader Pose** (cheap on the game thread, expensive on the render thread), **Copy Pose From Mesh** (expensive on both), and **Skeletal Mesh Merge** (lowest render cost, no morph targets).

As of UE 5.8, **Mutable**, a runtime character customization system, is **Production-Ready**, and the **Chaos Cloth Panel Editor** is **Production-Ready** and is the default cloth editor.

### Cited Findings

**Meshy texture outputs**
- PBR maps are `base_color` plus metallic, roughness and normal (`enable_pbr`). Emission is limited to the Meshy 6 texture model plus PBR at 2K or 4K. Resolution is 2K, 4K or 8K. — [Meshy Image to 3D API](https://docs.meshy.ai/en/api/image-to-3d)
- Remesh may also return a packed `metallic_roughness` map. — [Meshy Remesh API](https://docs.meshy.ai/en/api/remesh)
- Meshy's UE page says the bridge brings assets in "with materials pre-connected". The same page claims the assets are "Nanite-compatible" (marketing). — [Meshy UE use-case page](https://www.meshy.ai/use-cases/free-game-assets/unreal-engine)
- Meshy 7 Texture accepts up to four ordered views of the same object (August 2026), which could be used to enforce a specific jersey design. — [Meshy web app changelog](https://docs.meshy.ai/en/webapp/changelog)

**Modular characters (UE 5.9 doc)**
- **Leader Pose:**
  - The quickest to set up. Game-thread cost is minimal, render-thread cost is high.
  - Supports morph targets but not physics.
  - Child meshes must match the leader's joints exactly; missing joints render in the reference pose.
- **Copy Pose From Mesh:**
  - Each child runs its own anim graph. Game-thread and render-thread costs are both high.
  - Supports morph targets and physics.
  - The source mesh must tick first.
- **Skeletal Mesh Merge** (`FSkeletalMeshMerge` / Merge Meshes):
  - Has the lowest render cost: "50 characters with three components each is 150 draw calls unmerged, versus 50 merged".
  - Supports physics but not morph targets.
  - The doc recommends one shared material and a texture atlas.
- Source: [UE Working with Modular Characters (5.9)](https://dev.epicgames.com/documentation/en-us/unreal-engine/working-with-modular-characters-in-unreal-engine)

**Mutable**
- Production-Ready in UE 5.8. Epic updated the Mutable Sample for 5.8 on 27 October 2026, adding customizable MetaHumans that take new wardrobe items. — [Epic news: Mutable sample updated for UE 5.8](https://www.unrealengine.com/news/mutable-sample-for-runtime-character-customization-now-updated-for-ue-5-8)
- Known 5.8 issues:
  - Grooms in child Customizable Objects render invisible; a hotfix was promised. — [UE forum](https://forums.unrealengine.com/t/5-8-mutable-hairstrandsmutable-grooms-in-child-extension-customizable-objects-render-invisible-passthrough-object-fails-to-resolve/2743429)
  - In 5.8.1, transform parameters can't be added to a state's runtime parameter list. — [UE forum](https://forums.unrealengine.com/t/ue-5-8-1-mutable-transform-parameter-cannot-be-added-to-a-states-list-of-runtime-parameters/2742485)

**Chaos Cloth**
- UE 5.8 introduced the "new Production-Ready Chaos Cloth Panel Editor". — [UE 5.8 release forum](https://forums.unrealengine.com/t/unreal-engine-5-8-released/2729274) (via search summary)
- The Chaos Dataflow Cloth Editor is "Production-Ready and is now the default cloth editor". It adds updated weight-map painting, nodes for vertex and texture map import, and extended Blueprint support. — [Epic tutorial: Chaos Cloth updates 5.8](https://forums.unrealengine.com/t/tutorial-chaos-cloth-updates-5-8/2729420)
- Garments can round-trip with Marvelous Designer. — [Digital Production on UE 5.8](https://digitalproduction.com/2026/06/18/unreal-engine-5-8-tidies-up/)

**Clothing in Meshy**
- Meshy has no cloth physics; loose clothing deforms with its bones. — [Meshy auto-rigging tutorial](https://www.meshy.ai/tutorials/character-auto-rigging-workflow)

### Inferences

Standard UE practice, not specifically sourced above:

**Master material `M_Player`**
- Inputs:
  - The Meshy base color, normal and ORM maps. Pack Meshy's metallic and roughness maps into one ORM texture.
  - A **team mask texture**: RGB channels marking primary, secondary and trim jersey regions, painted once per body type in Substance or Blender.
  - A **skin mask**.
- Parameters: `PrimaryColor`, `SecondaryColor`, `TrimColor`, `SkinTint` (or a skin tone LUT index), and `NumberAtlasIndex`.
- One **Material Instance per team**, or Material Instance Dynamics set at spawn.

**Jersey numbers and names**
- Option A, simplest: a number and letter **texture atlas** sampled in the jersey material, using a UV region authored on the back and front.
- Option B: per-player **Canvas Render Target** textures generated at match load: draw the name and number, then feed the result as a texture parameter. Cache them, and only generate the 10 or so on-court players at about 512×512.
- Option C: **mesh decals**, or deferred decals restricted to the character channel. These swim on deforming cloth, so they are best avoided on simulated jerseys.

**Removing baked lighting**
- Generate with Meshy 6-texture `remove_lighting: true`, or with the Meshy 7 texture model, and use flat-lit reference images.
- Remaining shading in the base color can be fixed in Substance or Blender by painting it out, or with AO-divide or delight tools.
- Also do not plug Meshy's base color into emissive.

**Shoes and accessories**
- Separate skeletal meshes on the same skeleton with Leader Pose: headbands, arm sleeves, shoes.
- Merge them at spawn (Skeletal Mesh Merge) once the outfit is final, to cut draw calls. This matters for 10 players plus referees.
- Mutable is the heavier but now Production-Ready option for a full "MyPlayer" creator.

**Cloth physics**
- Chaos Cloth is relevant only for loose jersey and short hems.
- For performance, simulate cloth on LOD0 only, and limit simulated cloth to the shorts and jersey hem with a small particle count.
- Disable cloth on distant LODs and on bench players.

### Gaps
- No primary source in this research gives a UE-specific best practice for jersey numbers (decal vs render target vs atlas) in 2026. The recommendations above are standard practice, not cited.
- No source confirms how the Meshy bridge builds the UE material (which material, packed or separate maps, sRGB settings for ORM).
- No benchmark was found for Chaos Cloth cost per character in 5.8 or 5.9.

---

## 6. Optimization: polycount targets for 10 players at 60 fps, LODs, Nanite for skeletal meshes and texture budgets

### Takeaway
Nanite skinned/skeletal meshes are documented and usable but **not production-ready** for game characters as of late 2026:
- no morph targets, cloth or grooms
- translucency only Experimental (5.8)
- open bugs: LOD selection stuck at 0, and virtual shadow map invalidation

Epic hopes for "good progress by Q1'27".

For 10 players on court at 60 fps, use traditional skeletal LOD chains built with the Skeletal Mesh Reduction plugin, with finger bones removed at lower LODs. Meshy can produce suitable budgets directly: Smart Topology T2.5 up to 30k faces, T3 quads up to 15k quads, or the Meshy 7.5 baked low-poly. No authoritative AAA basketball polycount figure was found.

### Cited Findings

**Nanite skeletal meshes**
- Epic's Nanite docs list skeletal mesh support with: a Skeletal Mesh API; one draw call per mesh; Virtual Shadow Map shadowing; and "No geometry LODs. Nanite Skeletal Mesh uses animation LODs." — [UE Nanite docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine)
- Epic staff, 31 August 2026: Nanite Translucency has Experimental support in UE 5.8; most other gaps remain, with "some good progress by Q1'27" hoped for. — [UE forum: status of skinned meshes and Nanite](https://forums.unrealengine.com/t/status-of-skinned-meshes-and-metahuman-and-nanite-support/2835575)
- The community says morph targets, grooms, cloth and blend shapes are unsupported.
- Dropping bones for distance LODs works in 5.8 (it was broken in 5.7), but the component never selects an LOD other than 0. — [UE forum: status of skinned meshes and Nanite](https://forums.unrealengine.com/t/status-of-skinned-meshes-and-metahuman-and-nanite-support/2835575)
- A 5.8 bug report says Nanite skeletal meshes always invalidate Virtual Shadow Maps, even when set to Rigid. — Epic issue tracker, as surfaced by search ([UE-328823](https://issues.unrealengine.com/issue/UE-328823); exact issue ID not verified)
- UE 5.9 makes Nanite culling faster in dense scenes. — [UE 5.9 coverage, 80.lv](https://80.lv/articles/unreal-engine-5-9-is-here-with-ai-tools-browser-builds-new-license/) (via search summary)

**Traditional skeletal LODs**
- Enable the **Skeletal Mesh Reduction** plugin. In the Skeletal Mesh Editor, under LOD Settings, set the number of LODs and click Apply Changes. Individual LODs can be regenerated.
- Termination Criterion, Lock Mesh Edges, Base LOD and Volumetric Correction are available.
- **Bones to remove per LOD must be set manually.**
- Regenerated LODs overwrite imported LODs.
- Source: [UE Skeletal Mesh LODs docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletal-mesh-lods-in-unreal-engine)

**Meshy polycount controls**
- T2.5: 100–30,000 faces. T3 Preview: 100–15,000 quads (default 7,500) or 100–30,000 triangles. Remesh: 100–300,000. `auto_polycount` is available for T2.5 and T3.
- Meshy 7.5 `add_low_poly` gives a high-poly plus a baked low-poly with a normal map.
- Source: [Meshy Image to 3D API](https://docs.meshy.ai/en/api/image-to-3d); [Meshy web app changelog](https://docs.meshy.ai/en/webapp/changelog)

**Industry references (low confidence)**
- NBA 2K18 scanned real uniforms as 10-million-polygon source meshes; that is source data, not an in-game budget. It also used a non-template body system with per-player proportions and wingspans. — [Operation Sports on NBA 2K18](https://www.operationsports.com/nba-2k18-captures-many-details-gets-done)
- A generic vendor guideline gives "PC/console character: 20,000 to 80,000 polygons". — surfaced via search from an asset-tool vendor glossary ([Sloyd glossary](https://www.sloyd.ai/glossary/polygon-count); attribution not verified, low confidence)
- A stock "basketball players with LODs" model ships LODs of 15,228, 5,542 and 1,730 polygons. — [TurboSquid listing](https://www.turbosquid.com/3d-models/basketball-players-lods-866756)

### Inferences

**Suggested budgets.** These are inferences, not sourced. They assume a current-gen console or PC at 60 fps with Lumen or baked lighting plus a crowd.

| | LOD0 | LOD1 | LOD2 | LOD3 |
|---|---|---|---|---|
| **Players** (10 on court) | ~30–45k triangles (close-ups, replays) | ~15–20k | ~7–8k | ~3k (bench or very far) |
| **Referees** (3) | ~20k | | | |

- At LOD0 the 10 on-court players come to about 300–450k triangles, which is modest for current hardware; animation evaluation, cloth and shadows usually cost more than triangles.
- Remove finger bones from LOD2 onward, and twist and IK bones at LOD3 (manual bone-removal list).
- Use Skeletal Mesh Merge to make each player a single draw call.

**Textures per player.** Downsample Meshy's 4K/8K output with UE texture LOD bias or max-size settings:
- **body:** one 2K base color, 2K normal and 2K ORM set
- **head and face:** a separate 1–2K set, for broadcast close-ups
- **jersey:** a shared team atlas plus a small number/name render target or atlas
- 8K maps are not justified for players at broadcast camera distance.

**Nanite.** Keep players on non-Nanite skeletal meshes (proper LODs, cloth and morph support). Turn Nanite on for static arena meshes from Meshy: seats, the scoreboard and architecture.

**Crowd.** UE 5.8 shows active use of instanced skinned mesh components (ISKM), per the [UE forum ISKM thread](https://forums.unrealengine.com/t/ue-5-8-path-tracer-does-not-evaluate-procedural-vegetation-editor-pve-skeletal-wind-animation-using-instanced-skinned-mesh-component-iskm/2745833). UE 5.8 also added Experimental "MetaHuman Collections" for populating worlds with crowds, per the [UE 5.8 release forum](https://forums.unrealengine.com/t/unreal-engine-5-8-released/2729274). For an arena, consider:
- low-poly Meshy fans at about 1–3k triangles, rendered via instanced skinned meshes or vertex animation textures
- billboard or impostor cards for the upper bowl

### Gaps
- I found no authoritative AAA basketball (NBA 2K) in-game player polycount, texture budget or frame-time breakdown.
- I found no official UE 5.8 or 5.9 release-note statement of the Nanite skinned mesh status label (Experimental or Beta). Its status is inferred from docs and forum posts.
- There are no benchmarks for 10 skeletal characters with cloth at 60 fps on specific hardware.

---

## 7. Props and environment: court, hoop, backboard, net, ball, arena seating and crowd

### Takeaway
Build the gameplay-critical props to regulation dimensions in centimeters, since 1 UU = 1 cm:
- **Ball:** NBA 29.5 in circumference, which is about 9.39 in or 23.85 cm diameter. FIBA size 7 is 749–780 mm circumference, about 23.8–24.8 cm diameter.
- **Rim:** 18 in (45.72 cm) inside diameter at 10 ft (304.8 cm).
- **Backboard:** 6 ft × 3.5 ft (182.9 × 106.7 cm), with the ring's nearest inside edge 6 in (15.24 cm) from the board face.
- **Net:** 18 in (45.7 cm) long.
- **Court:** FIBA is 28 × 15 m.

Meshy is best for the arena dressing: seats, scoreboard, banners and crowd props. The court surface, rim and ball should be precise, hand-built or parametric meshes.

Nets in UE are usually done with Chaos Cloth plus collision primitives, or with a skinned net driven by animation or physics. Forum posts show recurring failures: the ball passes through the net, or gets stuck in it.

### Cited Findings

**Regulation dimensions**
- **NBA Rule 1:**
  - The ring is 10 ft above the floor, with an 18 in inside diameter.
  - The backboard is 6 ft horizontal by 3½ ft vertical.
  - The ring's nearest inside edge is 6 in from the plane of the backboard face.
  - The net is white cord, 18 in long, 30 to 120 thread.
  - The free throw line is 15 ft from the plane of the backboard face.
  - The 3-point arc is 23 ft 9 in from the middle of the basket, with 3 ft corner lines.
  - The restricted area is a 4 ft half-circle.
  - The ball is inflated to 7½–8½ lb pressure.
  - Source: [NBA Official Rule No. 1](https://official.nba.com/rule-no-1-court-dimensions-equipment)
- **FIBA court:** 28 m × 15 m. Rim height is 3.05 m in every league; this source gives the rim diameter as 45 cm. Ball circumference is 74.8–78 cm. — [Dunkest: rim height and court dimensions](https://www.dunkest.com/en/nba/news/58065/rim-height-and-court-dimensions)
- **Size 7 ball:** 750–770 mm circumference, 580–620 g. — [Wikipedia: Basketball (ball)](https://en.wikipedia.org/wiki/Basketball_(ball))
- **Backboards (one national standard):** 1.8 m × 1.05 m, at least 19 mm thick. — [Basketball England NBL facility standards](https://www.basketballengland.co.uk/media/13797/nbl-facility-standards.pdf) (national standard, not FIBA)
- **FIBA rulebook.** The 2026 equipment rulebook exists, but its contents were not retrieved. — [FIBA Official Rules 2026, Equipment](https://assets.fiba.basketball/image/upload/documents-corporate-fiba-official-rules-2026-equipment-v1-0.pdf)

**Net physics**
- **Chaos Cloth.** Unreal describes it as "accurate and performant cloth simulation for games", with parameters exposed to Blueprints at runtime. — [UE Physics docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-in-unreal-engine)
- **Forum problems.** Users report cloth nets that don't react to a ball; the common fix is adding collision primitives. — [UE forum: realistic basketball net physics](https://forums.unrealengine.com/t/realistic-basketball-net-physics/103151); [UE forum: goal net collision](https://forums.unrealengine.com/t/i-dont-know-how-to-add-collison-to-my-goal-net-with-the-ball/2244646)
- **Prior art.** A 2011 patent covers particle-based cloth (Verlet integration with stiff-spring constraints) for nets colliding with projectiles in sports games. — [US Patent 8000947](https://patents.google.com/patent/US8000947)
- **Other engines.** Houdini users hit the same problems: the ball falls through the net, or gets stuck after a score. — [SideFX forum](https://www.sidefx.com/forum/topic/93657)

**Engine features**
- Control Rig Physics moved to **Beta** in UE 5.8. — [GamesBeat on UE 5.8](https://gamesbeat.com/epic-games-launches-unreal-engine-5-8/)
- Meshy's UE marketing page says generated assets are "Nanite-compatible with full PBR textures" (marketing). — [Meshy UE use-case page](https://www.meshy.ai/use-cases/free-game-assets/unreal-engine)

### Inferences

**Ball**
- Model it as a sphere of **radius 11.93 cm** (NBA 29.5 in; 9.39 in diameter = 23.85 cm). 24 cm is close enough for FIBA-style play.
- Use a simple sphere collision with a physics material: restitution about 0.75–0.85, tuned so a drop from 1.8 m bounces to about 1.2–1.4 m (a typical inflation-spec drop test). Tune empirically; the numbers are unsourced.
- Mass is about 0.6 kg (from the 580–620 g size 7 spec).
- A Meshy-generated ball is fine for texture and detail (seams and pebbling come through the normal map), but replace its geometry with a clean UV sphere at about 1–2k triangles for LOD0.

**Rim, backboard and stanchion**
- Build them in a DCC or with UE modeling tools to exact dimensions:
  - ring inner diameter 45.72 cm
  - tube about 1.6–2 cm (unsourced)
  - top of ring at 304.8 cm
  - ring inside edge 15.24 cm from the board face
  - backboard 182.9 × 106.7 cm
- Collision should be a ring of capsules (or a torus approximated by about 16 capsules) plus a box for the board, so bounce-outs and rim rattles are deterministic.
- Stanchion padding and the shot clock can be Meshy-generated (non-gameplay).

**Net: three options, from cheapest to most realistic**
1. **Skinned net with an animated "swish" sequence,** triggered on make or miss. Blend by ball entry velocity and position. Deterministic and cheap.
2. **Skinned net driven by AnimDynamics or Control Rig Physics (Beta in 5.8).** About 8–12 vertical bone chains, reacting to a ball-proxy collider.
3. **Chaos Cloth net** with a ball collider:
   - Add a sphere physics-asset body, or drive the collider from the ball, plus rim collision.
   - Use high self-collision stiffness.
   - Use a gameplay safeguard against "ball stuck in net": the ball's gameplay trajectory comes from code, and the net is only visual.

Recommended: option 2 or 3 for the visuals, with gameplay ball physics never coupled to the net simulation.

**Court**
- Floor: a single plane, 2800 × 1500 UU for FIBA. A larger plane with apron for NBA (NBA court size not confirmed in sources).
- Use a decal or texture atlas for the lines and logos, and a parquet material with clearcoat for reflections. Meshy isn't needed.

**Arena seating and crowd**
- Generate seat sections, railings, scoreboard and jumbotron with Meshy (Smart Topology, about 1–5k faces per modular piece), and instance them with ISM/HISM or PCG.
- Crowd: low-poly Meshy fans rigged with the same `ue5_mannequin` template, so they can reuse cheering animations from the Meshy library or Text to Motion. Render them via instanced skinned meshes or vertex animation textures, with impostor cards for distant rows.

### Gaps
- The NBA court length and width (commonly 94 × 50 ft) were not confirmed from the NBA rule text, because the diagram is an image.
- FIBA's official rim and backboard specs were not retrieved from the FIBA 2026 rulebook PDF.
- No current (2025–2026) UE-specific tutorial on basketball net setup with Chaos Cloth was found; the forum threads are older.
- The ball restitution and coefficient-of-restitution figures above are not sourced.

---

## 8. Meshy licensing and commercial use terms, and legal caveats

### Takeaway
**Paid plans** (Pro, Premium, Ultra, Studio, Enterprise) grant **private ownership with full commercial use**, on two conditions: you don't publish the assets publicly to the Meshy Community, and your inputs, including uploaded images, don't infringe anyone's copyright.

**Free-plan** outputs are licensed under **CC BY 4.0**. Commercial use is allowed, but you must credit Meshy. Meshy's pages contradict each other on whether free users "own" their output.

Rights follow the plan active at generation time. The Terms of Service (last updated 7 March 2026) also bar using Meshy outputs to train AI models.

For a commercial basketball game:
- generate every shipping asset on a paid plan
- keep generation records
- avoid real-player likenesses and real team or league marks unless you have licenses

### Cited Findings

**Ownership**
- **Paid plans:** "you retain full private ownership of all assets you create with Meshy", "provided you do not publish them publicly to the Meshy Community", and provided you haven't used materials violating others' copyrights, "including any uploaded image the model was generated from".
- **Free plans:** users get no ownership: "we grant you a CC BY 4.0 license instead", with a request to credit Meshy in the project description.
- Source: [Meshy Help: ownership of generated models](https://help.meshy.ai/en/articles/10137554-what-is-the-ownership-of-the-generated-models)
- **Pricing table, conflicting:** Free is listed as "CC BY 4.0, commercial use allowed with attribution, *you own the output*". Pro, Premium, Ultra, Studio and Enterprise are listed as "Private license with full commercial use, and you own the output". — [Meshy pricing docs](https://docs.meshy.ai/en/webapp/pricing). This contradicts the help article's "Free users don't get ownership" ([Meshy Help](https://help.meshy.ai/en/articles/10137554-what-is-the-ownership-of-the-generated-models)).
- **Private ownership on the free plan:** "For private asset ownership with no attribution requirement, you'll need a paid plan." — [Meshy Help: free plan](https://intercom.help/meshy/en/articles/15696428-what-is-included-on-the-free-plan) (via search snippet)

**Downgrades, Terms of Service and API**
- **Downgrades:** "Models generated while you were on a paid plan keep the rights associated with that plan. New models generated after downgrading follow the free plan's CC BY 4.0 terms." — [Meshy Help: commercial use](https://intercom.help/meshy/en/articles/16102098-can-i-use-meshy-assets-commercially) (via search snippet)
- **Terms of Service:** last updated 7 March 2026. They include a restriction against using generated assets to train or improve AI models. The exact ownership clauses were not retrieved. — [Meshy Terms of Use](https://www.meshy.ai/cs/terms-of-use) (via search snippet)
- **API free tier:** free-tier task creation ended after 20 March 2025. — [Meshy API changelog](https://docs.meshy.ai/en/api/changelog)

**Third-party views**
- Tripo, a competitor, advises treating free-tier output as not cleared for commercial use. — [Tripo blog on Meshy terms](https://www.tripo3d.ai/blog/meshy-capabilities-and-commercial-terms) (competitor; potential bias)

**Unreal Engine EULA and AI tools**
- UE 5.9 shipped with a new EULA that permits public distribution of engine source, including modified versions. — [GamingOnLinux on the UE 5.9 EULA](https://www.gamingonlinux.com/2026/12/epic-games-get-more-generous-with-the-new-unreal-engine-5-9-eula/)
- A user on the 5.9 release thread asked whether Unreal Canvas (Experimental AI mesh generation) includes copyright indemnification; no answer was recorded. — [UE 5.9 release forum](https://forums.unrealengine.com/t/unreal-engine-5-9-released/2880274)

### Inferences

**Practical compliance checklist**
1. Generate all shipping assets on a paid plan.
2. Don't publish them to the Meshy Community.
3. Archive task IDs, plan status and generation dates for each asset.
4. Use only reference images you own or have licensed. Meshy's ownership grant excludes infringing inputs.
5. If any free-tier assets remain, credit Meshy in the game credits or store description.

**Likeness and trademarks.** Generating "LeBron-like" players or real team jerseys from photos creates right-of-publicity and trademark exposure, separate from Meshy's license. A basketball sim should use fictional players and teams unless it holds NBA, NBPA or FIBA licenses. This is general legal reasoning, not sourced here.

**Copyrightability.** Ownership granted by Meshy does not settle whether purely AI-generated output is copyrightable in a given jurisdiction. Substantial human modification (retopology, hand-painted textures, rigging) strengthens a claim. This needs legal review.

**Store disclosure.** Steam and console storefronts may require AI-content disclosure. Check each platform's current policy.

### Gaps
- The exact text of the license and ownership clauses in Meshy's March 2026 Terms of Service was not retrieved, so the pricing-page versus help-center conflict over free-tier "ownership" remains unresolved.
- No Meshy indemnification terms (for IP claims against generated outputs) were found.
- Current US, EU and other jurisdictional rulings on the copyrightability of AI-generated 3D assets were not researched.
- Platform AI-disclosure requirements (Steam, PlayStation, Xbox, Epic Games Store) as of December 2026 were not researched.
