# UE5 gameplay architecture for a 5v5 basketball sim (NBA 2K20-style), as of December 2026

Scope: abilities/attributes (GAS), input, AI, cameras, UI, audio, networking, project structure/performance, and existing basketball templates. Research date: 2026-12-15. Notes on sourcing: official Epic pages that are JS-rendered or 403'd were read through search snippets or partial fetches, and this is flagged where it matters. Items marked "unverified" in Inferences are practitioner knowledge that this session did not re-confirm against a source.

## Q0. Which UE version is current (December 2026), and what is the engine roadmap context?

### Takeaway
UE 5.9 shipped on December 10, 2026 and is the latest release. Epic calls it the last major UE5 release before UE6. UE 5.8 (June 2026) is the more battle-tested baseline. UE6 is in development, with early access reported for late 2027 and a reported shift toward Verse. A new basketball project should start on 5.8 or 5.9 and keep C++ and data assets engine-agnostic where it can.

### Cited Findings
- Wikipedia lists UE 5.9 as the stable release, dated December 10, 2026. The cited reference is titled "Unreal Engine 5.9 is now available." — [Wikipedia: Unreal Engine 5](https://en.wikipedia.org/wiki/Unreal_Engine_5)
- Other coverage of the 5.9 release:
  - GameDev.net and Epic's own X post announce the release. — [GameDev.net](https://gamedev.net/news/7673-unreal-engine-59-is-now-available/); [Unreal Engine on X](https://x.com/UnrealEngine/status/2131063610181087325)
  - Headline features are Unreal Assistant (connects coding agents to the editor), Unreal Canvas (experimental asset generation), an expanded Unreal MCP, and an experimental Web target (WebAssembly/WebGPU). — [VideoCardz](https://videocardz.com/newz/unreal-engine-5-9-released-games-can-now-run-directly-in-web-browsers); [80.lv](https://80.lv/articles/unreal-engine-5-9-is-here-with-ai-tools-browser-builds-new-license)
- 80.lv reports a new EULA that allows distributing engine source with projects. It also reports Epic calling 5.9 "the last major release before Unreal Engine 6." — [80.lv](https://80.lv/articles/unreal-engine-5-9-is-here-with-ai-tools-browser-builds-new-license)
- Conflict on release status: one search summary of preview-era coverage (November 2026) said the full 5.9 release was planned for 2027. This is contradicted by the December 10 release coverage above. — [Digital Production 5.9 Preview](https://digitalproduction.com/2026/11/16/unreal-engine-5-9-preview-agents-canvas-and-a-browser-sized-ambition/)
- UE 5.8 release and timing:
  - Epic's 5.8 announcement (June 2026) said 5.8 was "the last planned major Unreal Engine 5 release on our roadmap as we ramp up work on UE6." 5.9 was evidently added after that statement. — [Epic: UE 5.8 is now available](https://www.unrealengine.com/news/unreal-engine-5-8-is-now-available) (via search snippet; page returned 403)
  - Strafe says 5.8 launched on the State of Unreal day, June 17, 2026. — [Strafe](https://www.strafe.com/news/read/state-of-unreal-2026-all-the-key-takeaways-from-the-epic-keynote/)
- State of Unreal 2026 (Unreal Fest Chicago, June 17, 2026), from outlet reports:
  - UE6 will combine UE5's AAA tooling with the Fortnite-built pipeline.
  - Early access is reported for late 2027 (one outlet's report, not an Epic commitment).
  - Outlets report Verse becoming the primary gameplay language, with C++ kept for low-level code.
  - Sources: [Strafe](https://www.strafe.com/news/read/state-of-unreal-2026-all-the-key-takeaways-from-the-epic-keynote/); [Epic: The Road to UE6](https://www.epicgames.com/site/news/unreal-fest-chicago-the-road-to-unreal-engine-6) (403; snippet only)
- UE 5.8 maturity changes relevant to an arena game:
  - MegaLights is "production ready."
  - Lumen Lite (irradiance fields with probe occlusion, the new "Medium" GI, about 2x faster than Lumen High) is still Beta.
  - MetaHuman Crowd is Experimental.
  - Source: [Tom Looman: UE 5.8 Performance Highlights](https://tomlooman.com/unreal-engine-5-8-performance-highlights/)

### Inferences
- For a project starting in December 2026, use UE 5.8 or 5.9:
  - 5.9 adds little gameplay-framework change; its notes are mostly fixes plus new experimental UI, animation and Mass items.
  - Pin one engine version and avoid features Epic has signaled it will drop (see Gameplay Cameras below).
- Because UE6 is coming with a Verse-first direction, keep core basketball simulation logic in plain C++ modules and data assets, decoupled from Blueprint graphs. That limits future migration cost.

### Gaps
- I could not read Epic's official "Road to UE6" post (403), so the Verse/Blueprint plans and UE6 timing come from secondhand reporting.
- I found no official UE5-to-UE6 migration guarantees.

---

## Q1. Gameplay Ability System (GAS): ratings, badges, stamina, actions, prediction, Lyra usage, and when it's overkill

### Takeaway
GAS fits a basketball sim's needs well:
- Ratings are Attributes.
- Badges and hot zones are Infinite/Duration GameplayEffects with tag requirements.
- Stamina is an Attribute with cost and regen GEs.
- Shoot, pass, dribble move, steal and block are GameplayAbilities with LocalPredicted execution.

Its prediction has hard limits: it cannot predict GE removal, periodic GEs or percentage changes, and multipliers stack additively. Lyra's architecture is the reference layout, but Lyra puts the ASC on the PlayerState, which is a poor match for 10 persistent athletes that humans and AI swap control of.

### Cited Findings
**Prediction scope**
- What GAS predicts on the client:
  - ability activation
  - animation montages
  - Attribute changes
  - GameplayTag application
  - GameplayCue spawning
  - RootMotionSource movement
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- What it does not predict, or predicts poorly:
  - It "cannot predict the removal of GameplayEffects."
  - Periodic GEs cannot be predicted.
  - Cooldowns have GE latency-reconciliation issues.
  - "Prediction has trouble with percentage changes."
  - In the sample project, a projectile spawn and a meteor spawn are not predicted, though the animation and targeting are.
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- tranek's documentation targets UE 5.3; older branches are unsupported. Treat specifics as pre-5.4 behavior unless re-verified. — [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)

**Net execution and instancing policies**
- Net execution policies:
  - Local Only: runs on the owning client only; for cosmetic abilities.
  - Local Predicted: the client activates first and the server corrects mispredictions.
  - Server Only: typical for passives.
  - Server Initiated: rarely used.
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- Predicted activation flow: the client generates a prediction key and calls `CallServerTryActivateAbility()`. The server answers `ClientActivateAbilitySucceed()` or `ClientActivateAbilityFailed()`; failure undoes predicted changes. Cost and cooldown commits are predicted if the key is valid at commit time. — [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- Instancing policies:
  - Instanced Per Actor: reused, the most common choice; variables must be reset manually.
  - Instanced Per Execution: fresh instance each activation, slower.
  - Non-Instanced: runs on the CDO; fastest, but cannot hold state or bind AbilityTask delegates.
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- Ability batching with `FScopedServerAbilityRPCBatcher` merges the activate, TargetData and end RPCs into one RPC. It is C++ only, is enabled by overriding `ShouldDoServerAbilityRPCBatch()`, and only works for abilities activated by handle. TargetData is the recommended way to pass arbitrary client data to the server. — [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)

**ASC replication modes and placement**
- Replication modes:
  - Full: single-player.
  - Mixed: player-controlled actors. GEs go to the owning client only; tags and cues go to everyone.
  - Minimal: AI actors. GEs are never replicated.
  - Mixed requires the OwnerActor's Owner to be the Controller, so Pawns need `SetOwner()`.
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- ASC on the PlayerState suits respawning heroes that keep their state. Two costs:
  - PlayerState NetUpdateFrequency defaults "very low", which causes perceived lag; tranek recommends Adaptive Network Update Frequency.
  - Initialization differs by placement. Pawn ASC: `PossessedBy()` on the server, `AcknowledgePossession()` on the client. PlayerState ASC: `OnRep_PlayerState()` on the client.
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)

**Attributes and GameplayEffects**
- Attribute values:
  - BaseValue is the permanent value; Instant GEs change it.
  - CurrentValue is BaseValue plus temporary Duration/Infinite modifiers.
  - Meta attributes (for example Damage) are temporary placeholders.
  - `PreAttributeChange()` clamps CurrentValue for queries but does not permanently change modifiers.
  - `PostGameplayEffectExecute()` runs only after Instant-GE BaseValue changes (where the sample subtracts damage and clamps stamina).
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- Modifier aggregation is `((Base + Add) * Multiply) / Divide`. Multiply and Divide modifiers are summed before being applied, so stacked multipliers give unexpected results; true compounding requires engine changes. — [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- Modifier types: Scalable Float, Attribute Based, Custom Calculation Class (MMC), Set By Caller. Stacking applies only to Duration/Infinite GEs, either Aggregate by Source or Aggregate by Target. — [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- Cost and cooldown GEs:
  - Cost GEs should be Instant and predictable, so avoid ExecutionCalculations; use MMCs for complex costs.
  - Cooldown GEs are Duration GEs that grant a unique tag. One GE can be reused across abilities via SetByCaller and overrides of `GetCooldownTags()`/`ApplyCooldown()`.
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- Ability tag fields: Cancel Abilities with Tag, Block Abilities with Tag, Activation Blocked Tags, Activation Required Tags. Ability tags are not replicated. — [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- Gameplay Cues:
  - Replicated cues are multicast RPCs, capped at 2 identical cue RPCs per net update.
  - `ExecuteGameplayCueLocal` and related calls run client-only and suit impacts.
  - Source: [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)
- tranek recommends plain floats on items rather than AttributeSets or ASCs for items that change hands. That is relevant to the ball: don't give the ball an ASC. — [tranek GASDocumentation](https://github.com/tranek/GASDocumentation)

**Lyra's usage**
- Ownership and global management:
  - `ULyraAbilitySystemComponent` lives on `ALyraPlayerState`, for humans and bots alike.
  - `ALyraGameState` implements game phases as abilities.
  - `ULyraGlobalAbilitySystem` grants or removes abilities and effects across all registered ASCs.
  - Source: [Epic: Abilities in Lyra](https://dev.epicgames.com/documentation/en-us/unreal-engine/abilities-in-lyra-in-unreal-engine)
- Where abilities come from:
  - `ULyraAbilitySet` is a Data Asset of abilities, effects and attribute sets, with `FLyraAbilitySet_GrantedHandles` for removal.
  - `ULyraPawnData` lists Ability Sets and is referenced by `ULyraExperienceDefinition`.
  - `UGameFeatureAction_AddAbilities` grants sets when a Game Feature activates.
  - `ULyraEquipmentDefinition` can also grant sets.
  - Source: [Epic: Abilities in Lyra](https://dev.epicgames.com/documentation/en-us/unreal-engine/abilities-in-lyra-in-unreal-engine)
- Lyra activation policies:
  - OnSpawn
  - OnInputTriggered: once per press
  - WhileInputActive: continuous while the Input Tag is held
- Lyra activation groups: Independent, Exclusive Replaceable, Exclusive Blocking.
- Abilities are bound by Input Tag rather than numeric input IDs. `ULyraAbilityTagRelationshipMapping` adds block/cancel/required rules.
- Source: [Epic: Abilities in Lyra](https://dev.epicgames.com/documentation/en-us/unreal-engine/abilities-in-lyra-in-unreal-engine)
- Lyra attributes and damage:
  - `ULyraHealthSet`: Health, MaxHealth, Healing, Damage. Health is "hidden from modifiers" and only changes through executions.
  - `ULyraCombatSet`: BaseDamage, BaseHeal.
  - `ULyraDamageExecution` combines attributes with attenuation logic.
  - Source: [Epic: Abilities in Lyra](https://dev.epicgames.com/documentation/en-us/unreal-engine/abilities-in-lyra-in-unreal-engine)
- Lyra pitfalls Epic calls out:
  - Abilities granted to the PlayerState don't activate until a Pawn is possessed, even with OnSpawn.
  - WhileInputActive combined with Retrigger Instanced Ability "could spam activation."
  - Pawn init can happen out of order, so `UPawnExtensionComponent` gates grants.
  - Source: [Epic: Abilities in Lyra](https://dev.epicgames.com/documentation/en-us/unreal-engine/abilities-in-lyra-in-unreal-engine)
- 5.9 GAS fixes: stackable GEs with Overflow Effects no longer trigger overflow on first application (also `bDenyOverflowApplication`), and looping GameplayCues no longer persist after their GE is removed. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)

### Inferences
**Proposed basketball GAS model**
- ASC placement: put the ASC on each athlete Character, not on the PlayerState.
  - A basketball user "switches" between 5 athletes, and ratings belong to the athlete, not the human.
  - On each control switch, call `SetOwner()` with the controlling PlayerController so Mixed replication reaches that client.
  - Use Minimal for AI-controlled athletes in online play, per tranek's Mixed/Minimal guidance.
  - Character-hosted ASCs also avoid the low PlayerState NetUpdateFrequency.
- Attribute sets, split by domain:
  - `UBBShootingSet`: Close, Mid, Three, FT, ShotIQ.
  - `UBBPlaymakingSet`: BallHandle, PassAccuracy, SpeedWithBall.
  - `UBBDefenseSet`: PerimeterD, InteriorD, Steal, Block, LateralQuickness.
  - `UBBPhysicalSet`: Speed, Accel, Strength, Vertical, Stamina, MaxStamina.
  - Use the 0–99 scale as BaseValue, initialized from a DataTable or Data Asset roster row via an init GE.
- Badges:
  - Model each badge tier as an Infinite GE that grants a tag (e.g. `Badge.Shooting.Deadeye.Gold`) and, optionally, modifiers gated by Ongoing Tag Requirements (e.g. only while `State.Shot.Contested`).
  - Prefer reading badge tags inside a custom `UGameplayEffectExecutionCalculation` (for example `UBBShotResolveExecution`) that computes make probability. Avoid stacking Multiply modifiers, because GAS sums multipliers.
- Hot/cold zones, momentum and "takeover": Duration or Infinite GEs keyed by court-zone tags.
- Stamina:
  - Drain through a cost GE on sprint/dribble-move abilities (Instant, predicted).
  - Regen through a periodic GE, which is not predicted. That is acceptable if the client shows a smoothed value and the server is authoritative.
  - Avoid gameplay logic that relies on predicted GE removal.
- Actions as abilities:
  - Each of GA_Shoot, GA_DribbleMove_*, GA_Pass, GA_Steal, GA_Block, GA_Post, GA_Screen is an Instanced Per Actor, LocalPredicted ability.
  - Use montages for prediction; root motion can come from montage or RootMotionSource.
  - Blocking tags enforce exclusivity, for example `State.Shooting` blocks Pass.
  - Use Lyra-style activation groups: shooting and passing are Exclusive Replaceable; dribble moves are Independent but tag-gated.
- Shot ability flow:
  - GA_Shoot runs a hold task (unverified this session: `UAbilityTask_WaitInputRelease`, which reports TimeHeld).
  - Compute the release-timing delta against the animation's release frame, measured in local sim time.
  - Send it as TargetData in the batched activation RPC. The server runs the resolve execution with its own copy of ratings, badges and contest state, then validates timing plausibility (see Networking).
- Ball and possession: keep these outside GAS as a replicated ball actor plus a possession component. Use GAS events (`SendGameplayEventToActor`) for catch, steal and block outcomes.

**When GAS is overkill**
- For offline-only play with simple rating lookups and no stacking buffs, plain C++ components, DataTables and a hand-written state machine are simpler.
- GAS's value is in replication and prediction, tag-driven exclusivity and data-driven effects.
- The cost is boilerplate, PlayerState/Pawn init-order complexity (which Lyra had to work around) and the prediction limits listed above.

### Gaps
- I did not verify that tranek's UE 5.3-era claims still hold in 5.8/5.9. The 5.9 notes show GAS bug fixes, not architecture changes.
- I did not confirm the exact current signature of `UAbilityTask_WaitInputRelease`/`WaitInputPress`.
- I did not check whether Epic shipped any new GAS prediction features (for example predicted GE removal) in 5.4–5.9.
- I did not research the Lyra Game Feature plugin folder layout (ShooterCore and similar); the official abilities page doesn't describe it.

---

## Q2. Enhanced Input: right-stick gestures, buffering, shot-release timing, triggers/modifiers, haptics

### Takeaway
Enhanced Input supplies the basics: Input Actions, Mapping Contexts, Triggers (Hold, Tap, Pulse, Chorded, Combo) and Modifiers (DeadZone, Swizzle, Negate, Scalar). It does not supply gesture recognition or sub-frame timestamps:
- Events are processed once per frame.
- Started and Completed land on different frames.
- Very short taps can be missed at low frame rates.

Pro-stick gestures and frame-accurate shot timing therefore need a custom layer. Read the raw 2D stick axis into a ring buffer every frame and classify flicks, holds, rotations and double-taps relative to camera and basket. DualSense adaptive triggers need third-party plugins.

### Cited Findings
- The Enhanced Input overview documents the Input Actions, Mapping Context, Modifiers and Triggers model. — [Epic: Enhanced Input](https://dev.epicgames.com/documentation/en-us/unreal-engine/enhanced-input-in-unreal-engine)
- The DeadZone modifier remaps values in LowerThreshold→UpperThreshold to 0→1. — [Epic: EnhancedInput API](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Plugins/EnhancedInput)
- A third-party reference lists the DeadZone types (Axial, Radial, UnscaledRadial) and the triggers: Hold, Hold and Release, Tap, Repeated Tap, Chorded Action, and Combo (Beta), where Combo requires "ComboActions completed in order within TimeToPressKey windows". Not official; verify in `InputTriggers.h`. — [skills.sh ue-input-system](https://skills.sh/quodsoler/unreal-engine-skills/ue-input-system)
- Timed triggers derive from `UInputTriggerTimedBase`. — [Epic API: UInputTriggerTimedBase](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/EnhancedInput/UInputTriggerTimedBase)
- `FInputActionInstance` elapsed time is "the total time the action has been evaluating triggering (Ongoing & Triggered)". That is a duration, not an absolute timestamp. — [UE 4.27 API: GetElapsedTime](https://docs.unrealengine.com/4.27/en-US/API/Plugins/EnhancedInput/FInputActionInstance/GetElapsedTime/index.html)
- Frame-rate dependence:
  - Enhanced Input events fire when the engine processes input, "once per frame." Buffered frames, FPS caps and display latency add delay on top. — [Forum: Enhanced input triggers independent of frame rate?](https://forums.unrealengine.com/t/enhanced-input-triggers-independent-of-frame-rate/2676466)
  - A user report says there is always a 1-frame gap between Started and Completed, and that fast taps can be missed entirely at low FPS. — [Forum: Enhanced Input can miss short button presses](https://forums.unrealengine.com/t/enhanced-input-can-miss-short-button-presses-will-not-execute/2627414)
- Chorded actions need a separate modifier action plus a Chorded Action trigger. Users call rebinding them cumbersome, and a 2026 thread complains about the lack of native chord/modifier inputs. — [Forum: lack of chord/modifier inputs](https://forums.unrealengine.com/t/the-lack-of-chord-modifier-inputs-in-enhanced-input-is-wild/2857297)
- In UE 5.9, CommonUI and Input Routing (Beta): "activatable widgets change which Enhanced Input modes are active." This matters for switching between gameplay contexts and menus. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
- Haptics and DualSense:
  - A forum user says that since 5.2 the engine supports trigger force feedback and resistance on capable controllers, but plugins are still needed to send the commands. — [Forum: Native DualSense support in 5.2](https://forums.unrealengine.com/t/native-dualsense-support-now-that-5-2-supports-trigger-feedback/1247215)
  - SenseCore: adaptive triggers, rumble forwarded to UE force feedback, USB PCM haptics; UE 5.4–5.8, Windows and macOS. — [Forum: SenseCore](https://forums.unrealengine.com/t/vladislav-demianchenko-sensecore-dualsense-support-for-unreal-engine-5/2837541)
  - Adaptive Pad: per-trigger effect nodes (Feedback, Slope, Click, Vibration, Galloping, Machine); Win64 only, UE 5.6–5.8. — [Forum: Adaptive Pad](https://forums.unrealengine.com/t/altercode-adaptive-pad-adaptive-triggers-gyro-haptics-and-lights/2852079)
  - Valoto Middleware DualSense/DualShock (UE 5.2–5.8): native Force Feedback integration, audio haptics over USB and Bluetooth. You must call `UpdateOutput` before native force feedback. — [Forum: Middleware DualSense](https://forums.unrealengine.com/t/middleware-dualsense-dualshock-for-unreal-engine-5-2-5-8-audio-bluetooth/2549742?page=7)
- Unity's Input System exposes per-event timestamps, which Unreal's Enhanced Input lacks per the forum discussion above. That makes it a useful design reference for a custom layer. — [DEV Community: Unity Input System frame-rate independence](https://dev.to/clpsplug/how-the-unitys-new-input-system-liberates-the-input-detection-from-frame-rate-17k6)

### Inferences
**Gesture layer ("pro stick")**
- Bind one Input Action (`IA_ProStick`, Axis2D, Radial DeadZone) with Triggers set to none, so it fires every frame while non-zero.
- Feed a `UBBStickGestureComponent` that keeps the last ~300–500 ms of (sim time, vec2) samples.
- Before classifying, rotate the stick vector into court space using camera yaw, then into basket-relative space (toward/away/left/right of the rim). 2K-style moves are basket- and ball-handler-relative.
- Classification rules (thresholds to be tuned):
  - Flick: magnitude goes from below 0.3 to above 0.9 and back to center within N ms.
  - Hold: above 0.9 for at least M ms in one sector.
  - Rotate: angular sweep above 180° within a window.
  - Double-tap direction: two flicks in the same sector within a window.
- Emit Gameplay Events or Gameplay Tags (e.g. `Input.Gesture.Flick.Back`) that activate GAS abilities, mirroring Lyra's Input Tag approach.

**Input buffering**
- Keep a small intent queue: the last gesture and button presses, each with a timestamp and expiry of about 100–200 ms.
- Abilities consume the queue when they become activatable, for example a pass queued during a dribble-move recovery.
- Enhanced Input Combo triggers are frame-based and Beta, so a custom buffer is more controllable.

**Shot-release timing**
- Grade against simulation frames, not wall-clock.
- At a locked 60 fps the granularity is 16.7 ms, which aligns with how NBA 2K grades release in frame windows.
- To reduce the up-to-1-frame quantization error, high-frequency platform input could be sampled, but Unreal doesn't expose this natively (see Gap).
- Lock framerate and minimize buffered frames for consistent timing.

**Haptics**
- Use `UForceFeedbackEffect` and `ClientPlayForceFeedback` for rumble (made baskets, contact).
- Gate DualSense trigger resistance (for example the shot meter "tension") behind a plugin interface so Xbox and PC builds degrade gracefully.

### Gaps
- I found no verified Unreal-native API for sub-frame input timestamps. Whether `FSlateApplication` or raw device messages carry usable timestamps on consoles is unconfirmed.
- I did not find official documentation for the Combo and Chorded trigger parameters (only third-party).
- I found no reference implementation of 2K-style stick gesture recognition in UE.
- Console (PS5) DualSense support goes through Sony's platform SDK under NDA, which is not covered by public sources.

---

## Q3. AI: StateTree vs Behavior Trees, EQS, Smart Objects, perception, utility, team "coach" AI, spacing, avoidance

### Takeaway
StateTree is production-ready (since 5.1) and is Epic's forward direction. It is a hierarchical state machine with BT-style selectors and integrates with Smart Objects and Mass. Behavior Trees remain fully supported and event-driven.

For basketball, use a two-tier design:
- A team-level "coach" brain on the server-side GameState/TeamInfo picks the play or set, assigns roles and target spots, and scores spacing.
- Per-athlete StateTrees (or BTs) execute the assignments with EQS-style scoring.

With 10 agents on a flat court, avoidance cost is trivial. Use Detour Crowd (navmesh-aware) or, likely better, custom steering. Don't mix RVO and Detour.

### Cited Findings
- StateTree became production-ready in UE 5.1, which also extended it beyond AI. — [Epic Roadmap: Production-Ready StateTree](https://portal.productboard.com/epicgames/1-unreal-engine-public-roadmap/c/863-production-ready-statetree)
- StateTree concepts:
  - "a general-purpose hierarchical state machine that combines the Selectors from behavior trees with States and Transitions."
  - Enter Conditions; Tasks run concurrently while a state is active; Transitions are evaluated leaf to root.
  - Evaluators, Global Tasks, Parameters and property binding.
  - Blueprint bases: `UStateTreeTaskBlueprintBase`, `UStateTreeEvaluatorBlueprintBase`, `UStateTreeConditionBlueprintBase`.
  - State machines "commit" to a state, whereas BTs keep re-evaluating.
  - Source: [Epic: Overview of State Tree](https://dev.epicgames.com/documentation/unreal-engine/overview-of-state-tree-in-unreal-engine)
- Epic's Smart Object examples use StateTree, with context covering both the Smart Object and the using Actor, and child states for "Reaching" and "Using." — [Epic: Overview of State Tree](https://dev.epicgames.com/documentation/unreal-engine/overview-of-state-tree-in-unreal-engine)
- Behavior Trees are event-driven, to avoid per-frame work. — [Epic: Behavior Tree Overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/behavior-tree-in-unreal-engine---overview)
- Community guidance: StateTree for AI with crisp states, BT where "priority maneuvering is the lifeblood." A StateTree can be run from a BT. — [uhiyama-lab: StateTree Basics](https://uhiyama-lab.com/en/notes/ue/statetree-basics/)
- A forum benchmark (UE 5.7) tested StateTree as a BT replacement at 100–400 NPCs. Results are anecdotal and not official. — [Forum: StateTree Performance vs BehaviorTree](https://forums.unrealengine.com/t/statetree-performance-vs-behaviortree/2705328)
- UE 5.9 StateTree changes: runtime reporting of state/task completion status, and a forced transition that skips entry-condition checks. Other coverage mentions a graph view and editing StateTrees from Blueprint/Python. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US) (via search summary)
- UE 5.9 "Unreal Animation Framework (Experimental)" lists "Motion Matching, Choosers, State Tree, Montages, and Layer Stacks rebuilt on the new runtime." — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
- Other 5.9 AI and debugging additions: `UNavigationSystemV1::GetSupportedAgentNames()`, the experimental `DebugDraw` plugin (shader-based debug shapes), and `UE_VLOG_WORLDTEXT` for Visual Logger. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
- Avoidance:
  - Epic's docs: RVO and Detour Crowd "work independently and should be used exclusively in your project."
  - RVO lives in CharacterMovement, ignores the navmesh, and can push agents "out of bounds."
  - Detour Crowd (via the DetourCrowd AI Controller / `UCrowdFollowingComponent`) is more configurable: sampling patterns, max agents, radius.
  - Source: [Epic: Using Avoidance with the Navigation System](https://dev.epicgames.com/documentation/unreal-engine/using-avoidance-with-the-navigation-system-in-unreal-engine)
- The crowd manager "respects navmesh for all steering and avoidance updates, but it's slower than AvoidanceManager solution (RVO, cares only about agents)." — [Epic API: FCrowdAvoidanceConfig](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/AIModule/FCrowdAvoidanceConfig)
- Older community reports say Detour is fine for a few agents but struggles with hundreds, and that `UCrowdFollowingComponent` replaces PathFollowing+RVO. UE4-era. — [Forum: Detour crowds vs RVO](https://forums.unrealengine.com/t/detour-crowds-vs-rvo-avoidance/313908)
- Mass updates:
  - 5.8: Mass Signals moved into core; entities can be created off the game thread; processor scheduling was reworked. — [Tom Looman](https://tomlooman.com/unreal-engine-5-8-performance-highlights/)
  - 5.9 (Experimental): a Mass Characters plugin ("replicated character support to the Mass entity framework"), and new movement traits `USpringMovementTrait`, `UTrajectoryTrait`, `UTrajectoryMovementTrait`. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)

### Inferences
**Team AI architecture**
- `UBBTeamCoachSubsystem` (server, one per team) runs at about 5–10 Hz. It:
  - picks an offensive set or play (pick-and-roll, horns, iso, motion) or a defensive scheme (man, zone, switch/hedge/drop)
  - assigns roles: ball handler, screener, roll man, spacers, cutters; defensive matchups and help duties
  - publishes per-athlete "assignments": a target spot or path, a role tag, and a priority
- The coach can itself be a StateTree using Evaluators that gather the game situation (shot clock, score, fouls, matchups). Alternatively, use a utility scorer that ranks plays from scouting data.
- Each athlete AIController runs a StateTree:
  - Root states: Offense (OnBall, OffBall), Defense (OnBall, Help, Rebound), Transition, DeadBall.
  - Tasks execute assignments.
  - Evaluators expose ball position, defender proximity and the assigned spot.
  - StateTree's "commit" semantics suit animation-locked actions (a dribble move shouldn't re-select mid-move).
  - BT would also work; StateTree is preferred for its future-proofing and Mass/Smart Object alignment.
- Spacing:
  - Precompute a court grid (for example 0.5–1 m cells over the half court) and use the canonical 5-out/4-out spots as anchors.
  - Score candidate spots each coach tick: distance to the assigned anchor, separation from teammates, openness relative to defenders, passing-lane clearness, and shooter hot zones.
  - This can be done in EQS, but a custom C++ grid scorer is cheaper and deterministic. EQS is best for prototyping and debugging (the EQS testing pawn).
- Smart Objects are a reasonable fit for court interaction points such as screen spots, post positions or inbound spots, but they are optional.
- AI Perception (sight/hearing) is largely unnecessary: every athlete "knows" the full court state. Simulate reaction time and attention by delaying or noising inputs (for example a ratings-driven reaction delay) rather than with perception senses.
- Utility AI:
  - On-ball decisions (shoot, drive, pass target, reset) map naturally to a utility scorer driven by ratings, tendencies and openness.
  - Implement it as a StateTree Task/Evaluator or a plain C++ scorer.
  - Unverified this session: newer StateTree versions (5.5+) reportedly added utility-based child selection with "considerations"; confirm in-engine.
- Steering:
  - With 10 agents, use custom steering on top of CharacterMovement/Mover: arrive, separation, and "defensive shuffle" that keeps facing the ball handler. Body contact (bumps, screens) is a gameplay system, not generic avoidance.
  - If using navmesh pathing, pick Detour Crowd and disable RVO (don't mix).

### Gaps
- I found no public UE sports-AI reference project (basketball or soccer) using StateTree.
- I found no GDC or Unreal Fest talks on basketball team AI in this session.
- I could not confirm StateTree utility-selection features in 5.8/5.9 from official notes.
- I found no official StateTree vs BT benchmarks.

---

## Q4. Cameras: Gameplay Cameras plugin status, Camera Modifiers, broadcast-style sports cameras

### Takeaway
Avoid Gameplay Cameras for a new production. It is still Experimental in 5.8, and in September 2026 an Epic forum responder said the plugin is "no longer in development," with no new features or bug fixes and eventual deprecation in UE 6.x.

Build the broadcast camera on the stable core instead:
- `APlayerCameraManager`, overriding `UpdateViewTarget`/`UpdateCamera`.
- Stacked `UCameraModifier` subclasses for shake, zoom-on-shot and replay offsets.
- A custom spring/critically damped rail solver for side-tracking ("2K cam") and lead framing.
- `UCineCameraComponent` for replays and cutscenes.

### Cited Findings
- On September 21, 2026, Zhi Kang Shao replied on the Epic forums (the only response to the thread): "The Gameplay Cameras plugin is unfortunately no longer in development." Further points from the reply:
  - There will be no new features and no action on bug reports.
  - The plugin will go through a deprecation path "far into the future" in a UE 6.x version.
  - He points to the State of Unreal 2026 presentation for context.
  - The original poster notes the plugin is marked Experimental in 5.8.
  - Source: [Forum: Future Plans for the Gameplay Camera System?](https://forums.unrealengine.com/t/future-plans-for-the-gameplay-camera-system/2843198)
- Plugin architecture: a Camera Director (Blueprint, Single, or State Tree) selects active Camera Rigs. — [Epic: Gameplay Camera System Overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/gameplay-camera-system-overview); [Epic API: GameplayCameras](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GameplayCameras)
- Forum users report limitations:
  - The main blend stack doesn't support layered "action" rigs over a base rig. — [Forum: Montage-like Action Cameras](https://forums.unrealengine.com/t/gameplay-camera-system-how-to-implement-montage-like-action-cameras/2717870)
  - The State Tree director "needs some attention."
  - A rig breakage was reported in 5.6. — [Forum: Gameplay Camera Rig broken in 5.6?](https://forums.unrealengine.com/t/gameplay-camera-rig-broken-in-5-6/2550183)
- Earlier third-party guides projected the plugin reaching Beta or production around 5.7–5.9. The September 2026 staff reply supersedes these projections. — [StraySpark: Gameplay Cameras in 5.7](https://www.strayspark.studio/blog/gameplay-cameras-plugin-ue5-7-production-guide)
- Several third-party camera plugins target 5.8 and build on Gameplay Cameras (Agentic Gameplay Camera, Gimbal). They inherit its deprecation risk. — [Forum: Insodimension Agentic Gameplay Camera](https://forums.unrealengine.com/t/insodimension-agentic-gameplay-camera-ai-tools-c/2841171); [Forum: Gimbal](https://forums.unrealengine.com/t/pixelfoundry-studio-gimbal-gameplay-camera-presets-python-authoring/2767326)
- 5.9 fixed a Gameplay Cameras bug where the `DebugCameraController` on the cheat manager was ignored. Maintenance fixes are still trickling in. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)

### Inferences
**Broadcast camera design (all core-engine, stable APIs)**
- Pick the view mode in `ABBPlayerCameraManager::UpdateViewTarget`: Broadcast/2K, Side High, Baseline, Player-lock, Replay.
- Broadcast or side camera:
  - The camera rides a virtual rail parallel to the sideline at fixed height and distance.
  - Its X position tracks a weighted focus point: ball (for example 0.6), ball-handler velocity lead (0.2), and the centroid of the 10 players (0.2).
  - Clamp it to rail limits and smooth with a critically damped spring, with separate X and Z stiffness.
- Lead framing: offset the focus toward the attacking basket, proportional to ball velocity and possession direction.
- FOV/zoom: zoom out with player spread (bounding box of the 10 players) and zoom in on half-court sets.
- Transitions: on change of possession, ease X across the court over about 0.5–1 s to avoid whip pans.
- `UCameraModifier` stack:
  - shot-follow (slight tilt toward the rim during ball flight)
  - dunk punch-in
  - `UCameraShakeBase` impacts
  - replay offset
- Keep camera logic client-local (cameras aren't replicated), driven by replicated or interpolated game state.
- If a data-driven graph is wanted, StateTree (production) can drive camera mode selection directly, which replicates the "StateTree director" idea without the Gameplay Cameras plugin.

### Gaps
- I couldn't confirm Zhi Kang Shao's role at Epic from the thread page itself. He is the only replier, and the thread is credible but not an official release-notes statement.
- The State of Unreal camera content wasn't accessible.
- I found no public UE broadcast-sports camera sample.

---

## Q5. UI: CommonUI, UMG, MVVM, shot meter, world vs screen space, gamepad-first menus

### Takeaway
Use CommonUI for gamepad-first menu stacks and input routing; the 5.9 notes call out "Common UI and Input Routing" as Beta. Use UMG for in-game HUD elements. Use the MVVM/Viewmodel plugin ("UMG View Models and In-World Widgets", Experimental in 5.9) to bind HUD and menus to game state, accepting its experimental label.

Implement the shot meter as a screen-space widget positioned each frame by projecting the shooter's bone or socket location, not as a world-space `UWidgetComponent`. This avoids scaling, aliasing and occlusion problems at broadcast camera distances.

### Cited Findings
- UE 5.9, Common UI and Input Routing (Beta): "activatable widgets change which Enhanced Input modes are active" as they activate and deactivate. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
- UE 5.9, UMG View Models and In-World Widgets (Experimental): view models "declared on a parent widget class are now available to child Widget Blueprints." — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
- UE 5.9 CommonUI fix: "Deferred `ActiveInputConfig` cache write until `ApplyUIInputConfig` commits" (stuck mouse capture), gated by `CommonUI.DeferInputConfigCacheUntilCommit` (default true). — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)

### Inferences
**Recommended UI stack (class names from practitioner knowledge, unverified this session)**
- CommonUI: `UCommonActivatableWidget` screens pushed onto `UCommonActivatableWidgetStack` layers (Game, GameMenu, Menu, Modal), following Lyra's `UPrimaryGameLayout` pattern.
- Use `UCommonButtonBase` plus platform-aware input action glyphs from CommonUI's controller data assets for gamepad-first navigation.
- Viewmodels: `UMVVMViewModelBase` with FieldNotify properties for the scorebug (score, clock, shot clock, fouls, timeouts), player stamina and badges.
- Shot meter:
  - Each frame, call `ProjectWorldLocationToScreen` on the shooter's head or hand socket and offset in screen space.
  - Drive the fill from the shot ability's normalized timing (0..1 toward the release window), not a timer in the widget.
  - Render via a material (radial or bar) with a dynamic material instance parameter for cheap per-frame updates.
  - Hide it for other users' athletes online.
- World-space widgets (`UWidgetComponent` in World space) suit diegetic elements such as the arena jumbotron or player name tags in replays. Screen-space is better for gameplay-critical readability.

### Gaps
- I did not retrieve the official CommonUI or MVVM docs this session, so their current maturity labels beyond the 5.9 note headings are unverified.
- I found no shot-meter-specific UE tutorial or sample.

---

## Q6. Audio: MetaSounds, Audio Modulation, dynamic crowd, commentary/barks

### Takeaway
UE provides the building blocks: MetaSounds procedural graphs, the Audio Modulation plugin (control buses and mixes), Sound Classes and Submixes. There is no off-the-shelf sports crowd or commentary system in-engine.

Build a custom game-event-driven "crowd director" that drives modulation buses, and a commentary system that stitches lines by context. Third-party commentary tools and sports-audio literature exist as references.

### Cited Findings
- An Epic blog round-up of GameSoundCon talks covers MetaSounds graphs built from "a limited set of source assets" with post-processing. — [Unreal Engine blog: GameSoundCon tips](https://www.unrealengine.com/blog/get-game-audio-tips-from-our-favorite-talks-at-gamesoundcon)
- A UE forum/Fab listing describes "Sports Commentary" by Tony Malon as a tool for building "TV-style commentary systems and announcers." — [Forum: Tony Malon - Sports Commentary](https://forums.unrealengine.com/t/tony-malon-sports-commentary/2837091)
- The book Game Audio Implementation has a chapter, "Advanced: Sports Dialogue and Crowds," on syncing speech, crowd, camera and graphic overlays in sports games. — [O'Reilly: Game Audio Implementation, Ch. 11](https://www.oreilly.com/library/view/game-audio-implementation/9781317679455/xhtml/Ch011.xhtml)
- EA has published an article on sports game-day audio engineering. — [EA: Engineering game day sounds behind EA SPORTS](https://www.ea.com/en-us/news/engineering-game-day-sounds-behind-ea-sports)
- Crowd sample libraries "metadata tagged and ready for Unreal" exist on the UE forums and Fab. — [Forum: 344 SFX Football Crowd](https://forums.unrealengine.com/t/344-sfx-football-crowd/2850318)

### Inferences
**Crowd director**
- A world subsystem listens to game events: score margin, run, clutch time, made three, dunk, block, foul, home/away possession.
- It maintains "excitement" and "tension" scalars and writes them to Audio Modulation Control Buses.
- A MetaSound crowd source crossfades layered loops (murmur, anticipation, roar) by bus value and triggers one-shots (cheer, groan, "DE-FENSE" chant) with randomization.
- Use Quartz or MetaSound triggers to time chants. Keep crowd audio client-local, driven by replicated events.

**Commentary**
- Use a data-driven line database (DataTable) keyed by event type plus context tags (player name, stat milestone, clutch).
- A priority/interrupt queue arbitrates lines: play-by-play preempts color, and stale lines expire after about 1–2 s.
- Stitching: a carrier phrase plus a player-name insert, recorded with consistent prosody in "intro/mid/end" variants.
- Use Sound Concurrency and Submix ducking for the crowd under commentary.

### Gaps
- I didn't retrieve official MetaSounds or Audio Modulation docs this session, so plugin class names (for example `USoundControlBus`) and current maturity are unverified.
- I found no UE-specific sports commentary architecture write-up from a shipped title.
- I didn't verify details of the "Sports Commentary" tool.

---

## Q7. Networking: Iris, Network Prediction, Mover, authority models, shot timing fairness, rollback, dedicated servers, EOS, latency

### Takeaway
Recommended baseline for online 1v1 up to 5v5:
- Server-authoritative dedicated servers.
- Client-predicted movement of the locally controlled athlete:
  - CharacterMovementComponent, which is stable, or
  - Mover with the NetworkPrediction liaison, which is still Experimental in 5.8.
- GAS LocalPredicted actions.
- Shot timing graded on the client from local frame-timing data, sent as TargetData, and validated or bounded by the server.
- Iris for replication (reported production-ready around 5.7/5.8, but opt-in).

Full-world rollback is possible with ChaosMover (whole-physics-world resimulation) but is experimental. Ten players plus a ball and animation-driven contact make full rollback costly and risky.

EOS gives free lobbies, sessions, P2P relay, voice and accounts. It does not give dedicated-server hosting or a full ticket-based matchmaker; that needs a third party.

### Cited Findings
**Iris (Epic Japan DevDays 2026 slides)**
- Data-oriented, batched per connection.
- The summary calls Iris "production-ready" in 5.8. The version timeline is garbled: "Production-Ready" appears near 5.7, there is a "5.8 Beta" entry, and `bUseIris` was removed in 5.8.
- Opt-in per module: call `SetupIrisSupport()` in `*.Build.cs` and set `net.Iris.UseIrisReplication=1`.
- Filtering via `NetObjectFilter`, including the `NetObjectGridWorldLocFilter` spatial filter.
- Prioritizers via `NetObjectPrioritizerDefinitions`. Absolute priorities are used and NetPriority is ignored for PlayerState.
- The push model (Beta) requires the `_WITH_PARAMS_FAST` lifetime macros with `bIsPushBased`, because plain `DOREPLIFETIME` silently disables push.
- Use `FIrisFastArraySerializer`. Arrays over 64 elements share ChangeMask bits.
- Iris changes RPC ordering and timing.
- **"Replay works only with legacy replication."**
- Source: [Epic Games Japan DevDays 26: Iris and Mover Networking](https://www.docswell.com/s/EpicGamesJapan/KR8M99-DayDays26-Iris-And-Mover-Networking)

**Mover (same slides)**
- Status: Experimental and not enabled by default.
- Backend liaisons:
  - Standalone: no network sync.
  - NetworkPrediction: uses NPP; closer to CMC.
  - ChaosMover: whole-physics-world rollback/resimulation, for physics-simulation titles.
- CMC vs Mover+NPP:
  - CMC sends input plus result; Mover sends multiplexed input only, which is more loss-tolerant.
  - CMC applies server corrections; Mover rolls back and resimulates.
  - Simulated proxies can interpolate or forward-predict; Epic prefers Interpolated.
- Fixed vs Independent tick policy: Fixed adds input buffering latency and uses group rollback; Independent does single-actor rollback.
- Settings: `TickInputSendCount` (default 6), `TickInterpolationBufferMS`, and `np.Smoothing.Disable`. Attach the camera to a child of the smoothed mesh.
- Source: [Epic Games Japan DevDays 26](https://www.docswell.com/s/EpicGamesJapan/KR8M99-DayDays26-Iris-And-Mover-Networking)

**Mover and NPP in release notes and forums**
- The UE 5.8 notes list Mover and Network Prediction changes without a Beta label, describe work toward leaving Experimental, and say Network Prediction gained Iris replication support while staying compatible with non-Iris replication. — [UE 5.8 Release Notes](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-8-release-notes) (via search summary)
- Conflict: a third-party blog claims Mover is Beta in 5.8. Official sources and Epic's slides say Experimental. — [StraySpark 5.8 preview](https://www.strayspark.studio/blog/unreal-engine-5-8-preview-indie-features-2026)
- An Epic team comment before release called 5.8 a step toward Beta, focused on locking down the API and data format. — [Forum: next steps for Chaos Mover](https://forums.unrealengine.com/t/question-about-the-next-steps-for-chaos-mover/2743117)
- UE 5.9 Mover: added `bIgnoreBaseAttachedActors` to `UCommonLegacyMovementSettings`, still labeled experimental. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)

**Other engine networking**
- UE 5.8: Iris network handler components can run in parallel per connection, and `NET_ANALYTICS_MULTITHREADING` is on by default. Networked physics cut replication overhead for Input/State properties. — [Tom Looman](https://tomlooman.com/unreal-engine-5-8-performance-highlights/)
- UE 5.9 networking: `net.SupportsListenServers` cvar; dual-stack servers bind a single socket when `net.DisableIPv6=0`. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
- Epic maintains a Networked Physics overview doc; not read in detail this session. — [Epic: Networked Physics Overview](https://dev.epicgames.com/documentation/unreal-engine/networked-physics-overview)

**What other sports games do**
- Rocket League's networked physics is covered in the GDC 2018 talk "It IS Rocket Science!" by Jared Cone. — [GDC Vault](https://www.gdcvault.com/play/1024972/); [Game Developer](https://gamedeveloper.com/design/video-the-rocket-science-behind-i-rocket-league-s-i-physics)
- Secondary summaries say Rocket League runs physics at 120 Hz on a fixed timestep (secondary and auto-generated) and rewinds and resimulates the physics scene under a tightly controlled loop. — [glasp summary](https://glasp.co/youtube/ueEmiDM94IE); [UE forum](https://forums.unrealengine.com/t/how-to-make-actor-physics-replication-work-with-medium-ping/131599/12)
- NBA 2K:
  - Players report online shot timing feeling delayed versus offline, and at about 300 ms ping threes are very hard to time. — [Steam: NBA 2K25 input delay](https://steamcommunity.com/app/2878980/discussions/0/601909079151082773/)
  - Community advice is to adapt timing or watch the animation. — [Steam: NBA 2K20 delay when shooting](https://steamcommunity.com/app/1089350/discussions/0/1627412171707355210/)
  - No official 2K netcode description was found.
  - A vendor blog advises releasing slightly early online (commercial source). — [LagoFast](https://www.lagofast.com/en/blog/nba-2k27-lag-and-input-delay/)
- Rollback (GGPO-style input prediction) is standard in fighting games. — [Wikipedia: GGPO](https://en.wikipedia.org/wiki/GGPO)

**EOS**
- Lobbies are "groups of players who share state." Sessions are host-controlled matchmaking, for example server browsing, with P2P or dedicated hosts. — [Epic: Lobbies Interface](https://dev.epicgames.com/documentation/en-us/unreal-engine/lobbies-interface-in-unreal-engine); [Epic: OSS Session Interface](https://dev.epicgames.com/documentation/en-us/unreal-engine/online-subsystem-session-interface-in-unreal-engine)
- The EOS P2P relay handles NAT traversal but is "not intended for use as a dedicated (often called authoritative) game server." — [Edgegap: EOS relays](https://edgegap.com/blog/can-epic-online-services-eos-relays-allow-for-dedicated-server-or-authoritative-server)
- SEGA's Sonic Racing CrossWorlds moved to "ForceRelays" mode at scale. — [EOS: SEGA case study](https://onlineservices.epicgames.com/spotlights/sega-delivers-global-crossplay-in-sonic-racing-crossworlds-with-epic-online-services)
- EOS matchmaking via Sessions/Lobbies is free but "not a full ticket system" and doesn't include server hosting or orchestration. — [AccelByte](https://accelbyte.io/blog/matchmaking-with-dedicated-servers-for-unreal-games); [Edgegap: Lobbies vs Sessions](https://edgegap.com/blog/eos-lobbies-vs-sessions-and-how-to-add-matchmaking)

### Inferences
**Recommended architecture**
- Mode support:
  - Offline: standalone.
  - 1v1 and 5v5 online: dedicated server.
  - A listen-server/P2P mode is acceptable for 1v1 friendlies over the EOS relay, but host advantage is unfair for ranked play.
- Movement:
  - Ship on CMC, which is stable, for the controlled athlete, with root-motion montages for moves.
  - Treat Mover+NPP as a later migration. It is Experimental, and its rollback/resim model is a better fit, but API and data-format lock was still in progress in 5.8.
- Ball:
  - The ball is server-authoritative.
  - While possessed, it is attached to the handler's hand socket; dribbles are animation-driven and cosmetic, with no physics.
  - When in flight (shot or pass), the server computes a deterministic parametric trajectory (launch params plus make/miss outcome and rim-interaction script) and replicates the launch params once. Clients simulate the same arc locally, so there is no continuous physics sync.
  - This "outcome-first, then animate" approach sidesteps physics rollback.
- Shot fairness:
  - The client measures press/release in its own local simulation frames, relative to the shot animation's release frame. This is latency-free, because the shot animation starts locally via GAS LocalPredicted.
  - The client sends `{abilityPredictionKey, releaseFrameOffset, contestSnapshotId}` as TargetData.
  - The server accepts the timing if it is consistent with the server-observed activation time ± RTT jitter bounds, and rejects implausible values.
  - The server computes contest from its own world state, optionally rewound by about RTT/2 (lag compensation), and computes make probability via a GAS execution.
  - This favors the shooter, similar to "favor the shooter" in shooters. The defender's contest is judged at the shooter's perceived time.
  - Pros: no perceived input delay. Cons: cheating surface; mitigate by server bounds checks and by grading only discrete windows.
- Steals and blocks: resolve server-side with a small lag-compensation rewind of the ball-handler hand or ball position. Accept occasional "I clearly blocked that" complaints, which are endemic to the genre.
- Rollback feasibility:
  - Full GGPO-style rollback of 10 animated characters plus ball is heavy (animation pose evaluation per resim frame).
  - Only plausible with a fixed-tick, deterministic, data-oriented sim (for example Mover+NPP Fixed tick with group rollback, or ChaosMover whole-world resim), both experimental.
  - Not recommended for v1.
- Iris:
  - Adopt Iris for new code, using push model with the `_FAST` macros and absolute prioritizers.
  - Iris breaks the built-in DemoNetDriver replay ("replay works only with legacy replication"). Instant replays and highlights should therefore use a custom client-side recorder: a ring buffer of transforms, animation state, ball params and events. That is cheaper and works offline too.
- Latency expectations (unverified estimates): aim for about 50 ms RTT on regional dedicated servers. Beyond about 100–150 ms, timing-based mechanics degrade noticeably, consistent with 2K player reports at about 300 ms.
- Services:
  - EOS: Connect/Auth, Lobbies (party and pre-game), Sessions (dedicated-server registration), Voice, Stats/Leaderboards, Achievements, Sanctions, Anti-Cheat.
  - Add a hosting/orchestration plus matchmaking vendor (Edgegap, AccelByte, AWS GameLift or similar) for ranked 5v5.

### Gaps
- I found no official statement of Iris's exact production-ready version (5.7 vs 5.8); the slides are ambiguous.
- I found no documentation on whether Iris supports replays as of 5.9.
- I found no official NBA 2K or EA (FIFA/FC, Madden) netcode descriptions, and no GDC talk on basketball netcode.
- I found no measured latency tolerances for timing-based sports mechanics.
- I didn't verify current EOS pricing, quotas or Anti-Cheat platform coverage.

---

## Q8. Project structure and performance: C++/Blueprint split, Game Features, data-driven design, save games, 60 fps, Nanite/Lumen, crowds

### Takeaway
Follow Lyra's modular pattern:
- a core C++ game module
- Experiences and Pawn Data as Data Assets
- Game Feature plugins for modes (Exhibition, Career, Online)
- Gameplay Tags everywhere

Keep the simulation (ratings, shot resolution, AI scoring, possession) in C++. Use Blueprint and data assets for content and tuning.

Rendering for a fixed indoor arena at 60 fps:
- Consider static or baked lighting, or Lumen Lite (Beta in 5.8), over full Lumen.
- MegaLights (production-ready in 5.8) suits arena light rigs.
- Nanite for static arena geometry.
- Crowds as instanced vertex-animated meshes (AnimToTexture) or experimental MetaHuman Crowds / Mass instanced skinned meshes.

### Cited Findings
- Lyra data flow: Experience → Pawn Data → Ability Sets, and Game Feature Actions grant abilities on activation. — [Epic: Abilities in Lyra](https://dev.epicgames.com/documentation/en-us/unreal-engine/abilities-in-lyra-in-unreal-engine)
- Lyra is Epic's learning resource for UE5 frameworks. — [Epic: Lyra Sample Game](https://dev.epicgames.com/documentation/en-us/unreal-engine/lyra-sample-game-in-unreal-engine)
- UE 5.8 rendering:
  - MegaLights is production-ready and stops tracing extra rays outside penumbras, saving about 0.3–1 ms on console.
  - Lumen Lite is Beta, about 2x faster than Lumen High, and the default for current-gen handhelds.
  - Nanite skinned meshes gained WPO Disable Distance and Disallow Nanite options.
  - Source: [Tom Looman](https://tomlooman.com/unreal-engine-5-8-performance-highlights/)
- One article says MegaLights in 5.8 targets 60 FPS on PS5/Xbox Series X|S. This is a secondary source. — [Seeles: UE 5.8](https://www.seeles.ai/resources/blogs/unreal-engine-5-8-ai-game-development-workflow)
- The 5.8 notes add `a.budget.*` CVars for the Animation Budget Allocator plugin. — [Tom Looman](https://tomlooman.com/unreal-engine-5-8-performance-highlights/)
- UE 5.9 Web target (experimental) doesn't support Nanite, virtual shadow maps or hardware ray tracing. — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
- Crowds:
  - MetaHuman Crowds (Collections, Instances, Mass Spawner) are Experimental in 5.8. — [Epic: MetaHuman Crowds](https://dev.epicgames.com/documentation/metahuman/metahuman-crowds-in-unreal-engine)
  - The AnimToTexture plugin (from CitySample) bakes animation into vertex-animation textures for instanced crowds. Users report version-specific breakage (works in 5.1; a 5.3 "failed" error). — [Forum: AnimToTexture tutorial](https://forums.unrealengine.com/t/community-tutorial-animtotexture-plugin-how-to-use-it-to-make-vertex-animation-textures-for-crowds/746648)
  - The Animation Sharing plugin (since 4.22) is suggested for dense crowds. — [Forum: Efficient crowd simulation](https://forums.unrealengine.com/t/efficient-crowd-simulation/131514)
  - UE 5.9 (Experimental): "Mass representation supports layered animation on instanced skinned meshes." — [UE 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
  - Commercial VAT crowd tools: Vertexcraft, Ultimate Crowd Renderer (MetaHuman support claimed), and JBernardic Vertex Animation Toolkit. — [Forum: Vertexcraft](https://forums.unrealengine.com/t/filipetessaro-vertexcraft-vertex-animation-baker-and-gpu-crowds-that-walk-and-fight/2861149); [Forum: Ultimate Crowd Renderer](https://forums.unrealengine.com/t/devpxsl-studios-ultimate-crowd-renderer-gpu-vertex-animation-system/2846211)
- 2K PC context: a 2K25 thread reports online frame-rate inconsistency and a 60 FPS cap. — [Steam: NBA 2K25 thread](https://steamcommunity.com/app/2878980/discussions/0/595140603083264639)

### Inferences
**Module and plugin layout**
- C++ modules:
  - `BBCore`: types, tags, ratings structs
  - `BBGameplay`: GAS sets, abilities, executions, possession, rules (shot/game/foul clocks, violations)
  - `BBAI`: coach subsystem, StateTree tasks, spacing grid
  - `BBPresentation`: cameras, commentary, crowd director
  - `BBUI`: CommonUI and viewmodels
  - `BBOnline`: EOS, matchmaking glue
- Game Feature plugins per mode (`GF_Exhibition`, `GF_Online5v5`, `GF_Practice`) inject abilities, input contexts and UI via Game Feature Actions, as Lyra does.

**Data-driven design**
- `UPrimaryDataAsset`s for Athlete (ratings, tendencies, badges, animation package), Team, Play (spot sequences and roles), Badge (GE plus tier thresholds), Arena.
- DataTables or CSV for bulk roster import.
- Gameplay Tags for states, roles, badges, zones and events.
- Save games: `USaveGame` subclasses plus `UGameplayStatics::AsyncSaveGameToSlot` for settings, rosters and career. Use versioned structs and keep online-authoritative data server-side.

**Blueprint vs C++**
- Blueprints for ability glue (montage selection, cues), UI, and presentation.
- C++ for anything per-frame across 10 athletes (gesture recognition, spacing scorer, shot resolution), and anything that must be deterministic or validated server-side.
- This also hedges against UE6's reported Verse shift.

**60 fps arena budget**
- The arena is static and the lighting rig fixed, so baked lighting (GPU Lightmass) plus reflection captures is the cheapest high-quality option.
- Lumen Lite or Lumen is warranted only if dynamic lighting changes (pyrotechnics, dimming) are core.
- MegaLights fits many spot/area lights over the court.
- Nanite for stands, seats and architecture.
- Ten hero characters with cloth/hair need LODs and the Animation Budget Allocator for bench and crowd. Hero athletes should stay at full update rate.
- Use Virtual Shadow Maps or tuned CSM, and TSR at a dynamic resolution target for 60 fps.

**Crowd**
- Use VAT instanced static meshes (AnimToTexture or a commercial baker) for about 10k+ seats, with a few animation clips (sit idle, cheer, stand, boo) driven by the crowd director's excitement value via per-instance custom data.
- Use near-court skeletal "hero fans" and the bench with Animation Sharing or Budget Allocator.
- MetaHuman Crowds and Mass instanced skinned meshes are experimental; evaluate them, but don't depend on them.

### Gaps
- I didn't retrieve official docs on Game Features, Data Assets/Asset Manager or SaveGame this session; class names above are practitioner knowledge.
- I found no measured performance figures for a 10-character arena scene in UE 5.8/5.9.
- I didn't confirm the status of the Animation Sharing plugin in 5.8/5.9.
- I didn't verify AnimToTexture compatibility in 5.8/5.9.

---

## Q9. Existing UE basketball/sports templates and what to learn from them

### Takeaway
No serious open-source UE basketball simulation exists. What's available:
- small marketplace templates (grab/throw/shoot mechanics)
- an asset pack (court, players without rigs)
- toy GitHub projects

They are useful for court assets and basic ball physics. Their architecture is not a model for a 5v5 sim; Lyra plus the GAS samples are the better architectural references.

### Cited Findings
- Epic Marketplace (now Fab) "Basketball template": grab, drop and throw the ball using two methods; a playable demo for UE4 and UE5. — [Unreal Marketplace: Basketball template](https://www.unrealengine.com/marketplace/en-US/product/basketball-template)
- A reseller page claims the template supports 4.19–4.27 and 5.0–5.7 and has a three-point mini-game and net physics. Prefer the official listing over third-party download sites. — [Unreal Marketplace listing (alt)](https://unrealengine.com/marketplace/en-US/product/56b9625937b441c38aa6d39e61e3529e)
- Fab "Basketball Game Package": court, player equipment and players, with "no rig and animation in the characters" (Mixamo-compatible). — [Fab: Basketball Game Package](https://www.fab.com/listings/1c640465-07a0-4042-b76b-095d9d9691ff)
- GitHub projects:
  - 2D-Hooper: a 2D UE5 basketball click-and-drag shooter. — [GitHub: 2D-Hooper](https://github.com/Davidwk123/2D-Hooper)
  - BasketBall_2026: a UE5 project with a minimal README. — [GitHub: BasketBall_2026](https://github.com/BasketBall-Project-2026/BasketBall_2026)
- The curated list "awesome-unreal-templates-blueprints" covers UE 5.x–5.8 templates, GAS frameworks and more; it is useful for finding GAS and AI starter kits. — [GitHub: awesome-unreal-templates-blueprints](https://github.com/TimothyVang/awesome-unreal-templates-blueprints)

### Inferences
- Learn from the templates: ball pickup/attach patterns, net cloth or physics, and court scale (NBA court 28.65 m × 15.24 m, rim at 3.05 m; general knowledge, not sourced here).
- Don't adopt their gameplay architecture.
- For architecture, use:
  - Lyra (GAS, Experiences, CommonUI, Game Features)
  - tranek's GASShooter/GASDocumentation sample (prediction patterns)
  - Epic's Game Animation Sample for motion-matched locomotion (not researched in this session; see the animation researcher's notes)

### Gaps
- I didn't inspect the template contents or code quality.
- I found no UE soccer, football or hockey sim open-source projects with team AI, though a dedicated search might find some.
- I didn't check Fab for 2026 basketball animation packs (mocap dribble moves).
