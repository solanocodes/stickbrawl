# Rebuilding 2K20's Feel Without Its Franchise

An original Unreal Engine 5 basketball game can legally and technically reproduce what made NBA 2K20 feel good, because that feel comes from systems and tuning, which US copyright does not protect, rather than from names, art and presentation, which it does. Six loops carry the feel. The first is a hold-and-release shot gauge whose guaranteed-make core widens with shooting rating. Community labs measured that core at as little as **about 4 ms** wide, with the fastest releases in the **early-500 ms range**. The second is right-stick gestures that fire **one dribble move per flick**, with ratings gating explosive launches. The third is defense that telegraphs the ball handler's lean earlier for better defenders and shows a ball-security ring. The fourth is paired-animation contact. The fifth is ratings, perks and roughly **100 tendencies** kept as separate data. The sixth is a convincing broadcast wrapper. 2K published almost no tuning numbers for 2K20, so most figures below are community measurements or slider data. Every system therefore needs its own starting values, which this report supplies and labels as estimates to tune. On **Unreal Engine 5.9**, released **10 December 2026** and the last UE5 release before UE6, the build-ready stack is:

| Layer | Choice |
|---|---|
| Movement | CharacterMovementComponent |
| Locomotion | Motion Matching, about **0.5 ms per character** of worker-thread animation |
| Skill moves | Root-motion montages layered on top, aligned with Motion Warping |
| Ball | A ball bone while held; flight decided "outcome-first" and solved analytically |
| Abilities and attributes | Gameplay Ability System on each athlete |
| Controls | A custom right-stick gesture layer |
| AI | StateTree athletes under a team "coach" brain |
| Camera | A custom camera manager, because Epic stopped developing the Gameplay Cameras plugin |

The largest risk is animation supply: a credible first version needs roughly **1,000–1,500 clips**, while the off-the-shelf basketball mocap the research found totals a few dozen. Plan your own capture from day one. Meshy 7.5 can supply players and props rigged to a `ue5_mannequin` skeleton template with finger bones, so they can share one retargeted animation set, but expect to fix hands, scale and baked lighting. The legal line is to copy systems and never expression:

- Use no NBA or 2K names.
- Do not reuse the meter's look, the HUD layout, real likenesses, tattoos or brands.
- Rename every 2K-branded system.
- Generate shipping assets on a paid Meshy plan.
- Commission patent freedom-to-operate and trademark clearance before launch.

Take-Two's active locomotion patent, US 11,620,781, is the one patent the research flags for review.

## Original names replace every 2K-branded system

