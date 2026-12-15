# NBA 2K20: Ball-Handling, Locomotion, Passing, Post Play and Control Scheme (mechanics for an original UE5 reimplementation)

Source-quality legend used throughout:
- **[OFFICIAL]** = Mike Wang (NBA 2K Gameplay Director) 2K20 gameplay blog of Aug 5, 2019, or official patch notes. The original nba.2k.com page could not be fetched. The blog text was read via a full repost on Hoops Gamers (formerly nba2kw.com) and via Game Informer's preview, which paraphrases the same blog.
- **[GUIDE]** = community or press control guides (Hoops Gamers, Magic Game World, Lockercodes). They broadly agree, but they disagree on some inputs.
- **[REVIEW]** = press reviews and impressions.
- **[INFERRED]** = my own reading for implementation purposes. It is not a documented 2K fact.
- Note on naming: 2K's "Courtside Report" brand started with NBA 2K21. The 2K20 equivalent was a single long pre-launch "gameplay blog" (Aug 5, 2019), not a Courtside Report series ([search-result summary referencing Game Informer / 2K coverage](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).

---

## 1. Full default control scheme (PS4 / Xbox One): offense, defense, Pro Stick gestures, modifiers, alternatives

### Takeaway
2K20 uses a two-stick "Pro Stick" layout. The left stick moves the player. The right stick is context-sensitive: flicks are dribble moves, holds are shots and layups, and rotations are spins. Two triggers act as modifiers: R2/RT is sprint plus "escape/explosive" variants, and L2/LT is post-up when held and hard-stop/protect when tapped. Face buttons give three pass types, and tap / double-tap / hold each mean something different. Defense uses L2 for Intense-D, the right stick for hands/contests, Square for steal and Triangle for block.

