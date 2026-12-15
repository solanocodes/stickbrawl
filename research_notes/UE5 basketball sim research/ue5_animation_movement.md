# UE5 Animation & Movement Stack for a 2K20-Feel Basketball Sim (state as of December 2026)

> **Version baseline.** The latest released UE5 is **Unreal Engine 5.9**, released **December 10, 2026**, available on the Epic Games Launcher, GitHub and the Linux page ([GameDev.net](https://gamedev.net/news/7673-unreal-engine-59-is-now-available/); [VideoCardz](https://videocardz.com/newz/unreal-engine-5-9-released-games-can-now-run-directly-in-web-browsers); [Wikipedia UE5](https://en.wikipedia.org/wiki/Unreal_Engine_5)). One Korean outlet dates Epic's announcement to the 14th ([Inven Global](https://www.invenglobal.com/articles/29942/epic-games-officially-releases-unreal-engine-59)). An Epic staff member said on Aug 25, 2026 that **5.9 "Seoul" is the last planned UE5 release before 6.0**, and that its focus is AI tooling ([Epic forum, Mover roadmap thread](https://forums.unrealengine.com/t/any-roadmap-updates-on-mover/2833898)). UE 5.8 came out around June 2026 ([CG Channel](https://www.cgchannel.com/2026/06/see-5-key-features-for-cg-artists-in-unreal-engine-5-8/); [Epic forum 5.8 release post](https://forums.unrealengine.com/t/unreal-engine-5-8-released/2729274)). Epic's official release notes pages (dev.epicgames.com) render client-side and returned no body text to my fetcher, so per-feature status labels below come from the feature docs pages, Epic forum staff posts and reputable secondary coverage. They are marked where so.

## 1. Motion Matching (Pose Search plugin): status, mechanics, Choosers, GASP, responsiveness, sports use, cost with 10 characters

### Takeaway
Motion Matching (the **Pose Search** plugin) has been **Production Ready since UE 5.4** and ships in Fortnite. It is the best fit for 2K-style locomotion and off-ball movement. Per-character cost is about **0.25 ms for the selection pipeline and about 0.5 ms of total worker-thread anim eval** in one UE 5.7 measurement. Ten players should fit in a console budget if you use Choosers to narrow databases, the PCAKDTree search, search throttling and the Animation Budget Allocator. The Game Animation Sample Project (GASP) is the reference implementation, kept current through UE 5.8/5.9. It is single-player-first, and its networking is not solved out of the box.

### Cited Findings
**Status / versions**
- Epic's public roadmap lists Motion Matching as becoming **Production Ready in UE 5.4**. Epic has said it runs in Fortnite Chapter 5 ([UE Public Roadmap – Motion Matching](https://portal.productboard.com/epicgames/1-unreal-engine-public-roadmap/c/1463-motion-matching), via search summary).
- The UE 5.9 docs still describe Motion Matching as the **Pose Search** plugin, enabled under Edit > Plugins > Animation, with an editor restart required ([Epic docs: Motion Matching](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).

**How it works: assets**
- **Pose Search Schema** defines the channels, sample rate, permutations, data preprocessing (Normalize / None) and mirroring via a Mirror Data Table ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- **Pose Search Database** holds Anim Sequences, Composites and Blendspaces. **Montages are not supported as database entries for the AnimBP Motion Matching node.** The database also sets the search mode, pruning and cost biases ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- **Pose Search Normalization Set** groups databases so their costs are comparable, e.g. splitting walk from run ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).

**How it works: channels**
- **Trajectory** samples the Character Trajectory component at past (negative) and future (positive) offsets, with per-sample flags and weights.
- **Pose** samples bones in character space, with Velocity/Position/Rotation/Phase flags.
- **Velocity**, **Heading** (bone heading relative to an origin bone), **Position** (with Sample Time Offset), **Phase**, **Group**, **Sampling Time** (debug, weight 0) and **Padding** (auto-added for 16-byte alignment) are also available.
- Experimental channels: **Crashing Legs** (limb spacing, used with Motion Matched Stitching) and **Permutation Time** ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- Trajectory comes from enabling **Generate Trajectory** on the **Pose History** node and listing **Collected Bones**. Both the Motion Matching node and the Pose History node query that trajectory ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).

**How it works: Motion Matching AnimNode settings (the main responsiveness knobs)**
- Database, **Blend Time**, Blend Profile, blend Mode, Play Rate and **Use Inertial Blend** ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- **Pose Jump Threshold Time** stops jumps within the same clip unless they are far enough apart in time. **Pose Reselect History** blocks recently chosen poses. **Search Throttle Time** sets how often searches run. **Max Active Blends** and Store Blended Pose control the blend stack ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- **Should Filter Notifies** and **Notify Recency Time Out** (default 0.2 s) filter duplicate notifies when the node jumps between poses. **Notify States are not filtered** ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)). This matters for gameplay notifies such as dribble-contact frames (see Q7).

**How it works: search modes and biases**
- **Brute Force** evaluates every indexed pose. **PCAKDTree** is the optimized mode, tuned by Number Of Principal Components, KDTree Max Leaf Size and KNNQueryNumNeighbors. **VPTree** is optimized and **experimental** ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- KD-tree results are approximate, so the database sends a few candidate poses on to a full cost evaluation (the KNN neighbor count) ([search summary of Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- Cost biases: **Continuing Pose Cost Bias**, **Looping Cost Bias**, and the Notify States **Override Base Cost Bias** / **Override Continuing Pose Cost Bias**. MM notifies: **Block Transition**, **Exclude From Database**, **Motion Matched Branch In**, Sampling Attribute, Sampling Effect ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- Docs note that more channels, samples and data increase runtime cost, and a higher schema Sample Rate improves accuracy at a memory cost. **Montage playback with MM is experimental**, via a function in the Character BP ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).

**Debugging**
- Debugging uses the **Rewind Debugger** (needs the Pose Search and **Animation Insights** plugins). The Pose Search track shows Active Pose, Continuing Pose and Pose Candidates.
- Its columns are Cost, **Trajectory Total**, **Pose Total**, Bias, Frame, Mirror, Loop and Flags (e.g. `PoseReselectHistory`), with an optional per-channel breakdown and viewport drawing of candidate skeletons and trajectories ([Epic docs: MM Debugging](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-debugging-in-unreal-engine)).

**Choosers**
- GASP uses a Chooser table **`CHT_PoseSearchDatabases`** to filter which databases are eligible in a given gameplay context, e.g. walk-only databases while walking. Epic's GASP page says this limits the search data and so helps performance ([Epic docs: GASP](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)).
- The MM docs also describe using Normalization Sets with a chooser to swap active databases at runtime ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).