The game needs its own title, league, teams, players, art and music. This report uses **IRONRIM** as a placeholder working title and "Ironrim League" as a placeholder league. Neither has been cleared, and both need a trademark search before anything is announced. The table maps each 2K-branded or 2K-associated system to a working name used throughout the rest of this report. Basketball vocabulary (pick-and-roll, crossover, step-back, alley-oop, career mode, attributes, stamina) is generic and stays as is. A 2K feature brand used as your own source identifier (a mode name, an item name, the title) gets no free-speech safe harbor after the Supreme Court's 9–0 *Jack Daniel's v. VIP* ruling ([Cornell LII](https://www.law.cornell.edu/supremecourt/text/22-148)).

| 2K20 term (internal reference only) | IRONRIM working name | What it is |
|---|---|---|
| Shot meter | **Release Arc** | Hold-and-release timing gauge |
| "Green" / "pure green" release | **Snap** release / **Snap Core** | Perfect release / guaranteed-make sub-window |
| Very Early … Excellent … Very Late | **Rushed / Quick / On-Time / Held / Dragged** | Five timing grades |
| Meter-off "pro" option | **Feel Mode** | No gauge, bigger reward for On-Time |
| Wide Open … Smothered | **Free / Clean / Bothered / Crowded / Walled** | Contest-coverage labels |
| Jump Shot Creator | **Jumper Workshop** | Base + two releases + blend |
| Pro Stick | **Flex Stick** | Right-stick gesture controls |
| Size-up chaining | **Rhythm Chain** | One standing dribble move per flick |
| Escape moves / "speed boost" | **Burst moves** | Trigger-modified moves that launch the handler |
| Signature dribble styles | **Handle Styles** | Per-player dribble animation sets |
| Signature animation packages | **Move Kits** | Gated animation loadouts |
| Read & React arrow | **Lean Tell** | Defensive telegraph of the handler's lean |
| Steal vulnerability ring | **Grip Halo** | Ball-exposure indicator |
| Badges (Bronze–Hall of Fame) | **Edges** (tiers **Copper / Steel / Gold / Onyx**) | Perks |
| Badge points | **Edge Points** | Perk budget |
| Takeover / Team Takeover | **Surge** / **Team Surge** | Performance meter that unlocks boosts |
| Hot zones | **Shot Map** (hot and cold spots) | 14-zone shooting profile |
| MyPLAYER Builder, skill and physical pies | **Prospect Lab**: **Skill Mix**, **Body Mix** | Player creator |
| Archetypes | **Styles** | Named build identities |
| MyCAREER | **The Come-Up** | Career mode |
| MyGM / MyLEAGUE | **Front Office** | Franchise mode |
| Neighborhood / Park / Rec / Pro-Am | **The Block** / **Pickup Runs** (deferred) | Social hub and street play |
| VC | **Clout** (earned only) | Progression currency |
| 2KU | **Film Room** | Tutorial |
| ACE / Dynamic Freelance | **Coach Brain** / **Read Offense** | Team AI |
| Play-action buttons / quick plays | **Hot Calls** | Fast play calling |
| Teammate grade | **Impact Grade** | Process-based performance grade |
| Rookie … Hall of Fame difficulty | **Walk-On / Rotation / Starter / All-League / Icon** | Difficulty ladder |
| Gameplay sliders | **Sim Dials** | User/CPU tuning parameters |
| "2K" and "2K Low" camera presets | **Broadcast** / **Low Broadcast** | Default sideline cameras |

Every figure in this report carries one of six confidence labels:

| Label | Meaning |
|---|---|
| **Official** | A 2K or Visual Concepts statement or patch note, an NBA or FIBA rulebook, or Epic or Meshy documentation |
| **Measured** | Community lab testing, mostly NBA2KLab |
| **Roster data** | Values from the shipped 2K20 roster file, read through a third-party site |
| **Community** | A guide, forum or slider-set claim without published test data |
| **Other year** | A different 2K edition, included for context only |
| **Estimate** | IRONRIM's own unsourced starting value, to be tuned in playtests |

Many 2K20 primary pages, including 2K's own blog, Operation Sports and the web archive, were blocked during research. Some official wording is therefore reconstructed from press reproductions of 2K's August 2019 gameplay blog.

## Inside the 2K20 loop: shooting, handling, passing and post play

2K20's gameplay director framed the year around readable skill. The game added better foot planting and momentum on top of the stick-first motion engine introduced in 2K18, chained dribble moves one flick at a time, made defense "pick its spots", and had offline CPU shooters use the same timing mechanic as humans instead of the older "Real Player Percentage" roll ([Game Informer preview](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)). Critics called the result the series' best-playing game, though some found it too close to 2K19 ([Push Square](https://pushsquare.com/reviews/ps4/nba_2k20); [Digital Trends](https://digitaltrends.com/gaming/nba-2k20-review)). Its documented failures are as instructive as its strengths:

- a single fastest jump-shot base became the meta
- a release-speed perk became effectively mandatory
- the hop-step layup was overpowered
- too many open layups missed
- rebounds "warped" into hands
- lead passes froze into telegraphed interceptions

### Shooting rewards timing inside a core that widens with rating

In 2K20 you hold the shoot input and let go at the top of a gauge drawn beside the shooter. The gauge fills on the jumper animation's own clock, so the "top" is that animation's set point ([Red Bull guide](https://www.redbull.com/gb-en/nba-2k20-shooting-tips-guide)). Each release gets one of five grades. Inside the best grade sits a hidden "pure" sub-window that guarantees a make, and **in 2K20 that window grew continuously with three-point rating**, unlike 2K19, where it unlocked only at 86 ([NBA2KLab history](https://nba2klab.com/nba2k-how-has-shooting-changed)).

Ratings also slowed low-rated shooters: a 73-rated three-point shooter released **51 ms slower** than the same jumper at 95 ([NBA2KLab 2K20 comparison](https://www.nba2klab.com/videos/2k20-shooting-comparison)). The 2K20 Jump Shot Creator had no speed slider. Speed came from the animation, the rating and a release-speed perk that players treated as mandatory, and one base became "the clear cut fastest". 2K21 removed that perk and restored release speed to the creator ([2K21 Courtside Report mirror](https://devtrackers.gg/nba2k/p/6ba71223-nba-2k21-current-gen-gameplay-courtside-report)).

Timing mattered more the farther the shot ([Hoops Gamers tracker](https://hoopsgamers.com/nba-2k20-gameplay-offense-defense-animations-shooting-dribbling-takeover-badges-shot-meter-more)), and contest was shown as a coverage percentage. The only post-launch shooting fix was a display one. Patch 1.05 reduced "full white" releases, where a full gauge still missed. It left make percentages unchanged and fixed only the mismatch between what the gauge showed and what happened ([AllPatchNotes 1.05](https://allpatchnotes.com/nba-2k20-1-05-patch-notes-30-09-2019); [Fenix Bazaar](https://fenixbazaar.com/2019/10/01/nba-2k20-patch-notes-update-1-05-looks-at-badges-roster-issues/)).

| Shooting fact | Value | Confidence | Source |
|---|---|---|---|
| Smallest guaranteed-make ("pure") window the lab displays | Shown once ≥ **4 ms**, so it can be only a few ms | Measured | [NBA2KLab 2K20](https://www.nba2klab.com/videos/2k20-shooting-comparison) |
| 2K18 green window | **30–35 ms**; lab asked for 10–15 ms but guaranteed | Measured, other year | [NBA2KLab tweet](https://twitter.com/nba2klab/status/992427143475974144) |
| 2K19 guaranteed window unlock | **86** three-point rating | Measured, other year | [NBA2KLab history](https://nba2klab.com/nba2k-how-has-shooting-changed) |
| 2K20 guaranteed window | Grows continuously with three-point rating | Measured | [NBA2KLab history](https://nba2klab.com/nba2k-how-has-shooting-changed) |
| Fastest green, 2K19 | **409 ms** | Measured, other year | [NBA2KLab history](https://nba2klab.com/nba2k-how-has-shooting-changed) |
| Fastest releases, 2K20 | Early **500 ms** range | Measured | [NBA2KLab history](https://nba2klab.com/nba2k-how-has-shooting-changed) |
| Rating speed penalty | 73 rating is **51 ms** slower than 95 (low raters ≈ 50 ms slower) | Measured | [NBA2KLab 2K20](https://www.nba2klab.com/videos/2k20-shooting-comparison) |
| 2K21 release speed | About **20% slower**; average jumper about **600 ms** | Measured, other year | [NBA2KLab history](https://nba2klab.com/nba2k-how-has-shooting-changed) |
| Timing grade vs make rate at 85 three-point rating | Slightly Early ≈ **+12%** over Very Early; near the edge of the green window ≈ **+18%** over Slightly Early; rating adds little at a perfect release but much near the edges | Measured (tested at 70/75/80/85) | [NBA2KLab 2K20](https://www.nba2klab.com/videos/2k20-shooting-comparison) |
| Meter-off bonus, 2K20 | "Large", size undocumented | Community | [Hoops Gamers tracker](https://hoopsgamers.com/nba-2k20-gameplay-offense-defense-animations-shooting-dribbling-takeover-badges-shot-meter-more) |
| Meter-off bonus, 2K27 | **+10%**, all on late releases | Official + Measured, other year | [NBA2KLab shot meter test](https://www.nba2klab.com/shot-meter-test) |
| Meter-off bonus, 2K24/25 | About **20%** | Community, other year | [Dexerto](https://dexerto.com/nba-2k/this-nba-2k25-setting-makes-jumpshots-much-more-consistent-2892849) |
| Release-speed effect on window, 2K27 | Very Quick **−10%**, Quick **−5%**, Slow slight boost | Official, other year | [2K gameplay director on X](https://x.com/Beluba/status/2093721274719883442) |
| Release-window grade effect, 2K27 | A+ **+10%**, F **−10%** | Search snippet, other year | [X thread](https://x.com/BADGEPLUG/status/2093107786963910988) |
| Contest label bands (2K19 labels; 2K20 shows the %) | **0% / <20% / 20–65% / 65–90% / >90%** | Community | [Hoops Gamers tracker](https://hoopsgamers.com/nba-2k20-gameplay-offense-defense-animations-shooting-dribbling-takeover-badges-shot-meter-more) |
| Jumper creator | Base + Release 1 + Release 2, blend sums to 100%, no speed slider | Community; Official via 2K21 | [nba2k20sports](https://nba2k20sports.blogspot.com/2019/09/nba-2k20-unlock-jumpshot-creator-and.html); [2K21 report](https://devtrackers.gg/nba2k/p/6ba71223-nba-2k21-current-gen-gameplay-courtside-report) |
| Height/weight locks on jumpers | None in the final game | Community | [Hoops Gamers tracker](https://hoopsgamers.com/nba-2k20-gameplay-offense-defense-animations-shooting-dribbling-takeover-badges-shot-meter-more) |
| Perk tiers | 4, no numeric effects published | Community | [Hoops Gamers badges](https://hoopsgamers.com/nba-2k20-all-in-one-complete-badges-guide) |

**For IRONRIM**, the evidence points to one shared shooting function for humans and AI:

```
p = base(rating, distance) × contest × timing(grade, distance) × situational perks
```

The Snap Core forces a make. Make five changes to what 2K20 did:

1. Express windows in whole simulation frames, because a 4 ms window at 60 fps (16.7 ms per frame) is a lottery.
2. Never let a cosmetic Jumper Workshop choice be strictly fastest. Derive release time from a rating curve plus a small perk modifier.
3. Never gate core release speed behind a mandatory Edge.
4. Show the Snap effect only when the shot will go in.
5. Display the timing grade and coverage after every shot.

Those are design inferences from the community lessons above.

### Finishing branches mid-gather, and layups are timed

2K20 rebuilt finishing as a branching gather. You start a euro, cradle, hop, spin or one of two new half-spin variants, then re-deflect the right stick during takeoff to change the finish, for example from a euro to a floater. Forcing a gather into traffic produces jam-ups, while open lanes let players slice through. The paint gained **hundreds of new in-air collisions, hard fouls, grab blocks and swats** ([Game Informer preview](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)). Layups were timed: perks referenced early, late and excellent layup timing ([Hoops Gamers badges](https://hoopsgamers.com/nba-2k20-all-in-one-complete-badges-guide)). Reviewers still saw "way too many missed layups" ([Operation Sports deep dive](https://www.operationsports.com/nba-2k20-gameplay-deep-dive)). 2K's own 2K21 report singled out 2K20's hop-step layup as overpowered and added paint contact to slow it ([2K21 report](https://devtrackers.gg/nba2k/p/6ba71223-nba-2k21-current-gen-gameplay-courtside-report)). Contact dunks were gated packages:

| Contact-dunk package (2K20) | Overall | Attribute gate | Positions | Confidence |
|---|---|---|---|---|
| Pro | 70 | Driving Dunk **84** | Any | Community ([Lockercodes](https://lockercodes.io/nba-2k20/contact-dunk-requirements/)) |
| Elite | 70 | Driving Dunk **85** (single source) | Any | Community |
| Small | 65 | Driving Dunk **85** | Guards and wings | Community |
| Big man | 65 | Standing Dunk **75** + Driving Dunk **50** | Forwards and centers | Community |
| 2K22 for contrast | — | Pro 84 DD + 70 Vertical; Elite 92 DD + 80 Vertical | — | Other year ([ProGameGuides](https://progameguides.com/nba-2k/contact-dunk-requirements-in-nba-2k22)) |

Patch 1.05 also fixed baseline dunks that failed to trigger, adjusted the stick window for hop-step gathers, and let players finish alley-oops with the right stick ([AllPatchNotes 1.05](https://allpatchnotes.com/nba-2k20-1-05-patch-notes-30-09-2019)).

**IRONRIM** should build finishing as a two-stage state machine with a redirect window:

1. **Gather selection** at takeoff, chosen from input, ball hand and the defender's position.
2. **Finish selection**: layup or dunk family, hand, and clean or contact, the last decided by Finisher Kits, Edges and a collision-volume check.

Give layups a visible timing cue, and give every gather enough contact coverage that none becomes an unstoppable path.

### Ball handling chains one move per flick, with rated launches

The headline change was that standing dribble moves chain **one per right-stick flick, with "no pre-scripted sequences"**. The left stick adjusts rhythm and pace, and over-dribbling or a wrong move at the wrong time causes fumbles or steals ([Hoops Gamers repost of the 2K blog](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)). Holding the sprint trigger turns a move into an explosive "escape" variant. The community called this the speed boost, and its launch speed came in three rating tiers ([Hoops Gamers speed-boost guide](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more)).

Movement kept the 2K18 motion engine, which had "sacrificed some animation authenticity for responsiveness", and added foot planting, momentum and motion styles that separate "a lumbering big" from "a quick guard". Sprint speeds and acceleration were tuned against real NBA data, and sprint became a limited resource ([Game Informer preview](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)). Gesture directions are read **relative to the hoop and the ball hand**, not the screen ([Magic Game World](https://www.magicgameworld.com/nba-2k20-advanced-dribbling-guide/)). Escapes drew the most balance pressure: Patch 1.10 cut the explosive behind-the-back's speed and distance ([Lockercodes 1.10, via search summary](https://www.lockercodes.io/nba-2k20-patch-10-notes/)).

| Handling and movement fact | Value | Confidence | Source |
|---|---|---|---|
| Dribble styles | **27**: 7 generic + 20 modeled on specific real players | Official | [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20) |
| Pro moves and premium setup packages | **65 overall + 70 Ball Handle** | Community | [Hoops Gamers](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more) |
| Derived Speed With Ball | **0.70 × Speed + 0.30 × Ball Handle** | Community | [Hoops Gamers](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more) |
| Escape launch tiers | **3**; fastest tier at **86** Speed With Ball (one passage says 86 Ball Handle) | Community | [Hoops Gamers](https://hoopsgamers.com/nba-2k20-speed-boost-complete-guide-how-to-speed-boost-ball-handling-requirements-dribble-moves-speed-boost-chart-builds-more); [Lockercodes](https://lockercodes.io/nba-2k20/speed-boost-requirements/) |
| 2K21 pro-move gate for contrast | 85 Ball Handle, patched to 80 | Community, other year | [Lockercodes 2K21](https://lockercodes.io/nba-2k21-animations/) |
| Off-ball move tiers | **3** levels | Official | [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/) |
| Share of time spent off the ball | "**90%**" | Official | [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/) |
| Stamina threshold | Bar flashes yellow, sprint drops to run speed and fatigue accelerates; no number published | Official | [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20) |
| Patch 1.05 | "Widened the speed gap": slower low-rated bigs | Official | [AllPatchNotes](https://allpatchnotes.com/g/nba-2k20/gameplay-improvements-and-bug-fixes-2) |
| Standing step-back escape | Added in 1.03 or 1.05 (sources conflict) | Official | [AllPatchNotes](https://allpatchnotes.com/g/nba-2k20/gameplay-improvements-and-bug-fixes-2) |
| Top speed, acceleration, turn radius, flick windows | Never published or measured | Gap | — |

**IRONRIM's Flex Stick** follows the same gesture grammar, which is functional and therefore unprotectable:

| Gesture | Meaning |
|---|---|
| Flick | A discrete move |
| Hold | A shot or a continuous action |
| Rotate | A spin |
| Double press | A flashy variant |
| Sprint trigger held | Turns any move into a Burst move |

Gestures are computed in an attack frame: forward points at the rim, and the lateral axis is mirrored for a left-hand dribble. Handle Styles swap animation content but never what a gesture means. Basic moves stay available to everyone, and ratings gate Move Kits and Burst launch tiers. Escapes should ship with conservative launch tables.

### Passing was 2K20's weakest system, and screens became a state machine

2K20 maps one pass trajectory to each face button: chest, bounce and lob. A hold gives a skip pass or a lead pass to the rim, and a double press gives a flashy pass or an alley-oop. The left stick picks the receiver. The scheme also had icon passing, right-stick passing, touch passes, give-and-go, pass fakes and optional receiver control ([Hoops Gamers controls](https://hoopsgamers.com/nba-2k20-controls-guide-advanced-controls-buttons)). Operation Sports called passing the worst part of the gameplay: lead passes on cuts failed, the receiver and defender "both stop moving" before an interception, and post entries came out flat ([Operation Sports deep dive, search summary](https://www.operationsports.com/nba-2k20-gameplay-deep-dive)). No 2K20 source documents how passing ratings affect error or speed.

Screens were rebuilt. A tap sets a risky quick screen. Pick control lets the user choose the side, roll or pop, and slip by pressing again before contact. Content included rejects, slips and blow-ups. AI screeners roll or fade to open space, and three play-action calls plus **8 favorite quick plays** replaced menu diving ([Hoops Gamers repost](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)). Patch 1.05 buffed the screen-navigation perk to match the strong-screen perk ([AllPatchNotes](https://allpatchnotes.com/g/nba-2k20/gameplay-improvements-and-bug-fixes-2)).

**For IRONRIM**, resolve passes from four inputs:

- trajectory type
- target cone
- lead point
- an accuracy roll from Pass Precision and pressure

Test interceptions physically against the analytic ball path, and never freeze the receiver or defender in a canned catch. Run the pick-and-roll as a screener state machine: Called → Approach (side) → Slip window → Contact → Roll or Pop.

### Post play is a contact-locked duel

Holding the left trigger posts up, and releasing it faces up. The left stick pivots and backs down, and footwork comes from left-stick direction plus shoot (toward the hoop gives a drop step, sideways gives a hop). Fakes and shots live on the right stick: up-diagonals give hooks, down-diagonals give fades, and a hold gives a post layup. Sprint plus the right stick gives shimmies and step-backs ([Magic Game World post guide](https://www.magicgameworld.com/nba-2k20-post-moves-guide/)). Defenders gained an expanded body-up system against spins, drives, drop steps and hops ([Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)). Game Informer still called the low-post animations "jumbled" ([review](https://www.gameinformer.com/review/nba-2k20/nba-2k20-review-a-game-of-runs)). No numeric back-down or strength data exists.

**IRONRIM** should pair attacker and defender in a post sub-state. Each push resolves backdown progress from Strength, Post Control, the aggressive flag and stamina. A correctly timed body-up stonewalls a move, mirroring the perimeter Lean Tell logic. Keep footwork and shots on separate input channels so players can buffer one into the other.

### A default controller map keeps familiar muscle memory

Controls are functional and unprotectable. Courts have filtered rules and controls out of game-clone comparisons since *Atari v. Amusement World* ([Game Developer](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know)). A familiar layout is therefore a fair starting point, provided every input is remappable:

| Input | Offense with ball | Defense |
|---|---|---|
| Left stick | Move | Move |
| Right stick (Flex Stick) | Flick: dribble move. Hold: jumper, or layup/dunk while driving. Rotate: spin | Hold: hands up / deny. Flick up: contest. Flick toward ball: strip |
| Right trigger | Sprint; Burst modifier | Sprint; with left trigger, fast shuffle |
| Left trigger | Hold: post up / protect. Tap: hard stop | Hold: stance / body-up / box-out |
| Face button A | Chest pass (hold: skip) | Switch to ball defender |
| Face button B | Bounce pass (double: flashy; hold: receiver control) | Hold: take charge |
| Face button X | Shoot (tap: pump fake) | Strip |
| Face button Y | Lob (double: alley-oop; hold: lead pass to rim) | Block / rebound |
| Left bumper | Tap: Hot Calls. Hold: call screen | Hold: double-team call |
| Right bumper | Icon pass | Icon switch |
| D-pad | Strategy, substitutions, HUD | Defensive strategy |

## Around the court: defense, contact, boards, ratings, AI, rules and presentation

The 2K20 mechanics so far reward the offense for timing. The rest of the game is built to make the defense readable. Each defensive system shows the player a cue, rewards a timed answer, and resolves through ratings and a canned paired animation. The research found almost no developer numbers for defense, contact or rebounding. What exists is official prose, community slider tuning and inference. The tables below label it that way.

### Defense is a read-and-answer game, not a speed race

2K20 kept the stick-driven motion engine from 2K18 and added three defensive layers. The first is an anticipation cue: a small arrow under the ball handler shows where he is leaning, and **better defenders see the arrow earlier**. The second is a rebuilt body-up "ride": a defender who anticipates correctly and cuts off the path gets one of **three outcomes, a stonewall, a forced pickup or a fumble** ([Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/)). The third is a global tuning layer (Body-Up Sensitivity, On-Ball Defense, Lateral Quickness, Driving Contact Shot Frequency) that sets how "sticky" defenders feel ([Rudy's 2K20 slider doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)). Sprint is a limited resource. Below an unpublished threshold the stamina bar flashes and the player drops to run speed. Patch 1.05 widened the speed gap, mostly by slowing low-rated bigs ([Fenix Bazaar](https://fenixbazaar.com/2019/10/01/nba-2k20-patch-notes-update-1-05-looks-at-badges-roster-issues/)). The CPU on-ball defender guards looser than a good user does, so guides tell players not to leave the CPU on the dribbler ([RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)). Treat that gap as intentional: it rewards manual defense. The inherited weakness was blow-bys. Forum complaints trace them to the 2K18 motion engine ([NLSC forum](https://forums.nba-live.com/viewtopic.php?p=1984902)), and a retrospective says baseline drives stayed "a bit too easy" ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)).

Steals were 2K19's problem, because they were "almost too successful" and drew reach-ins. 2K20 replaced them with a readable exposure ring. **A solid circle under the handler means a steal will probably fail, and broken lines mean the ball is exposed**, and the ring breaks as he moves or does moves ([Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/); [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)). Community tuning shows that strip success, reach-in fouls and ball looseness are three separate knobs. One tuner set Steal Success to 0 and the reach-in rate to about 0–5, and the ball could still come loose through low Ball Security ([thaliveking](https://thaliveking.wordpress.com/2019/09/20/nba-2k20-player-movement-sliders-work-in-progress-9-20/)). Players remember the 2K20 ball as **"more loose and live,"** with more deflections, bad passes and tips than later games ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)). That feel is worth copying.

Contests and blocks became **manual, timed jump inputs**. Earlier games raised a hand automatically from stance. Pushing the left stick away from the shooter gives a straight-up verticality jump, which still reduces openness without the foul ([RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)). The slider set splits each contest into two stages, separately for layups and jumpers. The closeout ("Takeoff" or "Gather") stage controls whether the defender gets hands up and jumps out, but it **has no effect on shot percentage**. The "Release" stage controls how much the contest actually lowers make probability ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)). Paint defense gained "hundreds" of new in-air collision, hard-foul, grab-block and swat animations ([Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)). Players remember great shot blockers as very hard to score on ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)). 2K's own gameplay lead later said the previous generation would **"snatch" defenders into position to force in-air outcomes**, which the 2K21 next-gen engine replaced with live contact ([PlayStation Blog](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)). That admission is the best description of how 2K20 contact actually worked.

| Defensive input or tunable | 2K20 behavior | Confidence |
|---|---|---|
| Anticipation arrow | Shows lean or intended path; appears earlier for better defenders. No lead-time curve published | Official |
| Cut-off outcomes | Stonewall, forced pickup, fumble | Official |
| Off-ball jukes | 3 tiers; players are off the ball "90% of the time" | Official |
| Steal ring | Solid = safe for handler; broken = exposed; breaks during moves | Official |
| Steal Success slider | Community sets range from 0 to 75 (20 vs 75; 55/60; 65/60) | Community |
| Reaching Foul Frequency | Community sets: 55, 60, 70, 90/70, 100 | Community |
| Contest stages | Takeoff/Gather (closeout, no make% effect) vs Release (make% effect), split for layups and jumpers | Community |
| Verticality | Left stick away from shooter while jumping lowers foul risk | Community |
| Defensive Surge-style boosts | Three defensive takeovers: lockdown, rim protector, dominant rebounder; fouls and turnovers drain the meter faster | Community |
| Switching | One button to the ball defender; hold or double-flick right stick to pick a player; hold bumper to double (inferred from a 2K21 change) | Official / Inferred |
| Transition D | Rewritten with "protect the perimeter" and "wall up" options | Official |

Sources for the table: [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20), [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/), [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more), [Operation Sports community set](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/nba-2k-basketball-sliders/881887-2k20-myleague-community-slider-set-user-v-user-and-user-v-cpu), [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08), [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster), [Operation Sports 2K21 blog](https://www.operationsports.com/nba-2k21-gameplay-blog-pro-stick-changes-shooting-motion-styles-more-nba-2k21-demo-arrives-on-8-24/).

**IRONRIM defense design.** Copy the structure of telegraph, answer and ratings-weighted outcome. Do not copy speed. Evaluate a contain score whenever the handler's predicted path enters a 1.0–1.5 m halo in front of the defender (estimate). The score weighs four things: how well the defender sits on the handler-to-rim line, whether his stick input matched the Lean Tell direction inside his rating window, Lateral Quickness minus Handle Speed, and the strength difference. Map high scores to stonewall or forced pickup, middling scores to a ride or bump, and low scores to a blow-by. Roll a fumble separately from the handler's exposure state. The Grip Halo visualizes a 0–1 exposure value. The value rises when the ball is out of the hand on the defender's side, during moves into traffic, during sprint dribbles and with fatigue. It falls when the ball is in the off hand behind the body. Resolve a strip, a reach-in and a defender stumble as three separate rolls. Keep the two-stage contest split for layups and jumpers. Keep a "catch-up contact" radius as a tunable, because a trailing defender pulling himself into contact is the rubber band that makes blow-bys survivable.

### Contact is paired animation with probabilistic whistles

2K20 resolves player contact by detecting it and then playing **paired, pre-authored animations**: body-up rides, off-ball bumps, screen collisions, post body-ups and in-air collisions. These run on top of stick-driven locomotion. Off-ball collisions were "reworked from the ground up," and screen interactions were rebuilt so defenders stop being pulled into animations ([Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/)). Screen battles are a weighted contest between a screener perk and a screen-navigation perk. Patch 1.05 buffed the navigator to match the screener ([Fenix Bazaar](https://fenixbazaar.com/2019/10/01/nba-2k20-patch-notes-update-1-05-looks-at-badges-roster-issues/)). Holding the take-charge button sets a charge, and double-tapping it flops ([Magic Game World](https://www.magicgameworld.com/nba-2k20-xbox-one-controls-for-basic-defense/)). The 2K21 next-gen rule, **beat the driver to the spot for a charge and arrive late for a block**, is cleaner than anything documented for 2K20 and is the better target ([PlayStation Blog](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)). 2K21 also added contact coverage specifically to slow 2K20's overpowered hop-step layup ([Operation Sports](https://www.operationsports.com/nba-2k21-gameplay-blog-pro-stick-changes-shooting-motion-styles-more-nba-2k21-demo-arrives-on-8-24/)). Every paint move needs enough contact coverage that it cannot become an unstoppable path.

Fouls behave as **independent probabilities per foul type**, each with its own frequency slider. Separate contact-shot sliders decide how often play-on contact happens and how often contact shots still score ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08); [NBA2KW slider explainer](https://nba2kw.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more)). A 2K community contact said the starting difficulty also changes hidden tuning underneath the sliders. No official default values or base rates were found.

| Foul or contact slider | One community tuner's 2K20 value (50 = baseline) | What it does |
|---|---|---|
| Over the Back | 50 | Contact from behind during a rebound claim |
| Charging | 100 | Offensive foul on a set defender |
| Blocking | 60 | Defender not set or moving into the driver |
| Reaching | 60 | Hand crosses handler's body or comes from behind |
| Shooting | 60 | Contact on a shooter, scaled by defender momentum |
| Loose Ball | 60 | Contact during a scramble |
| Illegal Screen | 25 | Moving screener |
| Inside Contact Shot Frequency | (tunable) | 0 gives uncontested layups; 100 gives hard challenges and odd interrupted layups |
| Driving Contact Shot Frequency | (tunable) | Similar to body-up sensitivity; high values give catch-up contact |
| Contact Shot Success | (tunable) | How often contact shots still go in |

All values are Community from [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08). His note on which values were stock is ambiguous.

**IRONRIM contact design.** Build a contact-event classifier that fires on capsule overlap or predicted overlap and types each event by context: on-ball drive, off-ball cut, screen, post, airborne or rebound. Each type resolves with a weighted roll on Strength, the relevant attributes, Edges and Sim Dials. The roll picks a pair from the animation library, and Motion Warping aligns both actors to the pair, which reproduces the "snatch." Control then returns with momentum carried over. Whistles use `P(foul) = clamp(BaseRate_type(context) × Dial_type/50 × DifficultyMult × f(Defensive Consistency) × EdgeMods, 0, 1)`. Shooting fouls should rise with the defender's horizontal velocity toward the shooter, so a straight-up jump stays mostly clean. Keep "contact shot happened" and "foul called" as separate rolls, because the and-one feel depends on that split.

### Rebounding: physical caroms, then a magnetic claim

Rebounding was not covered in 2K20's gameplay blog. The community evidence describes a pipeline. The ball caroms off the rim or board, players take position, and an explicit **box-out is held on the left trigger**. A new **three-perk triangle** handles the rest: one perk chases long rebounds, one slips around box-outs, and one counters the slipper ([Hoops Gamers badge list](https://hoopsgamers.com/nba-2k20-badges-list-several-new-modified-removed-remaining-badges-revealed); [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)). After that, the claim snaps the ball to the winner. Tuners set **both rebounding attribute sliders to 25 specifically to reduce "warping/aggressiveness,"** set the Attempt Putbacks tendency to 100, and note that lowering the inside-shot tendency produces more kick-outs off offensive boards ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)). Bleacher Report's review called 2K20 rebounding spotty, with players missing the ball or letting it pass through them ([Bleacher Report](https://bleacherreport.com/articles/2852684-nba-2k20-review-gameplay-videos-features-and-impressions)). Rebound warping is the most criticized feel issue in this area, and it needs an explicit cap.

**IRONRIM rebound design.** Predict the landing zone the moment the miss is decided, and drive AI positioning toward it. Box-out pairs run a strength-and-rating contest each tick. The slip and anti-slip Edges add or remove a chance to get around the box. When the ball enters a player's grab envelope (height, reach, Leap and timing), compare claims by rating, position quality, reach to the ball and Edges. The winner's claim animation then warps the ball to his hands over **50–150 ms, capped at about 60 cm (estimate)**. Expose the cap as the "board magnetism" Sim Dial. Offensive players in the envelope can branch to a tip or putback, gated by tendency.

### Ball physics: decide the outcome first, then fly it honestly

No 2K20 developer statement on ball physics was found. The evidence points to a **hybrid**: shot flight, rim and board bounces, tips and deflections look physical, while catches and claims are animation-driven, with the ball snapped to hands ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08); [PlayStation Blog](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)). The slider-driven make percentages strongly suggest 2K decides make or miss before release and then picks a trajectory that produces it. That is an inference, but it is the right design for IRONRIM in any case, because it keeps timing grades, contests and Edges in charge of the result and lets the server validate a single number. Fly the ball on a deterministic analytic arc. Let rim and backboard bounces run through your own integrator: restitution of about **0.75–0.85 on the rim and 0.55–0.8 on the board (estimates)**, with the trajectory chosen so a "rattle" still ends in the decided result. Deflections take an impulse from the contacting hand's velocity. Chaos rigid bodies are reserved for truly loose balls.

### Ratings: about 35 visible attributes, kept apart from about 100 tendencies

The best schema the research found is one shipped 2K20 roster record, a 79 OVR wing, dumped by a third-party site. It shows **about 35 visible attributes on a 0–99 scale**. It also shows hidden or legacy fields (Shot Contest, Reaction Time, pick-and-roll defensive IQ, an emotion value), a Potential rating, **16 per-body-part durability values** (78–85 for this player), height, wingspan, weight, a peak-age window, three contract motivations and an ordered list of preferred play types ([2kauction roster record](https://2kauction.com/mynba/2k20/players/jaylen-brown)). Press coverage of 2K's process says the ratings lead enters about 50 attributes and a position- and player-type-weighted formula produces the overall ([Complex](https://www.complex.com/sports/2017/10/how-nba-2k-determines-player-rankings)). The overall is not an average. That record's six category means (**63 / 74 / 70 / 70 / 52 / 78** for finishing, shooting, playmaking, defense, rebounding and physical) average **about 67.8, yet the player is a 79**. So the formula rewards in-role strengths and does not punish off-role weaknesses linearly. No reverse-engineered 2K20 weight table exists.

**Tendencies are stored separately from attributes.** There are about 100 of them, on a 0–100 scale. The same wing has a mid-range *rating* of 84 and a mid-range *tendency* of 10 ([2kauction](https://2kauction.com/mynba/2k20/players/jaylen-brown)). The CPU samples tendencies to decide what to do, and attributes decide whether it works. A **14-zone shot chart** stores hot, neutral or cold per zone, plus a separate shot-frequency tendency for each zone. Roster editors say post-up tendencies were over-represented and hard to suppress ([Operation Sports forum](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/884202-individual-tendencies)).

| Tendency family (2K20 record) | What it covers | Confidence |
|---|---|---|
| Shot selection | Overall shot, close, mid, 3PT, glass, spot-up, off-screen, contested, step-back, spin, pull-ups | Roster data |
| Usage | Touches | Roster data |
| Post | Post up, shoot from post, face-up, back-down, aggressive back-down, hooks and fades by side, hop, step-back, drive, spin, drop step | Roster data |
| Finishing | Driving layup, standing and driving dunk, flashy dunk, alley-oop, putback, crash, spin/hop/euro layup, floater, step-through | Roster data |
| Drive | Drive, drive right (handedness), spot-up drive, off-screen drive, attack strong | Roster data |
| Triple threat and setup | Pump fake, jab, idle, shoot; size-up, hesitation or no setup | Roster data |
| Drive dribble moves | Crossover, spin, step-back, half spin, double cross, behind back, hesi, in-and-out, none | Roster data |
| Passing | Dish to open man, flashy pass, alley-oop pass | Roster data |
| Off-ball and system | Roll vs pop, transition spot-up, play discipline | Roster data |
| Shooting vs defender quality | Separate weights against elite, good, average and poor defenders | Roster data |
| Defense | Pass interception, take charge, on-ball steal, contest, block, foul, hard foul | Roster data |
| Shot location | One frequency per shot-chart zone (14) | Roster data |

Signature animation slots in the same record cover the jumper base and release, free throw, dribble style, moving-move variants, size-up package, triple-threat style, layup package, a **list of up to about 15 dunk sub-packages**, post shots, dunk emotion and an animation-blending percentage ([2kauction](https://2kauction.com/mynba/2k20/players/jaylen-brown)). 2K20 shipped **27 signature dribble styles: 7 generic and 20 modeled on real players** ([Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)). Animation access for created players is gated by attribute and overall thresholds, such as the contact-dunk gates in the finishing section. A 2K21 guide says the 2K20 pro dribble-move gate was 70 Ball Handle ([Lockercodes](https://lockercodes.io/nba-2k21-animations/), Other year). Builders aimed their builds exactly at these numbers. IRONRIM should **publish every Move Kit gate in the UI** rather than hide it.

### Perks: four categories, four tiers, a 30-point cap per category

2K said 2K20 overhauled badges into **about 80, including about 50 new ones**, in four categories (finishing, shooting, playmaking, defense/rebounding) with four tiers. Unlock meters run per category and advance with any action in that category, and each category level-up allows a respec there ([Game Informer](https://www.gameinformer.com/index.php/preview/2019/08/21/visual-concepts-promises-to-ease-the-grind-in-mycareer)). Community lists only reach **74–75 names**: 18 finishing, 19 shooting, 18 playmaking and 19–20 defense/rebounding. The gap is probably neighborhood-only badges ([RealSport101](https://realsport101.com/article/nba-2k20-every-badge-available-to-you-on-myplayer-demo-defense-finishing-shooting-download-release-date); [HoopsGamers badge guide](https://hoopsgamers.com/nba-2k20-all-in-one-complete-badges-guide)). **Upgrade points are capped at 30 per category**, and the top tier is reserved for a build's primary skill ([HoopsGamers builder](https://hoopsgamers.com/nba-2k20-myplayer-builder)). Example build budgets total 52–60 points, for example **12 / 15 / 24 / 9 = 60 for a point guard** and **18 / 16 / 9 / 9 for a post scorer** ([KeenGamer PG build](https://www.keengamer.com/articles/guides/nba-2k20-guide-to-creating-the-best-pg-build/); [KeenGamer post build](https://www.keengamer.com/articles/guides/nba-2k20-best-post-scorer-build/)). NPCs carry light loads: the 79 OVR wing has **14 badges, all at the lowest tier** ([2kauction](https://2kauction.com/mynba/2k20/players/jaylen-brown)). No measured percentage effects exist for any 2K20 badge tier.

The badge effects fall into five mechanical types, and IRONRIM's Edges should keep that split. The first is additive make-probability or timing-window modifiers. The second is animation unlocks; a rim-protection badge unlocks block animations, for example. The third is energy-cost modifiers. The fourth is teammate auras. The fifth is streak state that builds with makes and resets on a miss. Several badges also feed the momentum meter. The **Takeover** meter debuted in 2K19 as an archetype-specific "on fire" meter with a team version. It returned in 2K20, rebalanced across positions, and the builder let players choose it. 2K21 then replaced the eight archetype takeovers with 24 separate abilities ([Game Informer 2K19](https://www.gameinformer.com/preview/2018/07/21/eight-exciting-changes-coming-to-nba-2k19s-gameplay); [Game Informer 2K20](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Game Informer 2K21](https://www.gameinformer.com/2020/10/21/get-the-scoop-on-new-gen-nba-2k21-myplayer-ai-improvements)). Hot-zone unlock thresholds were found only for 2K23: **60% paint, 55% at rim, 50% mid-range and 40% three over roughly the last 25–50 games** ([NBA2KW](https://nba2kw.com/nba-2k23-hot-zones-explained-how-to-get-check-hot-zones), Other year).

### Prospect Lab: the 2K20 builder flow is worth copying, its monetized progression is not

2K20 replaced fixed archetypes with a stepped builder. The player picks a position, then a **preset four-slice skill pie** whose largest two slices name the style. Next comes potential caps per attribute, then a **three-slice physical pie** (agility, strength, vertical), then height, weight and wingspan sliders that move caps by a few points, then a Takeover choice, and finally a **test drive at any overall up to 99** with badges equipped. 2K claimed **"over 100" archetypes** and **10 saved builds** ([Game Informer](https://www.gameinformer.com/index.php/preview/2019/08/21/visual-concepts-promises-to-ease-the-grind-in-mycareer); [HoopsGamers](https://hoopsgamers.com/nba-2k20-myplayer-builder)). Players start at **60 OVR**. The producer's target was the **80s in "weeks instead of months."** Above 95, progress is earned only through performance, in decimal steps, with a **95 floor** ([Game Informer](https://www.gameinformer.com/index.php/preview/2019/08/21/visual-concepts-promises-to-ease-the-grind-in-mycareer)). Reviews praised the test drive and the flexibility. They attacked attribute upgrades that cost premium currency, which felt pay-to-win ([Digital Trends](https://digitaltrends.com/gaming/nba-2k20-review); [Kotaku](https://kotaku.com/surprise-nba-2k20-is-still-full-of-bullshit-microtrans-1838000636)).

| Builder data point | Value | Confidence |
|---|---|---|
| Starting overall | 60 | Official |
| Performance-only range | Above 95, floor 95, up to 99 | Official |
| Saved builds | 10 | Official |
| Archetype count | "Over 100" | Official |
| Fan tool build pool | 11,200 builds | Community |
| Worked PG: 6'3" to 6'5" | Driving Dunk cap to 80; +7 Defensive Rebound | Community |
| Worked PG: weight 178 lb | +2 Lateral Quickness, more vertical, small interior defense loss | Community |
| Worked PG: wingspan 78.9" | +2 shooting; 3PT 77, reaching 81 at 99 OVR | Community |
| Worked PG: Ball Handle cap | 95 | Community |
| Guard at 6'6" | Up to −5 Ball Handle cap | Community |
| Minimum weight | 175 lb: less strength, more vertical and speed | Community |
| Short wingspan example | 75.8": slightly better shooting and handling | Community |
| Longer wingspan | Better block, rebound, steal, contest; worse shooting | Community |
| Pro league variant | 25 archetypes, 5 per position, primary + secondary | Official (league) |

Sources: [KeenGamer PG build](https://www.keengamer.com/articles/guides/nba-2k20-guide-to-creating-the-best-pg-build/), [FenixBazaar build](https://fenixbazaar.com/2019/08/25/nba-2k20-kobe-bryant-build/), [KeenGamer sharpshooter](https://www.keengamer.com/articles/guides/nba-2k20-the-best-sharpshooter-build/), [HoopsGamers builder](https://hoopsgamers.com/nba-2k20-myplayer-builder), [2K League archetypes](https://2kleague.nba.com/official-archetype-info).

**IRONRIM Prospect Lab.** Keep the flow: position, Skill Mix, Body Mix, caps, height/weight/wingspan, Surge choice, Test Drive. Show every cap change live when a body slider notch crosses a threshold, because hidden trade-offs were the main complaint. Award attribute points from play XP, never from purchased currency. Keep a performance-only prestige band at the top. Derive Edge Points per category from the potential allocated to that category, and allow the top tier only in the primary skill.

### Team AI: freelance spacing, shared shot timing, coach dials

2K20's offense runs on a **dynamic freelance engine**: rule-based motion that reads the floor and keeps generating off-ball screens and cuts to free the best players ([Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)). Quick "play action" calls (floppy, receive screen, isolation) sit on top, with **8 saved favorites**. The most important AI change is that **offline CPU shooting uses the same timing mechanics as humans** instead of the old "real player percentage," which 2K said produced robotic outcomes. The community has found that the AI's choices respond to how the defense sliders "price" each option. If layup defense is set lower than jump-shot closeouts, the CPU forces the paint. If layup defense is set high, it hesitates to drive and kicks out ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)). That tells you the CPU ball handler weighs **tendency × estimated success**. A 2025 replay of 2K20 logged **25 combined transition points in a game with 6-minute quarters and 38 fast-break points in another**, and praised the sprint-after-every-rebound urgency ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)). The same author calibrates against the 2018-19 NBA: **66% at 0–3 ft, about 40–41% in each mid-range band and 35.5% from three** ([Basketball-Reference](https://www.basketball-reference.com/leagues/NBA_2019.html)). Use these as real-world shot-profile targets for IRONRIM's league tuning.

Defense mixes ratings-driven positioning with coach schemes. Pick-and-roll coverages include **hard, soft and catch hedge, switch and ice**. Presets include "switch everything," an automatic transition setting, and "stay home under," which avoids doubles and goes under screens ([Operation Sports](https://operationsports.com/how-to-successfully-defend-the-pick-and-roll-off-ball-screens-in-nba-2k20-with-scott-ogallagher); [NBA-Live forums](https://forums.nba-live.com/viewtopic.php?p=1982922), both snippet-only). The coach gameplan exposes **offensive tempo (patient / balanced / shoot at will)**, **defensive focus (loose / neutral / aggressive)**, and **offensive-board crashing (limit transition / some crash / play physical)**, plus defensive boards and auto play-calling ([Operation Sports thread](https://forums.operationsports.com/forums/nba-2k-basketball/968270-2k20-myleague-help-n00b.html?nojs=1), snippet). Reviewers called AI teammates inconsistent on defense, letting drivers past ([Bleacher Report](https://bleacherreport.com/articles/2852684-nba-2k20-review-gameplay-videos-features-and-impressions), attribution uncertain). Substitution logic, clock management and the pick-and-roll read tree are undocumented. IRONRIM has to design them from scratch.

**Teammate grading** is a running score adjusted by tagged events: turnovers weigh heaviest, then bad shots and defensive breakdowns, while screens, screen assists, stops and open shots add to it ([Magic Game World](https://magicgameworld.com/?p=38661); [Diamond Lobby](https://diamondlobby.com/nba-2k22/how-to-increase-teammate-grade-in-nba-2k22-mycareer/), Other year). A critique notes that the "breakdown" penalty seems to depend on whether the shot goes in, not on the defense itself ([NBA-Live](https://www.nba-live.com/monday-tip-off-fixing-nba-2k-grading-logic/)). IRONRIM's Impact Grade should **grade process, not outcome**. It should score shot quality against the league average for that zone and contest, and positioning error at the moment of the shot. Those are the same signals the AI already computes.

**Simulation** detail is thin. MyLeague can force winners, injuries are tracked across careers, and players reported **0 in-game injuries across 48 played games** while simmed games still produced them. That is the classic played-versus-simmed divergence bug ([Operation Sports thread](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/881888-another-year-without-in-game-injuries?p=23760402)). A 2K21 community setup used **fatigue 52, recovery 48, injury duration 15, career-ending 5 and injury effects 25** ([Operation Sports](https://operationsports.com/nba-2k21-sliders-from-schnaidt1-plus-myleague-setup), Other year). IRONRIM should run the box-score sim through the same shot function and the same injury hazard model as live play.

### Difficulty is a slider preset plus hidden tuning

2K's difficulty ladder works mainly as **preset slider tables**: CPU success, ball security, awareness and foul calls go up while user success goes down. A community contact relayed that **hidden tuning also depends on the starting difficulty**, so custom sliders on two levels are not equivalent ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)). No 2K20 per-level table was found. The 2K23 table below shows the structure (Other year).

| Slider group (2K23) | CPU: lowest → highest of five levels | User: lowest → highest |
|---|---|---|
| Shot success (all zones and types) | 30 / 47 / 50 / 53 / 56 | 70 / 54 / 52 / 50 / 50 |
| Dunk in traffic success | 25 / 50 / 52 / 54 / 56 | 50 all |
| Ball security | 0 / 80 / 80 / 90 / 100 | 100 / 80 / 50 / 50 / 50 |
| Shot timing impact | 0 / 50 / 50 / 50 / 50 | 50 all |
| Driving and inside contact frequency | 35 / 40 / 45 / 50 / 50 | 65 / 60 / 55 / 50 / 50 |
| Layup and jumper defense strength | 70 / 60 / 50 / 50 / 50 | 30 / 40 / 50 / 50 / 50 |
| Steal success | 40 / 50 / 50 / 50 / 50 | 50 all |
| CPU awareness (off / def) | 10/30/50/50/50 ; 10/30/40/50/50 | — |
| CPU consistency | 20 / 30 / 50 / 50 / 50 | — |
| Contest tendency | 25 / 35 / 45 / 50 / 50 | 60 / 55 / 50 / 45 / 40 |
| Reaching foul frequency | 30 / 40 / 60 / 70 / 70 | same |
| Shooting foul frequency | 30 / 50 / 90 / 90 / 90 | same |

Source: [HoopsGamers 2K23 slider list](https://hoopsgamers.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more). Note that the shooting-foul call rate nearly doubles from the second level to the third. Real whistle frequency is a large part of what "harder" means.

### Community slider data: the 2K20 parameter space

2K20 exposes roughly **70 paired user/CPU sliders** in six groups (offense, defense, attributes, tendencies, fouls, movement), plus Game Speed and quarter length. The fullest retrievable 2K20 set is one tuner's "All-Pro" sim set. Its values are **Community** data and are summarized below as user/CPU, with unlisted sliders at 50/50 ([Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)).

| Group | Slider: value (user/CPU) |
|---|---|
| Game | Game Speed 50; quarters 6 min; user shot timing on FGs and FTs |
| Offense | FT difficulty 55 (inverted polarity); inside 44/50; close 44/50; mid 53/59 (later 51/57); 3PT 53/59 (later 51/57); layup 44/50; dunk-in-traffic frequency 75/75 and success 60/60; pass accuracy 40/30; alley-oop 40/35; contact shot success 60/60; ball security 45/35; body-up sensitivity 55/55; pass speed 50/50 |
| Defense | Driving contact 50/50; inside contact 50/50; layup defense takeoff 75/75 and release 75/75; jumper defense gather 35/35 and release 40/40; help defense 75/75; steal success 50/50 |
| Attributes | Acceleration 50; speed 50; durability 50; ball handling 50; hands 55; on-ball D 50; stealing 50; blocking 50; offensive and defensive rebounding 25; defensive awareness 75; defensive consistency 50; lateral quickness 50 |
| Tendencies | Inside/close 30; mid 50; take 3PT 80; post shots 50; attack basket 50; look for post 50; on-ball steals 50; throw alley-oops 25; attempt putbacks 100; back-door cuts 40 |
| Fouls | Charging 100; blocking 60; reaching 60; shooting 60; loose ball 60; illegal screen 25; over-the-back default |
| Movement | Speed and acceleration, with and without ball: all 75 max / 52 min |
| League | Morale and chemistry 10; user injury frequency 75 (author doubts it works) |
| 2K23 movement defaults (Other year) | With ball 60 max / 30 min; without ball 75 max / 35 min |

The structure matters more than the numbers. The movement pairs show that 2K maps rating to speed as **lerp(min, max, normalized rating)** with separate curves for with-ball and without-ball ([HoopsGamers 2K23](https://hoopsgamers.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more)). The inverted free-throw slider is a UX mistake. IRONRIM's Sim Dials should all use one polarity: higher means more of the named outcome.

### Rules engine: one data asset per league, a separate referee

A pro rules engine needs about 40 enforceable rules. FIBA differs mainly in quarter length, foul-out count, defensive three seconds, the ball becoming live after hitting the rim, alternating possession, timeout structure and court size ([NBA.com FIBA vs NBA](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules)). IRONRIM's league can use its own rule names, but the parameters below are the ones players will expect. Items marked [U] in the research were not verified against a fetched rulebook page and need checking before implementation.

| Parameter | Pro (NBA-style) | International (FIBA-style) |
|---|---|---|
| Periods | 4 × 12 min | 4 × 10 min |
| Overtime | 5 min, repeated | 5 min [U]; counts as Q4 for team fouls |
| Shot clock | 24 s; must hit the rim; 14 s reset on offensive rebound off the rim | 24 s; similar 14 s reset [U] |
| "Greater of current or 14" | Defensive foul with frontcourt inbound, defensive 3 s, defensive kick | [U] |
| Shot clock off | When 24 s or less remain after a change of possession | [U] |
| Backcourt | 8 s; over-and-back | 8 s |
| Offensive 3 s | Yes | Yes [U] |
| Defensive 3 s | Yes: technical, 1 FT, offense keeps ball | No |
| Inbound | 5 s | 5 s [U] |
| Closely guarded | 5 s back-to-basket dribble below FT line | 5 s holding while closely guarded [U] |
| Goaltending | No touch once ball is on or in the cylinder | Ball is live once it hits the rim |
| Team-foul bonus | 5th per quarter, 4th per OT; one "free" foul in the last 2:00 if under quota | 5th per quarter |
| Offensive foul | Not a team foul | Counts as a team foul [U] |
| Foul out | 6 personals (2 technicals = ejection) | 5 fouls of any kind |
| Restricted area | 4 ft radius | 1.25 m radius |
| FT time limit | 10 s | 5 s [U] |
| Timeouts | 7 per game; max 4 in Q4; max 2 after 3:00 of Q4; 2 per OT; 1:15 long | 2 first half, 3 second half, max 2 in last 2:00 |
| Late-game advance | After a timeout in the last 2:00, inbound at the 28-ft frontcourt hash | Frontcourt throw-in line [U] |
| Clock stops on made FG | Last 1:00 of Q1–Q3; last 2:00 of Q4 and OT | Last 2:00 of Q4 and OT [U] |
| Possession | Quarter-possession system after the opening tip | Alternating arrow |
| Court | 94 × 50 ft | 28 × 15 m |
| 3-point line | 23'9" (7.24 m); 22' corners | 6.75 m; 6.60 m corners |
| Lane / rim | 16 ft lane; 10 ft rim | 4.9 m lane [U]; 10 ft rim |

Sources: [NBA Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/), [NBA Rule 7](https://official.nba.com/rule-no-7-24-second-clock/), [NBA Rule 10](https://official.nba.com/rule-no-10-violations-and-penalties/), [NBA Rule 12](https://official.nba.com/rule-no-12-fouls-and-penalties/), [NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules), [Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball).

Put these in a `ULeagueRules` data asset, and keep a referee module apart from it. **The rules decide what is illegal. The referee decides whether it gets called**, using the per-foul-type rates from the Sim Dials. That mirrors 2K's own split between rules and foul sliders. Unit-test the edge cases that are most often mis-implemented: the "greater of current or 14" reset, the shot clock turning off inside 24 seconds, a ball in flight at the buzzer, a foul on the shooter at expiry, the last-2-minute clock stop on made baskets and the free foul under quota.

### Cameras are a few rig types with one shared parameter block

A community guide lists 2K20's gameplay camera presets as **Drive, High, Nosebleeds, Parametric, Player Lock, Side, Skybox, Swivel, 2K and 2K Low**. Every camera shares about **seven tunable parameters: zoom, height, key zoom, rev angle, auto flip, fix height and flip style** ([TwinFinite](https://twinfinite.net/guides/nba-2k20-how-to-change-camera-angles/), snippet). Broadcast is a long-running series option, and its absence from that list is probably truncation. Later years added Broadcast Zoom, Rail, Courtside and On-Court ([NBA2KW 2K23](https://nba2kw.com/nba-2k23-guide-best-camera-angle-pros-cons-change-mycareer-sesttings-more), Other year). One forum user's preferred values were **Zoom 1 / Height 6** with key zoom on for the default sideline camera, **Zoom 1 / Height 8** for broadcast, and **Zoom 10 / Height 5** for the overhead view ([NBA-Live forums](https://www.forums.nba-live.com/viewtopic.php?p=1984728), Community). No source gives per-mode default cameras, FOV values or replay logic. The sliders are unitless.

**IRONRIM cameras.** Build one rail-and-boom rig in a custom camera manager with a data asset per preset (Broadcast, Low Broadcast, Overhead, Behind-Player, Sideline Tight). Read the parameter names as follows. Key zoom pushes in when play settles in the half court. Auto flip swaps the view on a possession change so the offense always attacks "up" the screen. Fix height locks elevation. Use a behind-the-player rig as the default for the single-athlete career mode and a sideline rig for team play. That split is an inference, but it is the obvious fit.

### HUD feedback lives at the athlete's feet

2K20's live feedback sits in world space around the player rather than in the screen corners. The release meter sits beside the shooter. The steal ring and the lean arrow sit under the ball handler. The stamina bar flashes when he over-sprints. A post-shot grade covers timing and contest ([Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers tracker](https://hoopsgamers.com/?p=19683)). The contest moved toward a **coverage percentage**. For reference, 2K19's label bands were **0% wide open, under 20% open, 20–65% light, 65–90% heavy and over 90% smothered**. Players could pick the release pop effect from three cosmetic styles. The demo meter was **enlarged** after feedback. A perfect release is **visible to every player online**, which turns a timing skill into a public status signal ([Hoops Gamers tracker](https://hoopsgamers.com/?p=19683)). Bleacher Report still found the meter and the dribble indicators "a bit small" ([Bleacher Report](https://bleacherreport.com/articles/2852684-nba-2k20-review-gameplay-videos-features-and-impressions)). No source documents the score bug, end-of-quarter cards or the exact meter shape.

**IRONRIM HUD.** Keep two-stage feedback. The first stage is instant: the Release Arc fill and a Snap pop. The second comes after release: a timing word plus a coverage label and percentage. That split separates "did I time it" from "was it a good shot," and it is the strongest learning loop in the game. Make the arc, the Grip Halo and the Lean Tell scalable, with a large default size. Design the score bug independently, as a standard broadcast layout with team abbreviations, score, period, game and shot clocks, timeouts and fouls.

### Audio sells the broadcast: scale, rotation and a reactive crowd

2K's launch post claimed **60,000+ new dialogue lines** and **2,000+ arena-specific crowd reactions** ([2K blog](https://2k.com/en-US/blog/nba-2k20-out-now/), snippet). The booth model is a pre-game and halftime studio show, a **rotating in-game booth** with one lead play-by-play voice and several color analysts, a sideline reporter for interviews, and a separate booth for the women's league ([Wikipedia](https://en.wikipedia.org/wiki/NBA_2K20); [Push Square](https://pushsquare.com/reviews/ps4/nba_2k20)). Rotating crews arrived in 2K17 to keep audio fresh, and the momentum-reactive crowd (quieting during an away run, emptying in blowouts) dates from the same year ([GameSpot](https://www.gamespot.com/articles/nba-2k17-rotates-its-commentary-teams-to-keep-thin/1100-6443430/), snippet). Critics called the booth the best in sports games. The complaints were repetition when playing the same team, awkward interview pauses and an uncanny-valley studio show ([Push Square](https://pushsquare.com/reviews/ps4/nba_2k20); [Bleacher Report](https://bleacherreport.com/articles/2852684-nba-2k20-review-gameplay-videos-features-and-impressions)). No 2K20 haptics design was found, which makes haptics an open differentiator.

**IRONRIM audio.** Drive the crowd from four inputs: score margin, time remaining with a clutch multiplier in the last two minutes of close games, the recent run differential, and which team has the ball. Layer swells, groans, dead-ball chants and an emptying arena on top. Commentary is an event bus feeding a stat tracker and a storyline selector. The selector picks priority-weighted talking points, with cooldowns kept **per team and per season, not per game**, because repetition with one team was the main failure. Play-by-play reacts to events and color commentary fills dead balls. Two small rotating booths give more variety per recorded line than one large booth. All voices, music and crowd chants must be original or properly licensed.

### Modes: the feel lives in three of them

2K20 shipped:

- **Offline:** exhibition, a women's league in exhibition and season only, a franchise mode with up to **36 teams** (six expansion slots), a narrative GM mode built on action points, and a tutorial mode critics called one of the best in sports.
- **Story career:** about **two hours of celebrity-cast cutscenes**.
- **Online hub:** a neighborhood with pickup courts, a walk-on 5v5 mode with **5-minute quarters and no matchmaking**, and organized 5v5 and 3v3 team play.
- **Card collecting:** a card mode with casino-style reward minigames.

Sources: [Wikipedia](https://en.wikipedia.org/wiki/NBA_2K20), [Game Informer review](https://www.gameinformer.com/review/nba-2k20/nba-2k20-review-a-game-of-runs), [Hoops Gamers](https://hoopsgamers.com/nba-2k20-neighborhood-park-details-news-new-features-trailer-park-rep-3v3-pro-am-more), [NBA-Live](https://www.nba-live.com/mto-a-week-playing-in-the-rec/).

A **100,000-currency premium bonus took a career player from 60 to 83 OVR**, which shows how spending bypassed the grind ([Digital Trends](https://digitaltrends.com/gaming/nba-2k20-review)). The casino-style trailer was pulled from public listing after criticism ([Wikipedia](https://en.wikipedia.org/wiki/NBA_2K20)). **All 2K20 multiplayer servers shut down on 12/31/2021**, which also ended the online parts of career mode ([Microsoft Store](https://www.microsoft.com/en-sg/p/nba-2k20/9p9kn2g4m2w0), snippet).

For IRONRIM, the feel lives in three places: the 5v5 broadcast game, the single-athlete career loop with a behind-the-player camera, and short 2v2/3v3 street games. All three can share one gameplay core. The card economy, the online hub and the cinematic story are the most expensive parts and the parts reviewers complained about most. They belong after the core ships, if ever. **Offline-first protects the game's life.** Whatever IRONRIM sells as "the mode" must keep working after any server is switched off.

### Reception: the court was praised, everything around it was not

| Outlet | Score | Key point |
|---|---|---|
| Metacritic | Xbox One 80, PS4 78, PC 74 | — |
| Game Informer | 8.5/10 | Deep, satisfying scoring paths; branching finishes; physical defense; jumbled post animations |
| GameRevolution | 4.5/5 | — |
| IGN | 7.8/10 | Best at basketball, "loses focus off of the court" |
| Push Square | 7/10 | "Best-playing basketball simulation ever made"; tone-deaf microtransactions |
| Wccftech | 8.5 | Improved builder |
| Digital Trends | — | Too similar to 2K19; **17 straight mid-range misses** in practice; heavy stamina; **over 2 minutes to load career mode and over 1 minute per game** |

Sources: [Wikipedia](https://en.wikipedia.org/wiki/NBA_2K20), [Game Informer](https://www.gameinformer.com/review/nba-2k20/nba-2k20-review-a-game-of-runs), [Push Square](https://pushsquare.com/reviews/ps4/nba_2k20), [Wccftech](https://wccftech.com/review/nba-2k20-veteran-comeback/), [Digital Trends](https://digitaltrends.com/gaming/nba-2k20-review), [OpenCritic](https://opencritic.com/game/8216/nba-2k20/reviews).

Performance problems clustered in exactly the wrong moments. On PS4 Pro, frame drops and stutter were **worst in the final minutes of close games, in crowded paints and with under 5 seconds on the shot clock**, as of version 1.06. Patch 1.08 headlined a fix ([AltChar](https://www.altchar.com/game-news/nba-2k20-still-suffers-from-performance-issues-on-ps4-pro-aXcQT0Q9dz0d); [NBA2KW](https://nba2kw.com/nba-2k20-patch-8-notes-details-ps4-pro-lag-myplayer-nation-more-ps4-xbox-one)). No verified frame-rate or latency measurement of 2K20 exists. 2K21 next-gen ran **60 fps gameplay and 30 fps replays** ([ResetEra Digital Foundry thread](https://resetera.com/threads/digital-foundry-nba-2k21-a-proper-generational-leap-plus-ps5-series-x-series-s-analysis.338188/), Other year). IRONRIM should budget against the densest clutch moment, not average play. The release-timing path should run on a fixed clock that a frame dip cannot move.