### Cited Findings
**Core offense, with ball (Xbox / PS4)** [GUIDE]: [Hoops Gamers controls guide](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)
- Left stick: move. Right stick: Pro Stick (dribble moves, shots, passes).
- LT/L2: **hold** = post up. **Quick tap** = dribble move such as a hard stop while driving.
- RT/R2: sprint. It also modifies many advanced moves.
- LB/L1: **tap** = call plays. **Hold** = pick control.
- RB/R1: icon pass.
- A/X: pass. **Hold** = skip pass.
- B/Circle: **tap** = bounce pass. **Double-tap** = flashy pass. **Hold** = receiver control.
- X/Square: shoot. **Tap** = pump fake or hop.
- Y/Triangle: **tap** = overhead (lob) pass. **Double-tap** = alley-oop. **Hold** = lead pass to the basket.
- D-pad: up = HUD, right = Point of Emphasis, left = Offensive Strategies / quick plays, down = substitutions. Back/Touchpad = timeout.
- The Xbox listing for LT is "Post Up (hold) / Dribble Moves (tap/double tap)", and the PS4 listing is "L2 – Post Up (hold) / Dribble Moves (tap)" ([search summary of Gamepur / Magic Game World guides](https://www.gamepur.com/guides/nba-2k20-ps4-xbox-one-controls)). Magic Game World's PS4 page instead labels L2 as "Protect" and "Hard Stop" ([Magic Game World PS4 controls, via search summary](https://www.magicgameworld.com/nba-2k20-ps4-controls/)). These labels are compatible: hold = protect/post, tap = hard stop.

**Shooting / finishing on the Pro Stick** [GUIDE]: [Hoops Gamers](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)
- Jumper: hold Square/X, or **hold** the right stick, then release.
- Layup: **hold** the right stick up while driving. The stick direction picks the finishing hand.
- Floater/runner: hold the right stick down near the rim. Reverse layup: right stick right along the right baseline.
- Euro-step / cradle: a right-stick diagonal while driving, or double-tap shoot with the left stick toward the off hand or ball hand.
- Dunks: R2/RT + right-stick direction. Up = two-hand, left/right = one-hand, down = flashy.
- Pump fake: tap shoot or **flick** the right stick. Hop gather / spin gather: R2/RT or a right-stick rotation.
- Step-through: pump fake, then hold the stick or shoot button before the fake ends. Mid-air adjust: move the right stick in the air.
- Gathers are fully branchable. **Re-deflecting the Pro Stick during takeoff** switches the finish (for example, euro to floater to avoid contact). Gather types: euro, cradle, hop step, spin, plus new half-spin and cross-spin gathers [OFFICIAL]: [Hoops Gamers repost of Wang blog](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)

**Pro Stick gesture grammar (as documented)** [GUIDE]
- **Flick** = push the stick and "release quickly" back to neutral. This triggers discrete dribble moves, post fakes, jabs and pump fakes. No guide gives a millisecond window ([Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more): "release quickly after each stick input but gives no specific millisecond timing").
- **Hold** = keep the stick deflected. This gives jumpers, layups, floaters, post layups, and hands-up on defense.
- **Rotate** = sweep the stick around and "quickly return to neutral". A full rotation from the ball hand around the player's back gives a spin. A quarter-circle from the ball hand toward the hoop gives a half spin ([Magic Game World advanced dribbling](https://www.magicgameworld.com/nba-2k20-advanced-dribbling-guide/)).
- **Double-flick** of the right stick = manual defensive switch (alternative to holding Swap) [OFFICIAL]: [Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **Double-tap** face buttons: B/Circle = flashy pass, Y/Triangle = alley-oop, shoot = euro/cradle (with left-stick direction), B/Circle on defense = flop ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- Stick directions are described relative to **the hoop** ("toward hoop", "away from hoop") and to **the dribbler's hands/body** ("toward ball hand", "toward off hand", "around player's back"), not relative to the screen ([Magic Game World](https://www.magicgameworld.com/nba-2k20-advanced-dribbling-guide/)).

**Defense** [GUIDE]: [Hoops Gamers](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)
- Right stick: hands up / contest / take charge. Hold right stick up = hands up. Hold left/right = deny lanes. Flick up = contest. **Flick down = on-ball steal**.
- LT/L2 (hold near the dribbler) = Intense D / crowd. **LT/L2 + RT/R2 + left stick = fast shuffle**.
- LB/L1: tap = defensive strategies, hold = double team (LB/L1 + teammate button picks the doubler).
- RB/R1 = icon swap. A/X = player swap. B/Circle hold = take charge, double-tap = flop. X/Square = steal (hold near the handler = intentional foul). Y/Triangle = block/rebound. RT/R2 + Y/Triangle = swat block.
- Off-ball: hold LT/L2 near an opponent to box out, bump, deny or engage in the post. Post defense uses LT/L2 + stick for pushes, pulls and disengage. Mash X/Square to dive for loose balls.

**Alternative options**
- Full receiver control (hold B/Circle, steer the receiver with the left stick) must be enabled in controller settings ([Hoops Gamers](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- Shot-meter effects are customizable (green flash / splash / splat) [OFFICIAL]: [Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more).

### Inferences
- [INFERRED] The control language overloads every input in three ways: tap/flick = discrete action, hold = continuous or charged action, double = flashy/advanced variant. A UE5 reimplementation should build one shared input classifier (per button and for the right-stick vector) that emits Tap / DoubleTap / Hold / Flick(dir8) / Rotate(CW/CCW, arcDeg) / DoubleFlick events. Gameplay states (dribbling, triple threat, post, off-ball, defense) then map those events to actions.
- [INFERRED] Pro Stick directions should be computed in a **basket-and-ball-hand-relative frame**. Rotate the stick vector into the player's "attack frame" (forward = toward the hoop) and mirror the lateral axis when the ball is in the left hand. Then "toward ball hand" is always the same logical gesture.
- [INFERRED] Because Rhythm Dribble and Triple-Threat Jab→Pump share the same input, context (dribble live vs triple threat, standing vs moving) decides the move. This is a state-machine dispatch, not a different gesture.

### Gaps
- No official 2K20 controller-layout PDF or in-game control-screen text could be retrieved. All mappings come from community guides. Guides conflict on whether "in-and-out" needs R2/RT (see section 2).
- No documented flick-time window, stick dead-zone, or rotation-angle thresholds (official or community-measured).
- No source found for other control presets (for example, whether shot-stick/Pro Stick behavior could be remapped or dribble moves disabled on the right stick in 2K20 settings).

---

## 2. Dribble moves, size-ups and combos, dribble styles, rating gates

### Takeaway
2K20's headline ball-handling change was a **size-up system**. While standing, each right-stick flick fires one dribble move, and moves chain freely with no pre-scripted combo sequences. The left stick adjusts rhythm and pace. Holding R2/RT turns most moves into "escape" versions that launch the handler with extra burst (the community "speed boost"). Over-dribbling or a mistimed move can cause fumbles or steals. 27 dribble styles (7 generic, 20 NBA signature) and size-up packages change the animations. Pro moves and Pro/Signature size-up packages need 65 OVR + 70 Ball Handle. The fastest escape launch needs 86 Speed With Ball.

### Cited Findings
**Size-up / combo system** [OFFICIAL]
- Standing dribble moves are chained through the size-up mechanic. **Each move is performed one at a time by flicking the Pro Stick. There are no pre-scripted sequences.** Rhythm and pace changes come from the left stick. Over-dribbling or the wrong move at the wrong time can cause fumbles or steals ([Hoops Gamers repost of Wang blog](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- "A new size-up mechanic that lets you chain standing dribble moves by flicking the right analog stick" ([Game Informer preview](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- Gamepur described the result as letting top handlers flow from a hesitation cross-up into a Harden-style fade ([Gamepur, via search summary](https://gamepur.com/?p=9494)).
- New advanced moves for 2K20: behind-the-back wrap escapes, Luka Dončić's fake stepback, stutter chop steps, new shammgods, and the "fake sham hesi" (credited to Will Bynum at the BIG3). Named signature examples: Harden's between-the-legs setups, Kyrie's streetball handles, Iverson's hesi-cross ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- Expanded triple threat: directional jabs, mid-stepovers, shimmies, new first steps [OFFICIAL]: [Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more).

**Move list and gestures** [GUIDE]. Directions are for a right-hand dribbler unless the source states "ball hand / off hand".

| Move | Input (both consoles; R2=RT) | Source |
|---|---|---|
| Rhythm dribble | Right stick toward hoop, quick release | [MGW](https://www.magicgameworld.com/nba-2k20-advanced-dribbling-guide/) |
| In-and-out | R2 + right stick toward hoop (up), quick release | [MGW](https://www.magicgameworld.com/nba-2k20-advanced-dribbling-guide/); [Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more). **Conflict:** [Hoops Gamers controls guide](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons) lists plain "Up = in-and-out" |
| Hesitation (quick) | Flick toward ball hand (right) | MGW; Hoops Gamers |
| Hesitation escape | R2 + flick toward ball hand | MGW; Hoops Gamers |
| Crossover | Flick toward off hand (left) | MGW; Hoops Gamers |
| Crossover escape | R2 + flick toward off hand | MGW |
| Between-the-legs cross | Flick diagonally between the off hand and the player's back (down-left) | MGW; Hoops Gamers |
| Behind-the-back | Flick away from hoop (down) | MGW; Hoops Gamers |
| Stepback (moving) | R2 + flick away from hoop (down) | MGW; Hoops Gamers |
| Spin | Rotate from ball hand around the back (clockwise for a right-hand dribbler), return to neutral | MGW; Hoops Gamers |
| Half spin | Quarter-circle from ball hand to hoop (right→up), return to neutral | MGW; Hoops Gamers |
| Behind-the-back wrap escape | R2 + flick while **standing** | [Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more) |
| Hard stop / stutter | Tap L2 while driving | Hoops Gamers |
| Protect / shield | Hold L2 | Hoops Gamers; MGW PS4 page |
| Sig size-up chains | Standing dribble moves (flicks) in quick succession | Hoops Gamers |
| Triple-threat jab | Flick left/right (hold R2 = hard jab) | MGW |
| TT jab→pump fake | Flick toward hoop | MGW |
| TT pump fake→jab | Flick away from hoop | MGW |
| TT stepback | R2 + flick away from hoop | MGW |
| TT spinout | Rotate, return to neutral | MGW |
| TT with R2 | Hesitation, start-dribble (attack), stepback, spin-out variants. Several need the **left pivot foot established first** | Hoops Gamers (both guides) |

**Dribble styles (27)** [OFFICIAL list; GUIDE position gates]
- Generic: Base, Big, Power, Fundamental, Quick, Slasher, Shifty. Signature: James Harden, LeBron James, Magic Johnson, Kobe Bryant, Jerry West, Dennis Johnson, John Stockton, Allen Iverson, Tim Hardaway, Steve Nash, Jason Kidd, Isiah Thomas, Chris Paul, Damian Lillard, Russell Westbrook, Kyrie Irving, Kemba Walker, Stephen Curry, Paul George, Kawhi Leonard. All are usable when building a MyCAREER handler ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- Position gates in MyPLAYER: Base, Big = any position. Power, Harden, LeBron, Magic, Kobe = PG/SG/SF. Fundamental, Quick, Shifty, and most guard signatures (West, DJ, Stockton, Iverson, Hardaway, Nash, Kidd, Isiah, CP3, Westbrook, Lillard, Kyrie, Kemba, Curry) = PG/SG. Slasher = SG/SF/PF. Paul George, Kawhi = SG/SF/PF ([Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more)).

**Rating gates** [GUIDE]
- Pro dribble moves: **65 OVR + 70 Ball Handle**. Size-up packages: Basic and Normal = any. **Pro and NBA/WNBA Signature size-ups = 65 OVR + 70 Ball Handle** ([Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more)). This is the only 2K20-specific source found for size-up gates.
- **Speed With Ball (SWB) = 70% Speed + 30% Ball Handle** (MyPLAYER derived attribute). Escape-move launch has **3 tiers**. **Tier 3 (fastest) needs 86 SWB.** The Quick First Step badge makes dribble-move launches faster ([Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more); [Lockercodes, via search summary](https://lockercodes.io/nba-2k20/speed-boost-requirements/)).
- **Conflict:** the same Hoops Gamers page says once that 86 **Ball Handle** is needed and elsewhere that 86 **Speed With Ball** is needed. Lockercodes says SWB. A 2K21 guide uses 86 Ball Handle, so the stat may differ by year ([search summary](https://lockercodes.io/nba-2k20/speed-boost-requirements/)).
- (2K21 for contrast: Pro dribble moves unlock at 80 Ball Handle, per a 2K21 guide in the same search results; unverified, label 2K21 only.)

**Reception** [REVIEW]
- Operation Sports' gameplay deep dive said many of the "twitchy" dribble combos used by the iso community were gone. Combos cost more stamina, and moves were more context-based ([Operation Sports deep dive, via search summary; page returned 403](https://www.operationsports.com/nba-2k20-gameplay-deep-dive)).
- Screen Rant: ball handling looks and sometimes feels more authentic, but basic dribbling can make the ball slip from pros' hands without much defensive pressure ([Screen Rant review, via search summary](https://screenrant.com/nba-2k20-review/)). Twinfinite: dribbling "feels natural" and adapts to each player's style ([Twinfinite review, via search summary](https://twinfinite.net/reviews/nba-2k20-review-a-safe-layup/)).

### Inferences
- [INFERRED] The size-up should be built as a **standing-dribble state** in which each flick queues exactly one move. Use a short input buffer so a flick during the move's late frames chains into the next move, and no "combo" asset should exist. A move's blend-out window acts as the cancel/chain window, and the left stick tweaks tempo (rhythm/pace) between moves.
- [INFERRED] R2 works as a **"commit" modifier**: the same gesture with R2 picks an explosive "escape" variant that ends in a forward/lateral launch, with root-motion velocity scaled by the SWB tier (3 tiers) and the Quick First Step badge. Plain flicks are shiftier, lower-commitment moves.
- [INFERRED] Gameplay hooks needed: (a) a per-move ball-security/fumble roll that rises with consecutive moves in a short window ("over-dribbling") and when moving against a defender's correct read; (b) a per-move stamina cost (combos cost more); (c) style/package tables that swap animation sets per gesture but keep gesture→move semantics constant.
- [INFERRED] Ratings gate **access to animation packages** (65 OVR / 70 BH for Pro and Signature) and **launch speed** (SWB tiers), not the existence of base moves. Base moves are available to everyone.

### Gaps
- No complete official list of every 2K20 move/animation name (for example, all sig size-up packages, shammgod variants, and how to trigger the "fake sham hesi" and "fake stepback" exactly).
- No community frame counts or millisecond durations for dribble moves, chain windows, or escape launch speeds.
- The thresholds for SWB tiers 1 and 2 are not stated in text (the chart was an image).
- Whether in-and-out needs R2 is unresolved (guides conflict).

---

## 3. Movement feel: sprint, acceleration, momentum, plant foot, turn radius, responsiveness, stamina

### Takeaway
Officially, 2K20 kept the "Motion Engine" introduced in 2K18, which traded some animation authenticity for stick responsiveness. It added better foot planting, momentum modeling and motion-style variation, with sprint speed and acceleration tuned to real NBA player data. Sprint is a limited resource. Below an energy threshold the stamina bar flashes yellow and the player drops to run speed and tires faster. The community "speed boost" is the R2 + lateral escape move that launches out of a dribble, gated by Speed With Ball. No numeric speeds, turn radii or input-latency measurements could be found.

### Cited Findings
- [OFFICIAL] The 2K20 motion engine builds on 2K18's, which had sacrificed some animation authenticity for responsiveness. 2K20's gains are better foot planting, momentum modeling and motion-style variation. **Sprint speeds and acceleration were tuned against real NBA player data** ([Hoops Gamers repost of Wang blog](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- [OFFICIAL] Players "cut and burst off a stand with better weight" and motion styles separate "a lumbering big" from "a quick guard" ([Game Informer preview](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- [OFFICIAL] **Sprint is a limited resource.** When energy falls below a threshold, a flashing yellow effect appears around the Stamina bar. The player then ramps down to run speed and tires faster, so sprint should be used selectively ([Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)). No numeric threshold was published.
- [OFFICIAL, patch 1.05, Sept 30, 2019] "Widened the speed gap," reducing the speeds of low-rated bigs ([AllPatchNotes 1.05](https://allpatchnotes.com/g/nba-2k20/gameplay-improvements-and-bug-fixes-2)).
- [GUIDE] Speed boost = extra acceleration out of certain dribble moves. Basic trigger: hold R2/RT + push the right stick left or right (that is, crossover/hesitation escapes). The fastest (tier-3) launch needs 86 SWB, and Quick First Step speeds up the launch ([Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more)).
- [GUIDE] Tap L2 while driving = hard stop / stutter, a sudden speed change. Hold L2 = protect/shield ([Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more)).
- [GUIDE] Defensive locomotion: L2 + R2 + left stick = fast shuffle. L2 near the handler = Intense-D crowding ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [REVIEW] Stamina cost of dribbling is "perhaps a bit high," which Operation Sports framed as a balance choice rather than realism ([Operation Sports deep dive, via search summary](https://www.operationsports.com/nba-2k20-gameplay-deep-dive)).
- [OFFICIAL] Defender-side movement interaction: "Read & React" shows an arrow under the ball handler indicating lean/intended direction, visible to defenders at different times based on ability. Correctly cutting off a drive can cause a **stonewall, forced pickup or fumble** ([Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).

### Inferences
- [INFERRED] The locomotion model is a **responsive kinematic controller with animation-matched planting**. Use desired velocity from the left stick, with separate accel/decel curves per motion style and rating. Sharp direction changes go through a plant-foot transition (a foot-phase-aware pivot) instead of an instant velocity snap. In UE5 that maps well to Motion Matching (or distance-matched start/stop/pivot sets) with a velocity-led capsule.
- [INFERRED] Three speed bands are needed: jog/run (default), sprint (R2, drains energy), and a short **burst impulse** from escape moves (rating-tiered). Low energy caps top speed at run and raises drain/fatigue.
- [INFERRED] Stamina should be charged per sprint-second **and** per dribble move, with heavier cost for chained moves.
- [INFERRED] The Read & React arrow means the handler's input intent (lean direction) is exposed to the defense ahead of the move resolving. A reimplementation needs a short intent-telegraph state that defenders can read, with reveal latency based on defender ratings.

### Gaps
- No official or community-measured numbers for top speed (with or without ball), acceleration time, deceleration/plant time, turn radius, or input→animation latency. No community frame-data project for 2K20 locomotion surfaced.
- No numeric stamina drain rates or the "flashing yellow" threshold.
- The exact speed-with-ball vs speed-without-ball difference is not quantified beyond the SWB formula.

---

## 4. Signature and animation-driven locomotion: blending, "canned" vs responsive, body type

### Takeaway
2K20's movement is a hybrid. A stick-driven motion engine (since 2K18) runs on top of large libraries of signature animations: 27 dribble styles, size-up packages and signature moves. Motion style and player archetype (big vs guard) visibly change acceleration and weight. Reviewers mostly called 2K20 dribbling natural, while some noted unearned fumbles and that "twitchy" iso combos had been toned down in favor of context-based moves.

### Cited Findings
- [OFFICIAL] 2K18's motion engine "sacrificed some animation authenticity for responsiveness". 2K20 tries to win back authenticity through foot planting, momentum and motion-style variation ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- [OFFICIAL] Motion styles differentiate player types (lumbering big vs quick guard) ([Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- [OFFICIAL] Gather/finish resolution depends on traffic: forcing a gather into heavy traffic causes "jam-ups," while picking gathers into open space lets players slice through ([Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- [OFFICIAL] Screens were rebuilt so help defenders can navigate around screeners "without getting pulled into animations", an explicit move away from locked "canned" interactions ([Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- [OFFICIAL] Hundreds of new in-air collisions, hard fouls, grab blocks and swats in the paint. Off-ball collisions were reworked ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- [REVIEW] Twinfinite: dribbling feels natural and adapts to each player's style. Screen Rant: more authentic, but the ball can slip without much pressure. Operation Sports: twitchy combos reduced, moves more contextual ([Twinfinite](https://twinfinite.net/reviews/nba-2k20-review-a-safe-layup/); [Screen Rant](https://screenrant.com/nba-2k20-review/); [Operation Sports](https://www.operationsports.com/nba-2k20-gameplay-deep-dive), all via search summaries).
- [OFFICIAL patch 1.05] Fixed a Steve Nash signature-dribble "yo-yo ball" bug, an example of signature-style animation sets carrying their own ball-path data ([AllPatchNotes 1.05](https://allpatchnotes.com/g/nba-2k20/gameplay-improvements-and-bug-fixes-2)).

### Inferences
- [INFERRED] Architecture to copy: **gesture semantics are global, animation content is per style.** A "crossover" gesture always does a crossover. The selected dribble style or size-up package picks which clip (or motion-matching database subset) plays, with tempo/timing variance per style.
- [INFERRED] Body attributes (height, weight, wingspan) probably drive motion-style selection and the speed/accel caps (patch 1.05 explicitly slowed low-rated bigs). Position gates on dribble styles stop bigs from using guard packages.
- [INFERRED] The "canned vs responsive" balance comes down to **commitment windows**. Escapes, spins and gathers commit the player for their duration (with Pro Stick re-deflection branch points in gathers). Basic hesis and rhythm dribbles are short and cancellable.

### Gaps
- No source quantified how height, weight or wingspan individually change speed, acceleration or animation access in 2K20 (beyond position gates and "lumbering big vs quick guard").
- No developer detail on the blending tech (motion matching vs state-machine blend trees). Not disclosed.
- No retrieved Reddit/forum threads with specific "canned animation" complaints for 2K20 (search did not surface them within budget).

---

## 5. Passing: types, accuracy factors, fakes, interceptions

### Takeaway
2K20 has a button-per-trajectory passing scheme: X/A = chest pass (hold = skip), Circle/B = bounce (double-tap flashy, hold receiver control), Triangle/Y = lob (double-tap alley-oop, hold lead to the rim). Icon passing (R1/RB), Pro Stick passing (R1 + right stick), touch passes, give-and-go and pass fakes complete the set. The left stick aims at the receiver. Reviewers called passing the weakest part of 2K20, mainly because lead passes on cuts got picked off and post entries were flat.

### Cited Findings
- [GUIDE] A/X, B/Circle, Y/Triangle = normal, bounce, lob. **Left stick chooses the receiver** ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [GUIDE] Hold A/X = skip pass. Tap Y/Triangle = overhead (skip) pass. Hold Y/Triangle = lead the receiver to the basket ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [GUIDE] Double-tap B/Circle = flashy pass. Double-tap Y/Triangle = alley-oop. **Moving the left stick toward the hoop after the double-tap throws a self-alley-oop** ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [GUIDE] Pass fake = Y/Triangle + B/Circle. Jump pass = X/Square + A (shoot + pass). Touch pass = press A/X before the receiver catches (one-timer to the next target). Give-and-go = hold A/X when passing to get the ball back. Pro Stick pass = R1/RB + right stick. Icon pass = R1/RB then the receiver's icon button ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [GUIDE] Receiver control: hold B/Circle and steer the receiver with the left stick. It must be enabled in controller settings ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [OFFICIAL patch 1.05] Added "finishing alley-oops with Pro Stick" ([AllPatchNotes 1.05](https://allpatchnotes.com/g/nba-2k20/gameplay-improvements-and-bug-fixes-2)).
- [REVIEW] Operation Sports called passing the worst part of 2K20's gameplay. Lead passes on cuts often fail. **The recipient and defender both stop moving, signaling an interception is coming.** Post-entry passes can come out too flat and get turned over when the post defender fronts ([Operation Sports deep dive, via search summary](https://www.operationsports.com/nba-2k20-gameplay-deep-dive)).

### Inferences
- [INFERRED] Pass resolution = trajectory type (chest/bounce/lob/skip) + target (left-stick cone selection or icon) + lead point (hold-Y projects the receiver's path to the rim) + an accuracy/speed roll from the passer's passing ratings and pressure. Interceptions come from a lane check against defenders' reach and anticipation along the ball's path. The Operation Sports complaint shows the risk of freezing both actors into a canned catch/steal animation. An original game should keep receivers moving and resolve steals physically.
- [INFERRED] The double-tap = "flashy" pattern and hold = "lead/skip" pattern match the controller grammar in section 1.

### Gaps
- No 2K20-specific source found that documents **how** Pass Accuracy (or Pass IQ / Pass Vision / Pass Perception, if present in 2K20) affects pass speed, error or turnover odds. No numbers on pass speed or error cones. I am deliberately not asserting which passing attributes existed in 2K20, because none were sourced.
- Guides conflict slightly: both "hold A/X" and "tap Y/Triangle" are described as skip passes. The exact difference between them (flat skip vs overhead skip) is not documented.
- No passing-related patch notes found apart from Pro Stick alley-oop finishing.

---

## 6. Off-ball offense: screens, pick-and-roll / pop, slips, cuts, play calling

### Takeaway
2K20 rebuilt screens. Tapping Set Screen does a risky "quick screen". L1/LB held gives pick control, where you choose the side with the left stick, roll or fade with R1/RB, and press L1/LB again before contact to slip or fade early. Screens now include rejects, slips, blow-ups and Brick Wall screens. Off-ball players can chain Pro Stick fakes (fake first step, spin, stutter) into flares, dives or spot-ups. A "Dynamic Freelance" engine moves AI teammates without play calls, and new play-action buttons (Floppy, Receive Screen, Isolation) plus up to 8 favorite quick plays replace menu-diving.

### Cited Findings
- [OFFICIAL] Screens were rebuilt with better screener-defender interaction and more defender control around screens. **Quick screens = tap the Set Screen button (high risk/high reward).** New content: roll/fade transitions, screen rejects, slips, screen blow-ups, Brick Wall screens. AI screeners roll or fade dynamically to open space ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- [GUIDE] Pick control: **hold LB/L1** to call the screener, left stick to choose the screen side, RB/R1 for roll vs fade. **Press LB/L1 again before contact = slip or early fade.** Hold B/Circle = set a screen (as the user screener). LB/L1 = call for a screen ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [GUIDE] Off-ball user controls: A/X = call for ball. Double-tap Y/Triangle while cutting = call for alley-oop. Right-stick left/right = juke, right-stick rotation = spin. RT/R2 + left stick = sprint to get open ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [OFFICIAL] Off-ball Pro Stick moves (fake first steps, spins, stutters) can be chained or branched into **flare cuts, dives to the hoop, or spot-ups**. Off-ball move sets are split into **three levels** to separate elite off-ball players ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)). Defenders can counter with off-ball collisions by anticipating the cut ([Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- [OFFICIAL] Play calling: new **play-action buttons** (Floppy, Receive Screen, Isolation). A **Favorite Plays** list (up to 8) can replace them, and users can build their own series from favorites. **Dynamic Freelance** engine: teammates create motion off the ball without play calls, steered by the Adaptive Coaching Engine (ACE) / on-the-fly coaching ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- [GUIDE] Play-call inputs: LB/L1 tap = call plays. LB/L1 → RB/R1 → teammate button = positional playcalling. D-pad left = smart playcalling / quick plays. LB/L1 → menu option = post-up or quick isolation for a teammate ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [OFFICIAL patch 1.05] Pick Dodger badge buffed to match Brick Wall's strength ([AllPatchNotes 1.05](https://allpatchnotes.com/g/nba-2k20/gameplay-improvements-and-bug-fixes-2)).
- [OFFICIAL] Defensive manual switching: hold Swap Player or **double-flick the right stick** ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).

### Inferences
- [INFERRED] The pick-and-roll is a **small state machine on the screener**: Called → Approach (user chooses side) → [Slip window: a second L1 press before contact] → Contact (screen strength vs defender navigation, with Brick Wall / Pick Dodger modifiers) → Roll or Pop (R1 choice, or AI picks the open space). A quick screen skips Approach and has higher foul/whiff risk.
- [INFERRED] Off-ball jukes reuse the on-ball Pro Stick gesture classifier, with move sets tiered (3 levels) by off-ball rating.

### Gaps
- No numeric screen-strength or foul-chance data, and no description of how "screen blow-ups" or "rejects" are triggered by input (user vs automatic).
- No exact default contents of the 8-slot favorite quick-play list.

---

## 7. Post game: entry, back-downs, moves, shots, strength battles

### Takeaway
Hold L2/LT to post up and release to face up. The left stick pivots and backs down (R2 + left stick toward the defender = aggressive backdown). Footwork moves use left-stick direction + shoot button: toward the hoop = drop step, away/sideways = hop. Right-stick rotation = post spin/drive. Post shots live on the right stick: up-left/right = hook, down-left/right = fade, hold = post layup. R2 + right stick gives shimmy shots/hooks and stepbacks. 2K20 gave post scorers new fakes, backdowns and moves, and gave post defenders an expanded body-up system to stop spins, drives, drop steps and hop steps.

### Cited Findings
- [OFFICIAL] Post scorers got new fakes, backdowns and moves. Post defenders got an expanded body-up system to counter spins, drives, drop steps and hop steps ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- [GUIDE] Post inputs (Xbox / PS4) per [Magic Game World post moves guide](https://www.magicgameworld.com/nba-2k20-post-moves-guide/):

| Action | Input |
|---|---|
| Enter / leave post | Hold LT/L2 / release to face up |
| Post pivot | Left stick any direction, quick release |
| Aggressive backdown | RT/R2 + left stick toward defender |
| Post drive / spin | Rotate right stick CW or CCW |
| Drive to key / baseline | RT/R2 + left stick toward key (or baseline), then quickly release LT/L2 |
| Drop step | Left stick toward the hoop (left/right) + X/Square |
| Hop | Left stick left/right/away from hoop + X/Square |
| Post fake | Flick right stick any direction |
| Post stepback | RT/R2 + right stick left/right |
| Post hook | Right stick up-left / up-right (close range) |
| Post fade | Right stick down-left / down-right (beyond close range) |
| Post layup | **Hold** right stick up-left/right (close range, left stick toward hoop) |
| Shimmy shot | RT/R2 + right stick down (left stick neutral) |
| Shimmy hook | RT/R2 + right stick up (left stick neutral) |

- **Conflict on fades:** a search summary of Xbox guides lists the post fade as right stick **up**-left/right (same as hook) ([search summary incl. Lockercodes controls](https://lockercodes.io/nba-2k20-controls/)), while Magic Game World separates hook (up-diagonals) and fade (down-diagonals) and adds a range condition. Hoops Gamers adds: right stick up = switch facing, right stick down = protect from steal, RT/R2 + right stick = stepbacks, shimmy hooks/fades and a dunk attempt ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [GUIDE] Post defense: hold LT/L2 to engage/body up. LT/L2 + stick directions = push, pull, transition, disengage ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)).
- [REVIEW] Post-entry passes can be too flat and get stolen when the defender fronts ([Operation Sports, via search summary](https://www.operationsports.com/nba-2k20-gameplay-deep-dive)).

### Inferences
- [INFERRED] The post is a **contact-locked sub-state**: the attacker and defender are paired, back-down progress per push = f(attacker strength / post control, defender strength / interior defense, aggressive flag, stamina). The defender's correctly timed body-up against a move (spin, drop step, hop, drive) stonewalls it. This mirrors the Read & React logic on the perimeter.
- [INFERRED] Footwork (drop step, hop) uses **left-stick direction + shoot button**, while fakes and shots use the right stick. Keeping these on separate input channels lets players buffer footwork into a finish.

### Gaps
- No source for **up-and-under**, **dream shake**, **post spin shot**, or **hop-shot** inputs specifically in 2K20 (Magic Game World explicitly does not cover them). The up-and-under is likely pump fake → step-through (section 1), but that is unconfirmed for the post.
- No numeric back-down or strength-battle data, and no detail on how ratings (Post Control, Strength) gate post animation packages in 2K20.

---

## 8. What changed in 2K20 vs 2K19 (dribbling/movement), and patch history

### Takeaway
Officially, 2K20's ball-handling story was: (1) size-ups that chain any standing flick move instead of pre-scripted sequences, (2) 27 dribble styles plus many new escapes and signature moves, (3) better foot planting, momentum and motion-style variation on top of the 2K18 motion engine, with real-data sprint and acceleration tuning, and (4) Read & React defense plus a broken-ring steal indicator that punishes over-dribbling. Patches added standing stepback escapes and Pro Stick alley-oop finishing, slowed low-rated bigs, adjusted hop-step gather timing, and later nerfed the explosive behind-the-back.

### Cited Findings
- [OFFICIAL] Size-ups chain standing moves one flick at a time with "no pre-scripted sequences". 27 styles. New escapes (behind-the-back wrap), Luka fake stepback, stutter chop, new shammgods, fake sham hesi ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- [OFFICIAL] Motion engine upgrades: foot planting, momentum, motion-style variation. Sprint/acceleration tuned to NBA data. Sprint drains stamina faster, with the yellow-flash threshold ([Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)).
- [OFFICIAL] Steal indicator: a **solid** ring under the handler means a steal attempt is risky. **Broken lines** mean a much higher steal chance, and the more broken, the likelier the handler loses the ball. On-ball steals were retuned to be more predictable ([Game Informer](https://www.gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- [OFFICIAL] Off-ball jukes "return and are improved", with 3 tiers ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- [OFFICIAL] AI shooting now uses the same shot-timing mechanics as users, replacing Real Player % ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)).
- **Patch 1.03** (Sept 2019): "Added Standing Stepback Escapes": in addition to the moving stepback, a stepback escape can now be done while standing ([Operation Sports patch 1.03, via search summary](https://www.operationsports.com/nba-2k20-patch-1-03-available-patch-notes-here)).
- **Patch 1.05** (Sept 30, 2019, PC/PS4/XB1): support for standing stepback escapes and finishing alley-oops with Pro Stick. Widened the speed gap (slower low-rated bigs). Adjusted the Pro Stick window for hop-step gathers. Pick Dodger buffed to Brick Wall strength. Fixed Nash "yo-yo ball". Improved interior shot-defense contact detection ([AllPatchNotes 1.05](https://allpatchnotes.com/g/nba-2k20/gameplay-improvements-and-bug-fixes-2)). **Conflict:** the standing stepback escape is credited to 1.03 by Operation Sports and to 1.05 by AllPatchNotes.
- **Patch 1.10:** "Nerfed effectiveness of the explosive behind the back dribble move. The speed and distance of the move has been reduced" ([Lockercodes patch 1.10, via search summary; page returned 403](https://www.lockercodes.io/nba-2k20-patch-10-notes/)).
- **Patch 1.14** (July 2020): mainly event-clothing/mascot fixes. One unverified Reddit claim said a hesitation behind-the-back had returned in a less exploitable form ([MP1st, via search summary](https://mp1st.com/?p=128693)).
- **Later-year contrast (2K21, labeled):** 2K21's first Courtside Report covered "Size-Up Speed Control," "Sauce" signature moves, Park Handles and Triple Threat ([search-result summary referencing 2K21 coverage, e.g. PlayStation Blog](https://blog.playstation.com/2020/08/13/nba-2k21s-new-gameplay-features-revealed/)). This implies 2K20 size-ups ran at fixed speed with no analog tempo control (inference). **2K25 (labeled):** holding the right stick up runs a size-up sequence that branches straight into a jumper (per search summary of 2K25 Courtside Report coverage). Neither applies to 2K20.

### Inferences
- [INFERRED] The 2K19 → 2K20 shift was from **sequence-triggered combos** to **move-by-move chaining**. "No pre-scripted sequences" was presented as the new feature, which implies earlier size-up/sig combos were at least partly canned sequences. Combined with higher combo stamina cost, the fumble risk on over-dribbling, and the later explosive behind-the-back nerf, the design intent was to keep chaining expressive while making abuse costly.
- [INFERRED] For an original game: expose a tunable "escape launch" table per move (speed, distance, commit time). Ship with conservative values, because 2K20's patch history shows escapes (behind-the-back) were the main balance pressure point.

### Gaps
- Could not fetch official 2K patch notes directly (nba.2k.com 2K20 patch pages were not reached). Patch 1.03/1.10/1.14 items rest on third-party compilations or search summaries.
- No 2K19 primary source was retrieved to document exactly how 2K19 size-ups/sig combos were triggered, so the "pre-scripted in 2K19" contrast is inferred from 2K20's own framing.
- No patch notes found that change sprint/stamina drain, size-up chain windows, or passing accuracy.