**GASP (Game Animation Sample Project)**
- Release history: first shipped with **UE 5.4**. The **5.7 update (Dec 2025)** added the **Mover plugin** (still Experimental), a slide mechanic and a new foot-placement Control Rig setup, and promoted "**500+ game-ready animations on Fab**" ([Epic tech blog, GASP 5.7](https://www.unrealengine.com/en-US/tech-blog/explore-the-updates-to-the-game-animation-sample-project-in-ue-5-7), via search snippet).
- The **5.8 update (Aug 12, 2026)** added updated physics support alongside motion matching, pose search and look-at features. The full change scope was not disclosed ([GameDev.net summary of Epic blog](https://gamedev.net/news/5051-download-the-latest-game-animation-sample-projectnow-updated-for-ue-58/); [Epic tech blog, GASP 5.8](https://www.unrealengine.com/tech-blog/download-the-latest-game-animation-sample-project-now-updated-for-ue-5-8)).
- The GASP docs are labeled for UE 5.9, and the project is updated with each major release. Contents:
  - MM locomotion plus traversal: vault, climb, ledge and drop, with traversal montages injected through a Default Slot.
  - Pose History with Generate Trajectory.
  - **Simple Leg IK** foot pinning and **Orientation Warping**.
  - An additive lean driven by lateral acceleration.
  - A strafe-mode Simple Aim Offset.
  - A debug widget with Max FPS, Timescale, Leg IK and Orientation Warping toggles, plus **Motion Matching Database LOD** to compare dense and sparse data.
  
  The docs describe a "**capsule driven movement model**" using the Character Movement component ([Epic docs: GASP](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)).
- Known GASP limitations, quoted on the docs page:
  - **Offset Root Bone is experimental**, and its translation offset has no collision checks, so it can clip.
  - **Montage release combined with motion warping may cause undesired movement.**
  - Offset interpolation is hard-coded.
  - Turn-in-place while aiming is WIP.
  - Refacing starts are used instead of spin transitions.
  - Lean may over-lean once arc data is added ([Epic docs: GASP](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)).
- Custom characters are added via IK Rig + IK Retargeter from `UEFN_Mannequin` and a child of `CBP_Sandbox_Character`. Animations live in `Content/Characters/UEFN_Mannequin/Animations` ([Epic docs: GASP](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)).
- Multiplayer: a forum user reported client jitter under latency in GASP 5.5, attributed to the trajectory not being replicated "properly" ([Epic forum](https://forums.unrealengine.com/t/updated-game-animation-sample-project-5-5-client-jitter-on-multiplayer-latency/2127597)). A community member claims to have made GASP 5.8's Physical Animation work in multiplayer, but shared no code ([Epic forum, Aug–Sep 2026](https://forums.unrealengine.com/t/game-animation-sample/2744906)).

**Performance (10 characters)**
- A UE 5.7 Unreal Insights comparison measured the GASP MM pipeline (pose search, trajectory, choosers, BlendStack) at **~0.25 ms/char**, versus **0.008 ms/char** for state-machine locomotion selection (about 31x more).
- Total worker-thread anim eval was **~0.50 ms/char (MM) vs ~0.43 ms/char (state machine)**, and game-thread anim was ~0.14 vs ~0.07 ms/char. Database size and search mode were not reported. This is a single developer's measurement, not an Epic benchmark ([Epic forum, May 2026](https://forums.unrealengine.com/t/state-machine-vs-motion-matching-demo-performance-analysis-share/2721152)).
- A mocap vendor blog claims 0.1–0.5 ms per character for a well-optimized database search. This figure is **unverified** ([MoCap Online](https://mocaponline.com/blogs/mocap-news/motion-matching-games-guide)).
- Research supports restricting the search: trajectory clustering cuts the search space ([ACM SIGGRAPH Asia 2019 poster](https://dl.acm.org/doi/fullHtml/10.1145/3355056.3364558)), and contiguous feature storage, sequential access and BVH-style acceleration help scale ([Environment-aware Motion Matching, arXiv 2510.22632](https://arxiv.org/pdf/2510.22632)).

**Conflicting / low-quality claims to flag**
- Stray Spark, a UE course vendor, predicted that Mover would be production-ready "by UE5.9 (or 5.8 at the earliest)". **This did not happen** per Epic staff (see Q2) ([Stray Spark blog](https://www.strayspark.studio/blog/mover-2-0-vs-character-movement-component-ue5-7-2026)).

### Inferences
- **Ten-player budget estimate:** 10 x ~0.5 ms is about 5 ms of worker-thread anim eval, plus about 1.4 ms of game-thread anim. This is spread across cores and is feasible at 60 fps on current consoles/PCs. The Animation Budget Allocator's default 1.0 ms game-thread budget (Q7) suggests budgeting off-screen and bench players aggressively.
- **Basketball database layout via Chooser:**
  - Off-ball offense
  - On-ball defense (slide/shuffle)
  - Ball-handler locomotion, separate from the dribble-move layer
  - Post-up
  - Transition sprint
  
  This keeps each search small, the same way GASP filters by gait.
- **Responsiveness recipe** (from the documented knobs):
  - Weight near-future Trajectory samples heavily.
  - Use short Blend Time with Inertial Blend on.
  - Use small or zero Search Throttle Time for the user-controlled player and larger values for AI.
  - Keep a modest Continuing Pose Cost Bias.
  - Rely on Orientation/Stride warping to close the gap between capsule and pose.
  - Explicit 2K-style moves (crossovers, hesitations, size-ups) are better as montages/slots layered on top, because database entries cannot be montages.
- Sports studios generally don't disclose their MM internals (see Q8). For 2K-scale feel, the industry trend is MM-like data-driven selection on very large libraries plus scripted signature moves.

### Gaps
- I found no Epic-published per-character Pose Search benchmark, and no Fortnite/Unreal Fest cost figures.
- I could not confirm the current status label of the **Chooser** plugin (Experimental/Beta/Production) in 5.9.
- Official 5.9 release-note text on Pose Search changes was not retrievable, because the docs page renders client-side.
- Exact GASP animation counts per version are not stated in Epic's docs. "500+" comes from the 5.7 blog snippet about the Fab pack.
- I found no public talk on a shipped sports title using UE5 Pose Search specifically.

## 2. Character movement: CharacterMovementComponent vs Mover, root motion vs capsule, plant-and-cut feel, network prediction

### Takeaway
As of UE 5.9, **Mover is still Experimental**. Epic aimed for Beta in 5.8 and missed it, and has given no firm 5.9 promotion. **CMC remains the safe shipping choice** and is supported "for the foreseeable future". For a networked basketball sim, use capsule-driven CMC (as GASP does) with motion matching on top. Reserve root motion for discrete montage actions (dunks, layups, spin moves) warped with Motion Warping. Evaluate Mover only if you are early, want rollback, and can tolerate API churn.

### Cited Findings
**Mover status**
- Epic's Mover docs say it is **Experimental**: "use caution when shipping with it". APIs, properties and data formats may change, and many features are unfinished. Mover is "a plugin for modular actor movement with rollback networking", meant to eventually replace CMC. Epic will keep supporting CMC "for the foreseeable future" and will give notice of any deprecation ([Epic docs: Mover](https://dev.epicgames.com/documentation/unreal-engine/mover-in-unreal-engine?lang=en-US)).
- Mover's networking backends are the **Network Prediction Plugin** or **Chaos Networked Physics**. Source is at `Engine\Plugins\Experimental\Mover\`, there is a Mover Examples plugin, and there was an Unreal Fest 2024 intro talk ([Epic docs: Mover](https://dev.epicgames.com/documentation/unreal-engine/mover-in-unreal-engine?lang=en-US)).
- Epic staff (Dustin, Aug 25, 2026) said:
  - "We intended to hit beta for 5.8 but weren't quite ready for prime time."
  - It is "currently unclear exactly what changes will move from main into our 5.9 release."
  - Mover "intends to be our underlying actor and replicated movement system for the future."
  - Recent improvements: **replicated attachments** and **better looping montage support**.
  - **Known gap: jump sections in montages are not supported.**
  - Mover is recommended for teams early in their projects ([Epic forum](https://forums.unrealengine.com/t/any-roadmap-updates-on-mover/2833898)).
- The Mover 5.9 upgrade guide covers changed callback signatures, removed delegates and a move to **instanced movement modifiers**. It says the **old layered-move types still work in 5.9 but will be removed in the Beta version** ([Epic tutorial: Mover 5.9 Upgrade Guide](https://dev.epicgames.com/community/learning/tutorials/eDbxV/unreal-engine-mover-plugin-5-9-upgrade-guide), via search snippet; [Epic docs: Mover](https://dev.epicgames.com/documentation/unreal-engine/mover-in-unreal-engine?lang=en-US)).
- GASP 5.7 integrated Mover, which was Experimental then ([Epic tech blog GASP 5.7](https://www.unrealengine.com/en-US/tech-blog/explore-the-updates-to-the-game-animation-sample-project-in-ue-5-7)). The GASP docs page still describes a capsule-driven CMC model ([Epic docs: GASP](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)).

**Root motion**
- Root Motion modes are No Root Motion Extraction, Ignore Root Motion, **Root Motion from Everything** and **Root Motion from Montages Only**.
- **With either Root Motion from Everything or from Montages, the Anim Graph updates on the Game Thread instead of a worker thread**, which Epic flags as a performance risk.
- In Walking/Falling, root-motion Z is ignored and gravity applies. In Flying, full root motion applies.
- Per-asset settings: Enable Root Motion, Root Motion Root Lock, Force Root Lock and Use Normalized Root Motion Scale ([Epic docs: Root Motion](https://dev.epicgames.com/documentation/en-us/unreal-engine/root-motion-in-unreal-engine)).
- The current root-motion docs page does **not** discuss networking or replication of root-motion modes ([Epic docs: Root Motion](https://dev.epicgames.com/documentation/en-us/unreal-engine/root-motion-in-unreal-engine)).

**Networking of MM-driven characters**
- A GASP 5.5 forum thread reports client jitter under latency, tied to trajectory replication ([Epic forum](https://forums.unrealengine.com/t/updated-game-animation-sample-project-5-5-client-jitter-on-multiplayer-latency/2127597)).

### Inferences
- **Recommended stack (2026):**
  - **CMC + Pose Search + Pose Warping** for 5v5 locomotion, because CMC's prediction, correction and smoothing are battle-tested.
  - Root-motion **montages** only for committed actions, with Motion Warping to targets.
  
  The game-thread cost of root-motion modes argues against "Root Motion from Everything" across 10 players.
- **Plant-and-cut / momentum** in a capsule-driven model comes mainly from the movement tuning curve, with animation following via MM, Orientation Warping and lean.
  - The usual CMC knobs: MaxAcceleration, BrakingDecelerationWalking, GroundFriction, bUseSeparateBrakingFriction/BrakingFriction, RotationRate, bOrientRotationToMovement. These come from general UE knowledge and were **not re-verified in this session**.
  - A 2K-style feel typically needs:
    - Per-player ratings that scale acceleration and turn rate
    - Direction-change penalties when the angle exceeds a threshold, i.e. a scripted "plant" deceleration window
    - MM databases containing explicit 45/90/135/180-degree plant/cut clips so the selected pose matches the capsule's sharp velocity change
- **Legacy behavior, unverified for 5.9:** older (UE4-era) Epic guidance said only "Root Motion from Montages Only" is properly network-replicated with CMC. If that still holds, it reinforces the montage-only approach in multiplayer.
- **Mover** is attractive for basketball because rollback suits contact-heavy, input-sensitive play. However, the missing montage jump-section support and the coming removal of the old layered-move API are real costs for a team shipping within about 2 years. Pinning to a specific engine version and source fork would be required.

### Gaps
- Epic's "Comparing Mover and Character Movement Component" page returned no body text, so I have no official feature-by-feature comparison (root-motion handling in Mover, sim-proxy smoothing, CPU cost).
- I found no published CPU-cost comparison of Mover vs CMC for 10 characters.
- I could not verify whether 5.9 Mover moved any closer to Beta.

## 3. Motion Warping and Contextual Animation for dunks, layups, blocks, collisions, posterizers and paired animations

### Takeaway
**Motion Warping** (plugin + component + `MotionWarping` Anim Notify State on root-motion montages) is the standard tool for aligning one player's dunk, layup or block to a rim or opponent. The **Contextual Animation** plugin (two-or-more-actor synced scenes) exists but is **Experimental with "no dedicated development happening"**, according to a forum developer report. For posterizers and bumps, most teams will combine Motion Warping on both participants with their own sync logic, or a third-party paired-animation plugin.

### Cited Findings
**Motion Warping**
- Requires enabling the **Motion Warping** plugin and adding a **Motion Warping Component** (Movement category).
- On a montage's Notifies track, add a **Motion Warping** Notify State with a **Warp Target Name** that matches the Name used in Blueprint.
- Root Motion Modifiers: **Skew Warp**, which matches the target's location and rotation by the end of the window, and **Scale**.
- Options:
  - Warp Translation, with **Ignore ZAxis**
  - Warp Rotation, with Rotation Type **Default** (match target rotation) or **Facing** (face target)
  - **Warp Rotation Time Multiplier**
  - **Warp Point Anim Provider**: None, Static or Bone, using a bone name
- BP nodes: Add or Update Warp Target (e.g. "from Transform"), Remove Warp Target, Add Root Motion Modifier Skew Warp / Scale, and disable all modifiers.
- Requirements: root motion enabled on the asset, a **montage**, and a Character with a Play Montage node ([Epic docs: Motion Warping, 5.9](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-warping-in-unreal-engine)).
- Known GASP issue: "Montage release combined with motion warping may cause undesired movement" ([Epic docs: GASP](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)).

**Contextual Animation**
- Plugin path: `/Engine/Plugins/Experimental/Animation/ContextualAnimation`.
- Classes: `UContextualAnimRolesAsset` and `UContextualAnimSceneAsset`. `FContextualAnimSet` contains AnimTracks for each role ([Epic API: ContextualAnimation](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Plugins/ContextualAnimation)).
- A forum developer says the Contextual Animation System is **experimental with "no dedicated development happening"**. They also report a possible bug: the code calls `SetAnimInstanceClass` but never passes the track animation to it ([Epic forum](https://forums.unrealengine.com/t/contextual-animations-and-first-person/2711467)).
- Community workflow: use scene and roles assets to sync the animation, trigger the scene from input when the character is in range, and put a Motion Warping notify at the start of the montage ([GuideKit article](https://guidekit.dev/articles/unreal-engine-5-interaction-system-gameplay-objects/); [YouTube tutorial: zombie synced anims with CAS + Motion Warping](https://www.youtube.com/watch?v=NoI3GyDvyKI)).
- A third-party alternative is the "Paired Animation System" plugin (Adrenaline Games), covering synchronized two-character takedowns and finishers. It is **not** Epic's plugin ([Adrenaline Games manual](https://adrenalinegames.pl/PairedAnimationSystem)).

### Inferences
- **Dunk/layup:** compute a takeoff point and a rim-contact warp target. Pick a montage by distance and angle bucket (via a Chooser or data table). Use Skew Warp from takeoff to the rim-hang frame, with Ignore ZAxis off for the vertical component.
- **Block attempts:** warp the jumper toward the predicted ball position at the expected contact time, read from a curve in the montage.
- **Posterizers / bumps (2-player):** the attacker and defender each play a matched montage pair, both warped to a shared scene-origin transform computed at trigger time. A single server-authoritative "contact event" replicates which pair and origin were chosen. This is the same thing Contextual Anim does, but owned by you, given the plugin's experimental and unmaintained status.
- Because Motion Warping targets are set at runtime, both clients need the same warp-target transform. Replicate the target transform with the montage start rather than recomputing it per client.

### Gaps
- The Epic Contextual Animation docs page returned no body text, so I could not confirm official status wording, networking support, or the IK-target features of 5.9's CAS.
- I could not confirm Motion Warping network replication guidance from Epic docs. The 5.9 page has no networking section.
- The `UMotionWarpingComponent` class name and the "Simple Warp" modifier are not named on the current docs page. They are probably still present, but unverified.

## 4. IK and procedural layers; keeping the ball in hand during dribbles

### Takeaway
UE 5.7–5.9 provide **IK Rig/IK Retargeter**, **Control Rig** (now with **Control Rig Physics in Beta** as of 5.8), Pose Warping (Orientation/Stride) and leg IK (GASP ships Simple Leg IK and, from 5.7, a foot-placement Control Rig). For dribbling, Epic has no official recipe. The community-proven method is a **dedicated ball bone in the character skeleton, animated in the mocap/cleanup, with the ball actor attached to it while "possessed"**. Detach and simulate or animate procedurally only when the ball leaves the player (pass, shot, steal, fumble).

### Cited Findings
**Engine IK and procedural layers**
- **Control Rig Physics** moved from Experimental to **Beta in UE 5.8**, adding physical simulation to character rigs. Control Rig Dynamics (a lightweight particle solver) is reported as experimental ([Epic: UE 5.8 is now available](https://www.unrealengine.com/news/unreal-engine-5-8-is-now-available); [CG Channel](https://www.cgchannel.com/2026/06/see-5-key-features-for-cg-artists-in-unreal-engine-5-8/), via search summary).
- UE 5.8 also added **Direct Mesh Controls** (experimental, via the Zebra Character Sample on Fab), Retarget Override Sets for differently proportioned characters, and new foot-definition options for retargeting ([search summary of Epic 5.8 announcement](https://www.unrealengine.com/news/unreal-engine-5-8-is-now-available); [GameFromScratch 5.8](https://gamefromscratch.com/unreal-engine-5-8-released/)).
- GASP uses a **Simple Leg IK** node to pin feet to IK foot bones, which pose warping can move. It also uses **Orientation Warping** (Pose Warping), an additive lean from lateral acceleration, and an aim offset in strafe ([Epic docs: GASP](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)). The 5.7 update added a **new foot-placement Control Rig setup** ([Epic tech blog GASP 5.7](https://www.unrealengine.com/en-US/tech-blog/explore-the-updates-to-the-game-animation-sample-project-in-ue-5-7)). The 5.8 update added **look-at** features ([GameDev.net](https://gamedev.net/news/5051-download-the-latest-game-animation-sample-projectnow-updated-for-ue-58/)).
- A UE 5.7 trace attributed **ControlRig ~0.08 ms/char** and **PoseDriver ~0.21 ms/char** of worker eval in a state-machine sample ([Epic forum perf analysis](https://forums.unrealengine.com/t/state-machine-vs-motion-matching-demo-performance-analysis-share/2721152)).

**Ball-in-hand techniques (community)**
- Attach the ball to a hand socket with AttachActorToSocket. A **physics-simulating actor cannot stay attached**, so disable simulation before attaching ([Epic forum: attach ball to character](https://forums.unrealengine.com/t/how-do-i-attach-ball-to-fp-character/652660); [Epic forum: ball into hand socket](https://forums.unrealengine.com/t/get-ball-into-hand-socket-on-overlap/136939)).
- For dribbling, one poster warns that timing the bounce between the character animation and a separate ball animation, without attaching the ball to an animated bone in the character, "will almost always have sync problems". A basketball developer reported success adding **a new joint as a ball placeholder** and constraining the ball to it ([Epic forum threads on syncing two animations / ball attach](https://forums.unrealengine.com/t/how-do-i-sync-up-2-animations-together/257970); [Epic forum](https://forums.unrealengine.com/t/how-do-i-attach-ball-to-fp-character/652660), via search summary; exact thread attribution uncertain).
- For throws, put an **Anim Notify at the release frame**, then detach or hide the hand ball and spawn or enable the physical or projectile ball ([Epic forum: throw ball](https://forums.unrealengine.com/t/how-can-i-attach-a-ball-to-my-player-hand-and-make-him-throw-it-basically-i-want-to-create-a-baseball-cricket-like-game-and-i-want-to-use-the-ball-to-drive-my-ai/361467); [UE 5.4 throwing tutorial summary](https://lilys.ai/en/notes/986046)).
- NBA 2K25's marketing says its new dribble engine treats movement with the ball as "one holistic, dynamic piece of motion". Earlier 2K titles used "manually programmed, pre-scripted animation transitions" between mocap clips ([NBA 2K on X](https://x.com/NBA2K/status/1819464650976907776); [Microsoft Game Dev blog on ProPLAY](https://developer.microsoft.com/en-us/games/articles/2024/09/closer-look-at-nba-2k25-proplay-system/)).

### Inferences
- **Recommended dribble architecture**, synthesized from the above:
  1. Add a `ball` bone (child of root or pelvis, like the UE mannequin's `ik_hand_gun`-style helper bones) to the skeleton. Capture or keyframe it in every dribble clip so the ball path, including the floor bounce, is authored per clip.
  2. While the ball handler is in possession, attach the ball mesh to that bone or socket, with no physics.
  3. Add **Anim Notifies or curves** for `HandContact_L/R` and `FloorContact` frames, used for SFX, hand-switch, steal windows and "loose-ball" checks.
  4. When MM or blending moves between clips with different ball phases, the blended ball bone can cut through the floor or hand. Correct it with:
     - a procedural override between contact notifies: an analytic parabola or bounce from the hand-release position to the predicted floor point to the next hand position, using an ease curve; and
     - a **hand-to-ball IK** pass (Two Bone IK or Control Rig/FBIK on the arm) pulling the dribbling hand to the ball at contact frames.
  5. Use the transferable "ball-phase" idea (dribble phase as a channel/curve, comparable to MM's Phase channel) to keep the ball-phase continuous across transitions. Matching on a ball-phase feature is an inference; it is not a documented Epic workflow.
- Physics-simulated dribbling is not recommended. It is non-deterministic across clients and fights the animation, which is the forum's "sync problems" point.

### Gaps
- No Epic documentation or GDC/Unreal Fest talk on dribble ball-sync was found.
- I couldn't verify current Full Body IK (FBIK) node status or the Foot Placement node's status label in 5.9.
- I found no published technique writeup from Visual Concepts or EA on ball-in-hand sync. 2K materials are marketing-level.

## 5. Ball physics: Chaos vs custom ballistic simulation, rim/backboard, spin, determinism and networking

### Takeaway
Chaos supports server-authoritative **Resimulation** replication for client-predicted physics, but **it is not strictly deterministic across machines**, and its determinism options cost performance. For a basketball sim, use an **analytic or custom-integrated ballistic arc for shots and passes**, decided server-side and replicated as parameters. Model rim and backboard contact yourself as simple primitives (torus plus plane) with restitution and spin. Fall back to Chaos only for loose balls, tipped balls and rebounds, server-authoritative with client smoothing.

### Cited Findings
- Epic's physics docs describe **Resimulation** as the replication mode for server-authoritative Pawns/Actors with client-side physics prediction. The client compares server state against its cached history for that frame and resimulates if the error is large enough. **Asynchronous Physics** mode improves determinism ([Epic docs: Physics](https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-in-unreal-engine), via search summary; [Epic forum: Networked Physics Pawn tutorial](https://forums.unrealengine.com/t/tutorial-networked-physics-pawn-tutorial/2657596)).
- Forum users report Chaos is not fully deterministic, especially with networking and resim:
  - **ReplicatedMovement quantizes transforms**.
  - Floating-point differences across architectures cause divergence.
  - Strict determinism mainly matters for input-lockstep designs, whereas forward prediction with resim only needs "good enough" results ([Epic forum: Chaos async determinism](https://forums.unrealengine.com/t/chaos-async-not-deterministic-enough-for-network-prediction/729633)).
- Chaos's `deterministic_collisions` workaround, as used by CARLA, disables the dynamic BVH and falls back to a grid, **costing performance** ([CARLA GitHub issue #10176](https://github.com/carla-simulator/carla/issues/10176)).
- A third-party guide suggests `p.Chaos.Solver.Deterministic=1` and async tick for fixed-tick rewind/resim. **Unverified against Epic docs** ([PerfGuard Chaos guide](https://getperfguard.com/tutorials/chaos-physics)).
- Shot models in sports science treat the shot as **simple projectile motion** (neglecting drag and lift). This gives an angle–velocity band for swish / rim contact / miss, but marginal rim contacts are uncertain under the simplified model ([arXiv 2512.08824, free-throw metrics](https://arxiv.org/pdf/2512.08824)).
- Patent filings model shots as parabolas. Air effects such as spin cause "little deviation" for shots taken from inside, so the parabolic approximation works well ([USPTO 10360685](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10360685)). Patents also give a swish condition (the ball passes over the front of the rim and under the back of the rim), derived from hoop and ball radii and entry angle ([USPTO 7854669](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7854669), via search summary).
- Web shot simulators model Magnus backspin, a 3.05 m rim with torus collision, and backboard restitution planes. These are marketing-grade pages, not authoritative ([Hardwood Shot Lab](https://app.getsupers.com/sites/hardwood-shot-lab-82/)).

### Inferences
- **Recommended hybrid**, a common pattern consistent with the above:
  1. **Shot resolution is gameplay-first.** The server rolls make/miss from timing, release, contest and ratings. It then **solves an arc**: pick an entry angle (e.g. 45–50 degrees) and solve launch velocity analytically to hit either the rim center (make) or a chosen miss point (front rim, back rim, side).
  2. The server replicates `{release time, release position, launch velocity, spin, outcome seed}` once. Every client evaluates the identical closed-form trajectory, so it is effectively deterministic and needs no per-tick replication.
  3. **Rim and backboard:** a custom contact model (rim as a torus or a ring of spheres, backboard as a plane with restitution about 0.6–0.8, plus spin-to-tangential coupling) is driven deterministically from the seed. This is scripted "physics-looking" bounces that land in predetermined rebound zones, which also lets the rebounding/boxing-out system know where the ball will come down.
  4. **Loose balls and deflections:** hand the ball to Chaos (CCD on, sub-stepping, server-authoritative, Resimulation or plain replicated movement with interpolation). Re-acquire it with a catch or gather montage and attach it back to the ball bone.
  5. **Passes:** analytic arcs or lines with lead targeting. Interceptions are tested against the analytic path rather than physics.
- This avoids cross-platform Chaos non-determinism on the moments that decide scores, while keeping emergent physics for scrambles.

### Gaps
- I found no Epic doc on Chaos CCD or sub-stepping settings specific to small fast balls in 5.9.
- I found no published talk on how 2K or EA network or simulate the ball. The rim/backboard parameter values above are illustrative inferences, not sourced.
- The Physics docs page content came via a search summary, and I did not read the full text.

## 6. Animation data: sourcing basketball mocap, licensing, and how many animations a 2K-style game needs

### Takeaway
Off-the-shelf basketball mocap is **thin**: Fab packs have only 3–21 clips each, and CMU has 14 dribble/shot trials. GASP's 500+ general locomotion animations (Fab) cover off-ball movement, but basketball-specific content (dribble moves, shots, layups, dunks, defense, contact) almost certainly needs **your own capture**. That means an inertial suit (Rokoko about $2.3k+ / Xsens quote-only) or markerless video capture (Move.ai, Rokoko Vision, Plask, DeepMotion; paid tiers needed for commercial use). For scale, NBA 2K25 reports about **9,000** animations (1,500 dribble, 1,100 signature shots), and FIFA 22 added **4,000+**.

### Cited Findings
**Fab / marketplaces**
- **Basketball Anim Pack (Jane Gintsar)**: 21 animations covering dribbling, shooting, passing and defense, plus reactions, referee signals and fans ([Fab listing](https://www.fab.com/listings/fb26bb7e-5362-499b-b07b-eb6efdbf67b1?lang=en); [Epic forum product thread](https://forums.unrealengine.com/t/jane-gintsar-basketball-anim-pack/2711019)).
- **Basketball Animation Pack (Ailive)**: 5 mocap animations on UE5 Manny, with fingers. Includes in-place dribble, one-hand dribble, fake shot and free throw ([Fab listing](https://www.fab.com/listings/e3010509-8edd-4e24-9578-0e694cb4bb03)).
- **Araz Creates Basketball Emotes**: 3 emote-only mocap animations ([Epic forum](https://forums.unrealengine.com/t/araz-creates-basketball-emotes-mocap-motion-capture-animation-collection/2636937)). There is also a generic "Sport Animations" listing ([Fab](https://www.fab.com/listings/0149a068-428d-4738-8e87-9c960fcf12c6?lang=en)).
- **Free:** Anderson Rohr's "Free mocap pack 09: Basketball" has **23 FBX at 60 fps (~4 min)** and is usable in personal and commercial projects with no attribution required ([Gumroad](https://andersonrohr.gumroad.com/l/mocap_pack9); [80.lv](https://80.lv/articles/get-this-free-pack-of-motion-capture-data-for-creating-basketball-player-animations)). Krikey also hosts a basketball animation library ([Krikey](https://www.krikey.ai/3d-motion-capture-animations-library/basketball)).
- **GASP / Game Animation Sample Pack:** "500+ game-ready animations on Fab", which is general locomotion and traversal, not basketball ([Epic tech blog GASP 5.7](https://www.unrealengine.com/en-US/tech-blog/explore-the-updates-to-the-game-animation-sample-project-in-ue-5-7)).

**Open datasets / Mixamo**
- **CMU Mocap DB** basketball category: 14 trials from Subject 6:
  - forward, backward and sideways dribble
  - 90-degree left and right turns
  - a crossover
  - low through-the-legs
  - crossover plus shot
  - dribble plus shot
  
  ([CMU Graphics Lab](http://mocap.cs.cmu.edu/search.php?maincat=4&subcat=1)).
- **Mixamo:** Adobe staff say characters and animations can be used in any creative project, including commercial ones. **Redistributing raw character or animation files, and training AI models on Mixamo content, are prohibited** ([Adobe Community Mixamo FAQ](https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/td-p/13234775)). Mixamo has little basketball-specific content.

**Markerless video-to-mocap (2026; third-party comparisons, prices conflict)**
- **Rokoko Vision:** free Starter has 30 s/month and FBX export but is **non-commercial**. Paid tiers are Basic about $12/mo, Plus about $28/mo and Pro about $70/mo. Vision is reportedly **single-camera only** now that dual-camera has been dropped.
- **Move.ai:** positioned as the quality leader for multi-camera capture. Pricing is unclear: reported as either unlisted or pay-as-you-go from about $0.012/s, with subscriptions around $99/mo.
- **Plask:** free 15 s/day. Paid pricing is reported inconsistently ($18–30/mo).
- **DeepMotion:** credit-based, and a **paid plan is required for a commercial license** ([3DXDev 2026 comparison](https://3dxdev.com/ai-motion-capture-from-video-in-2026-every-tool-compared/); [Uthana 2026](https://uthana.com/resources/best-ai-motion-capture-tools); [QuickMagic 2026](https://www.quickmagic.ai/Learning/getting-started/Best-AI-Motion-Capture-Tools-2026-Comparison)).
- UE 5.8 reportedly added **single-camera full-body capture** in MetaHuman Animator. It now runs in-editor on Windows, Linux and macOS ([search summary of Epic 5.8 announcement](https://www.unrealengine.com/news/unreal-engine-5-8-is-now-available)). Its quality for fast athletic motion is unverified.

**Suits**
- **Rokoko Smartsuit Pro II:** about **$2,295** per a 2026 comparison. Older sources say $2,500–3,500, and a reseller lists $2,639. Gloves are about $1,795, and software about $240 (Plus) or $600 (Pro) per year.
- **Xsens (Movella) MVN:** **quote-only in 2026**. Third-party estimates range from about $10k to $30k+. Rokoko is reportedly less accurate than Xsens on subtle finger and foot motion ([Rokoko shop](https://www.rokoko.com/shop/smartsuit-pro); [Animost price overview](https://animost.com/industry-updates/motion-capture-suit-price/); [Rokoko: Xsens vs Rokoko](https://www.rokoko.com/insights/xsens-vs-rokoko-honest-motion-capture-comparison-for-creators); [MoCap Online comparison](https://mocaponline.com/blogs/mocap-news/rokoko-vs-xsens-vs-perception-neuron)).
- **FIFA 22 HyperMotion** used Xsens suits on 22 players in full 11v11 matches. EA added its own local positioning system because **inertial capture lacks absolute positioning** ([Xsens blog](https://www.xsens.com/resources/blog/fifa-22-motion-capture)).

**Scale benchmarks**
- **NBA 2K25 (ProPLAY):** about **9,000** reproduced animations, including about **1,500 dribble**, about **1,100 signature shot**, and about **1,300 new off-ball** animations (including about 150 signature motion styles), built from real NBA broadcast footage ([Microsoft Game Dev blog](https://developer.microsoft.com/en-us/games/articles/2024/09/closer-look-at-nba-2k25-proplay-system/)).
- **FIFA 22:** **4,000+ new animations**, about 3x the previous year ([Goal.com](https://www.goal.com/en/news/fifa-22-gameplay-hypermotion-composed-ball-control-new/1jfof69v7he221ds37nkpkh476); [EA HyperMotion page](https://ea.com/games/fifa/fifa-22/hypermotion)).

### Inferences
- **Rough scale for a credible small-team 2K20-style MVP** (inference, not sourced):
  - **~400–600** general locomotion and defense clips (start from the GASP pack; retarget)
  - **~150–300** dribble clips: stationary dribbles, crossovers, between-the-legs, behind-the-back, hesitations, spins, size-ups, each in L and R hands and in walk/jog/sprint variants
  - **~100–200** shooting clips: catch-and-shoot, pull-ups, fades, free throws, and per-archetype release styles
  - **~100–200** finishing clips: layups, floaters, dunks by approach angle and distance bucket, posterizer pairs
  - **~100** contact and reaction clips: bumps, stumbles, blocks and receives
  
  That is roughly **1,000–1,500 total**, an order of magnitude below 2K25's ~9,000.
- Mirroring in the Pose Search schema (Mirror Data Table) roughly halves capture needs for L/R dribble moves.
- **Inertial suits drift in global position.** For basketball's precise court and rim relationships, plan to re-target root paths in cleanup and rely on Motion Warping at runtime. EA's local positioning system is the high-end alternative.
- **Licensing:** prefer self-captured data or Fab/Gumroad packs with explicit commercial terms. Research datasets (e.g. Ubisoft LaFAN1, AMASS) are generally non-commercial. I did **not** verify their licenses in this session.

### Gaps
- The CMU mocap license terms were not on the fetched page, so check mocap.cs.cmu.edu/faqs.
- Fab listing prices and license tiers were not verified.
- ActorCore (Reallusion) basketball content and pricing were not researched.
- Move.ai's "Move One" single-camera product status and pricing in late 2026 were unconfirmed, and Wonder Studio was not researched.
- There are no public numbers for NBA 2K20 specifically. The 2K20 dev blog on NLSC returned HTTP 503.

## 7. Notifies and curves for gameplay timing, montages and slots, layered blends, Animation Budget Allocator, Animation Insights

### Takeaway
Drive gameplay timing from **Anim Notifies, Notify States and curves** in montages (shot release frame, dribble contact, block window). Play skill moves via **montages in slots** on a layered upper-body-over-locomotion graph (GASP injects traversal through a Default Slot). Be careful with MM notify filtering. Control cost with the **Animation Budget Allocator** (`a.Budget.*` cvars, `USkeletalMeshComponentBudgeted`) and profile with **Animation Insights / Rewind Debugger / Unreal Insights**.

### Cited Findings
- **MM notify behavior:** the Motion Matching node can **filter notifies** (Should Filter Notifies, Notify Recency Time Out default 0.2 s) to avoid duplicate firing on pose jumps. **Notify States are not filtered** ([Epic docs: Motion Matching](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- MM-specific notify states can **Block Transition** (lock a clip during a dribble move), **Exclude From Database**, or override cost biases ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- GASP injects traversal montages through a **Default Slot** node ([Epic docs: GASP](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)).
- Root-motion modes (from Everything / Montages Only) force the anim graph onto the **game thread** ([Epic docs: Root Motion](https://dev.epicgames.com/documentation/en-us/unreal-engine/root-motion-in-unreal-engine)).
- **Animation Budget Allocator setup:** enable the plugin, set the Mesh **Component Class** to **`SkeletalMeshComponentBudgeted`** (C++: `SetDefaultSubobjectClass<USkeletalMeshComponentBudgeted>(ACharacter::MeshComponentName)`), enable Auto Calculate Significance and Auto Register, and call **Enable Animation Budget** on BeginPlay ([Epic docs: Animation Budget Allocator](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine)).
- **Budget cvars:**
  - **`a.Budget.BudgetMs`** has a default of **1.0** ms of game-thread work, minimum above 0.1. It can be scaled per View Distance Quality (1.0/1.5/2.0/2.5).
  - Interpolation cvars: `a.Budget.InterpolationMaxRate` (6), `a.Budget.MaxInterpolatedComponents` (16), `a.Budget.MaxTickRate` (10), `a.Budget.MinQuality` (0.0).
  - Debug: `a.Budget.Enabled` and `a.Budget.Debug.Enabled`.
  
  ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine)).
- **Significance flags** via `SetComponentSignificance`: `bNeverSkip`, `bTickEvenIfNotRendered`, `bAllowReducedWork`, `bForceInterpolate`. The stat overlay is **Stat > Advanced > AnimationBudgetAllocator**. The header is `Engine\Plugins\Runtime\AnimationBudgetAllocator\Source\AnimationBudgetAllocator\Public\IAnimationBudgetAllocator.h` ([Epic docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine)).
- **Profiling:** Rewind Debugger plus the Animation Insights plugin for MM selection ([Epic docs: MM Debugging](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-debugging-in-unreal-engine)). Unreal Insights with **stat named events** gives per-character anim timer breakdowns ([Epic forum perf analysis](https://forums.unrealengine.com/t/state-machine-vs-motion-matching-demo-performance-analysis-share/2721152)).
- UE 5.8 adds experimental Sequencer animation mixing with mixers for AnimBP slots (cinematic replays, not gameplay) ([search summary of 5.8 release notes](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-8-release-notes)).

### Inferences
- **Graph layout per player:**
  1. Pose Search MM (lower and full body) plus Pose History.
  2. Then Orientation/Stride Warping.
  3. Then a **Layered Blend per Bone** from `spine_01` (or a blend profile) taking an **"UpperBody/Dribble" slot**, so dribble moves play over legs driven by locomotion MM.
  4. Then a **"FullBody" slot** for shots, layups and dunks (root-motion montages plus Motion Warping).
  5. Then a Control Rig pass: foot placement, hand-to-ball IK, look-at toward the ball or opponent.
- **Timing data:**
  - Put the shot **release frame** as a notify plus a `ReleaseWindow` curve (for green/late/early timing). The server uses montage time, not client frame events, so timing stays authoritative.
  - **Dribble contact** goes in Notify States (not filtered by MM) or in curves sampled each tick.
- Mark the user-controlled player and the ball handler `bNeverSkip`, and let off-ball AI players interpolate under the budget allocator.

### Gaps
- Pose Search cvars (`a.MotionMatching.*`) were not listed on the docs pages fetched.
- There is no official Epic guidance on montage-slot layering with MM in a sports context.
- The behavior of Anim Notifies under Animation Budget Allocator throttling (skipped ticks) was not covered in the docs fetched. Verify that critical gameplay notifies aren't lost on throttled meshes.

## 8. Public talks and papers on sports and motion-matching animation, and how they apply

### Takeaway
The lineage runs from **Ubisoft's Motion Matching** (Clavet, GDC 2016, first shipped in For Honor) to **Learned Motion Matching** (Holden et al., SIGGRAPH 2020, up to ~30x memory savings) and on to **EA's FIFA 22 HyperMotion** (ML from 22-player 11v11 Xsens capture, 8.7M frames, 4,000+ animations) and **NBA 2K25's ProPLAY** (broadcast-footage-to-animation, about 9,000 animations). UE's Pose Search implements the classic, non-learned MM. Sports studios disclose results and marketing, not algorithms. NBA 2K20/21 ran all non-dribble movement through a "motion engine" while dribbling stayed scripted-transition based until 2K25.

### Cited Findings
- **Simon Clavet, "Motion Matching and The Road to Next-Gen Animation"**, GDC 2016 (Ubisoft Montreal) ([GDC Vault](https://www.gdcvault.com/play/1022985/Motion-Matching-and-The-Road)).
  - The basic method searches all mocap every frame for the best-matching frame and transitions to it, removing most manual transition work for walk, run, stop and turn ([GamingBolt](https://gamingbolt.com/ubisoft-introduces-the-next-generation-of-animation-at-gdc)).
  - Ubisoft says **For Honor** was the first game to use it ([Ubisoft news](https://news.ubisoft.com/en-us/article/27176jslYNMPt7vBfCaRQ1)).
- **Learned Motion Matching** (Holden, Kanoun, Perepichka, Popa; Ubisoft La Forge, SIGGRAPH 2020) replaces each MM stage with learned networks. It removes the need to keep animation data and matching metadata in memory while preserving MM quality. Ubisoft cites up to **30x** memory reduction for specific queries, and said it was not yet integrated in a shipped game as of the Far Cry 6 interview ([Ubisoft La Forge: Introducing LMM](https://www.ubisoft.com/en-us/studio/laforge/news/6xXL85Q3bF2vEj76xmnmIu/introducing-learned-motion-matching); [Ubisoft news](https://news.ubisoft.com/en-us/article/27176jslYNMPt7vBfCaRQ1)).
- **DReCon** (Bergamin, Clavet, Holden, Forbes; ACM TOG 2019) covers data-driven responsive control of physics-based characters, i.e. MM plus a physics/RL controller ([Ubisoft La Forge](https://www.ubisoft.com/en-us/studio/laforge/news/VjEIwquaIyEZZSw5RZI0V/drecon-datadriven-responsive-control-of-physicsbased-characters)).
- **EA FIFA 22 HyperMotion:**
  - 22 pros in Xsens suits playing full 11v11 matches, with EA's local positioning system compensating for inertial capture's lack of absolute position ([Xsens blog](https://www.xsens.com/resources/blog/fifa-22-motion-capture)).
  - An ML algorithm learned from **8.7M frames** (one outlet says 7.8M) and generates animations in real time.
  - **4,000+ new animations**.
  - Limited to PS5, Xbox Series X|S and Stadia; not on the PC version ([EA HyperMotion](https://ea.com/games/fifa/fifa-22/hypermotion); [FourFourTwo](https://www.fourfourtwo.com/us/features/fifa-22-what-is-hypermotion); [TweakTown](https://www.tweaktown.com/news/80507/fifa-22-uses-machine-learning-for-ultra-realism-on-xbox-series-ps5/index.html)).
- **NBA 2K motion tech:**
  - In NBA 2K21, "All non-dribbling movement from on-ball defense, to off-ball offense and defense is run by our motion engine which is in its third year of development" ([PlayStation Blog, Oct 2020](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)). This implies the motion engine began around NBA 2K19, so 2K20 is its second year (inference).
  - For NBA 2K25: "In every previous version of NBA 2K, dribble movement was managed by manually programmed, pre-scripted animation transitions from a library of motion-captured movements". ProPLAY now "generates dynamic motion from real-world NBA footage" ([NBA 2K25 Courtside Report](https://nba.2k.com/2k25/courtside-report/gameplay/)). Totals are about 9,000 animations: 1,500 dribble, 1,100 signature shots, 1,300 off-ball ([Microsoft Game Dev blog](https://developer.microsoft.com/en-us/games/articles/2024/09/closer-look-at-nba-2k25-proplay-system/)).
  - The article does not mention motion matching or ML by name ([Microsoft Game Dev blog](https://developer.microsoft.com/en-us/games/articles/2024/09/closer-look-at-nba-2k25-proplay-system/)).

### Inferences
- **Replicating "2K20 feel"** (the target) means a motion-engine-style, data-driven locomotion and defense layer, which maps to UE Pose Search plus warping. On top of it sits a **scripted dribble-move layer**: deterministic montage transitions between dribble states with authored entry and exit compatibility. 2K20 predates ProPLAY's holistic dribble engine, so a scripted dribble graph is period-accurate and much cheaper.
- UE does not ship Learned Motion Matching. If database memory becomes an issue at the ~1,000–1,500 clip scale, the levers are Choosers, PCAKDTree, Database LOD (sparse vs dense, as shown in GASP) and schema pruning, not LMM.
- EA's and 2K's footage-to-animation pipelines suggest markerless capture (Q6) is a viable cheap source for reference and blocking, with suit capture for hero moves.

### Gaps
- No Visual Concepts GDC talk on the NBA 2K motion engine or dribble system was found. Only marketing and dev-blog material exists.
- The NBA 2K20 gameplay dev blog (Mike Wang, NLSC mirror) returned HTTP 503, so 2K20-specific system details (motion styles, size-ups, bump system) are unsourced here.
- I did not locate EA's technical (GDC/SIGGRAPH) presentation on HyperMotion's ML model architecture.
- Holden's LMM paper itself was not fetched. The 30x figure comes from a Ubisoft interview.
