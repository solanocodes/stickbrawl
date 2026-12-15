# NBA 2K20 Team AI, Strategy, Sliders, Simulation and the Basketball Rules Engine

Scope: NBA 2K20 (Visual Concepts / 2K, released Sept 6, 2019, per [Wikipedia](https://en.wikipedia.org/wiki/NBA_2K20)), plus NBA/FIBA rules. These notes are for an original UE5 basketball game.

Labels used throughout:
- **[Official]**: a 2K/Visual Concepts statement (usually Mike Wang, quoted by press) or an official NBA rulebook page.
- **[Community]**: forum players' measurements, slider sets or reports.
- **[Inferred]**: my own reasoning from the cited material.
- **[Other year]**: comes from a different 2K title, named each time.

Source access caveat: Operation Sports articles and forums, NBA-Live forums and web.archive.org all returned 403 errors or were blocked. No dedicated 2K20 "Courtside Report" (the series name 2K used from 2K21 on) could be retrieved. Official 2K20 design intent therefore comes mainly from Game Informer's preview, which quotes gameplay director Mike Wang. Community slider data comes mainly from one fully retrieved 2K20 slider document, "Rudy's NBA 2K20 All-Pro Sliders" (a Google Doc PDF that links back to Operation Sports explainer threads).

---

## 1. Offensive AI: play-calling, freelance, pick-and-roll, spacing, ball-handler decisions, off-ball movement, transition, clock management

### Takeaway
2K20's offense runs on a **dynamic freelance engine**: rule-based motion sets that read the floor and keep creating off-ball screens and cuts to free the best players (the user's best players, when a user controls the team). Layered on top are called set plays and a new quick-play wheel. How often the CPU drives, shoots, posts up or passes is steered by per-player **tendency** values (also exposed as global tendency sliders) and by how the **defense-strength sliders** price each option. Raise the price of rim attacks and the CPU kicks out more; lower it and the CPU forces the paint.

### Cited Findings
**Play-calling, freelance and quick plays**
- [Official] 2K20 added "a new dynamic freelance engine" that makes AI teammates smarter off the ball. It centres on the user's best players and generates off-ball screens and cuts to free them for open looks — [Game Informer, 7 major gameplay changes (Mike Wang)](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Official] New "play action" buttons call common actions quickly, such as **floppy**, **receive screen** and **isolation**. Players can save **8 favourite quick plays** — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Community] Operation Sports said freelances, and most other coach-settings elements, were better explained in 2K20. It also said the game mimics players lining up further beyond the 3-point line, which spreads the floor (from search snippet; the page returned 403 on fetch) — [Operation Sports "Freelance"](https://www.operationsports.com/Freelance/)
- [Community] One 2K20 slider author builds a whole slider set around **Coach Settings → Auto play calling**, so CPU play selection is automatic by default and interacts with the sliders — [Rudy's NBA 2K20 All-Pro Sliders (Google Doc)](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Community] A retrospective by the same author praises 2K20's "conceptual" play over later 2Ks, which he calls "heavy play call" games without fast-moving conceptual offense. He also says that "real defensive matchups (instead of PG auto guarding PG)" is something later games still lack. That wording suggests 2K defaults to positional matchups — [Rudy's doc, "Revisiting NBA 2K20"](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)

**Shooting decisions and shot resolution**
- [Official] Offline CPU shooting in 2K20 uses **the same shot-timing mechanics as human players**, replacing the old "Real Player Percentage" model. Wang said the old system "could often lead to robotic, predictable outcomes" — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Community] The balance between the defense-strength sliders shapes CPU decisions. If **Jump Shot Defense Strength (Gather)** is at or below **Layup Defense Strength (Takeoff)**, the CPU drives and kicks, takes pull-ups and makes more passes before shooting. If layup defense is set lower than jump-shot gather, the CPU forces its way into the paint, ignores perimeter shooters and moves the ball less. Layup defense set too high makes the CPU hesitant to drive — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Community] Turning **Help Defense** up (75) produces more paint help and therefore more open kick-outs. Cutting the global **Inside/Close shot tendency** to 30 and raising **Take 3PT** to 80 moves CPU shot distribution toward the 2018-19 NBA profile — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Community] The same author's real-NBA targets (2018-19 season): FG% 66% at 0-3 ft; about 40-41% at 3-10, 10-16 and 16 ft-to-3PT; 35.5% on threes. He also lists a shot-distribution profile — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf), citing [Basketball-Reference 2019](https://www.basketball-reference.com/leagues/NBA_2019.html)

**Ball handling, finishing and pick-and-roll offense**
- [Official] 2K20 added **27 Signature Dribble Styles** (Base, Big, Power, Quick, Slasher, Shifty, plus player-specific styles), a "size-up" mechanic for chaining standing dribble moves, and expanded triple-threat moves — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Official] A new **gather** system lets a player start an advanced gather, read the defense, then re-choose the finish at takeoff (for example, euro to floater). "Gather resolutions" penalise forcing a gather into traffic (jam-ups) and reward gathers into open space — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Official] Off-ball **juke moves** (fake first step, spin, stutter, chainable) return. Defenders can counter with **off-ball collisions**. The **screen system was reworked** so that help defenders can navigate around screeners without getting pulled into animations — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)

**Transition**
- [Community] In a 2025-era replay, the community author found 2K20's transition far stronger than later titles: "after every rebound players are sprinting down the floor." He logged **25 combined transition points in a 6-minute-quarter game** and **38 fast-break points** in another. He also found the ball "more loose and live" (more deflections and tips), elite scorers "more dominant", baseline drives too easy, a weaker drive-and-kick game, and a bigger post game — [Rudy's doc, "Revisiting NBA 2K20"](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)

**Team-AI architecture references (not 2K)**
- [Other source] GDC AI Summit talk by Dave Mark, "Spatial Knowledge Representation through Modular Scalable Influence Maps": data-driven influence maps that tell agents what is around them and where to act. A general technique that suits floor spacing and help positioning (summary from search snippet) — [GDC Vault](https://gdcvault.com/play/1025243/contactUs)
- [Other source] Cornell research uses density functional theory to suggest the best position for each basketball player in a given scenario (search snippet) — [Cornell News](https://news.cornell.edu/index%2ephp/node/326068)

### Inferences
- [Inferred] 2K20's offense likely has three layers: (1) a **play layer** with auto or manual play-calling, set plays, quick plays and freelance sets; (2) a **freelance/positioning layer** that keeps spacing, sets screens and triggers cuts based on reads; (3) a **ball-handler decision layer** that weights drive, shoot, pass and post by player tendencies × global tendency sliders × estimated success. Estimated success is itself shaped by the defense-strength and help sliders. A UE5 version could be a utility-AI ball-handler fed by an influence map for spacing, plus a play-script system (a node graph of actions: screens, cuts, relocations, with triggers such as "if denied → backdoor").
- [Inferred] Because CPU shots in 2K20 resolve through the same timing model as users, a clean design gives every shooter (human or AI) one shared shot-probability function: rating × shot zone × contest × timing quality × fatigue × slider multipliers. The AI then samples a "timing quality" distribution conditioned on its ratings and difficulty level.
- [Inferred] "Offensive/Defensive Awareness" and "Consistency" sliders (see section 5) suggest the CPU's decision quality and its game-to-game variance are tunable separately from raw ratings.

### Gaps
- No primary 2K20 source was found on **end-of-quarter / end-of-game clock management** (2-for-1s, holding for the last shot, intentional fouling, timeout usage). The 2K20 behaviour is undocumented in what could be retrieved.
- No 2K20 documentation was found on the **pick-and-roll ball-handler read tree** (reject screen, snake, split, pocket pass, short-roll), or on how the freelance engine picks between sets (e.g., Motion vs. 4-Out vs. Pace-and-Space).
- No 2K20 documentation was found on the **individual player tendency list** (2K roster editors expose dozens of per-player tendencies such as drive direction or step-back frequency). That data was not reachable this session.
- No basketball-specific GDC talk by Visual Concepts or EA on team AI was found.

---

## 2. Defensive AI: schemes, pick-and-roll coverages, help rotations, closeouts, double teams, matchups, pressure, transition defense

### Takeaway
2K20's defense mixes ratings-driven AI positioning with coach-level scheme settings: pick-and-roll coverages (over/under, hedges, switch, ice, trap, "stay home") and pressure settings. On top of those, slider-exposed strengths separate **closeout intensity** (animation and aggression) from **contest effectiveness** (effect on shot %), and **help-defense strength**/awareness drives rotations. Defense was overseen by Scott O'Gallagher (community-reported).

### Cited Findings
**New 2K20 defensive systems**
- [Official] **Read & React Defense**: a small arrow under the ball handler shows which way he is leaning or heading. How early it appears depends on the defender's ability — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Official] **Steal-risk icon**: a solid ring means a steal attempt is risky, broken lines mean a much higher success chance. Wang wanted players to "pick their spots" instead of spamming steal — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20). A community replay confirms the ring changes to a flashing broken circle when the ball handler is vulnerable — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Official] **Transition defense was reworked**, with new options for guarding the perimeter against breakaway threes — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Official] Paint defense gained "hundreds" of new in-air collision animations, hard fouls, grab blocks and swats. Post defense got an expanded **body-up** system against spins, drives, drop-steps and hop-steps — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)

**Pick-and-roll coverage options**
- [Community, snippet only] An Operation Sports video with Scott O'Gallagher covers 2K20 pick-and-roll and off-ball screen defense: **hard hedge, soft hedge, catch hedge, switch, ice** (page returned 403 on fetch; terms from search snippet) — [Operation Sports](https://operationsports.com/how-to-successfully-defend-the-pick-and-roll-off-ball-screens-in-nba-2k20-with-scott-ogallagher)
- [Community, snippet only] An NBA-Live forum "Defense Dictionary" for 2K20 describes several presets (page returned 403; from search snippets):
  - **"Switch Everything"** is useful when the opponent keeps running pick-and-roll but "will mess up your match-ups".
  - **"Auto Trans"** is a new 2K20 setting.
  - **"Stay Home Under"** is a new 2K20 setting that avoids double teams and goes under screens.
  - Several entries were marked unclear by the author.
  — [NBA-Live forums, OTFC "Defense Dictionary"](https://forums.nba-live.com/viewtopic.php?p=1982922)
- [Other year, 2K21] Hard hedge makes the ball handler step back and hesitate. In a soft hedge the big recovers to his man after one dribble — summarised in search results from [GamerJournalist 2K21 PnR tips](https://gamerjournalist.com/nba-2k21-pick-and-roll-defensive-tips/)
- [Other year, 2K17] Community rule of thumb: go **over** screens against good shooters and **under** against poor shooters — [OS 2K17 PnR defense guide](https://forums.operationsports.com/forums/nba-2k-basketball/892013-nba-2k17-pick-roll-defense-guide.html) (search snippet)
- [Community] The author of the 2K20 retrospective calls 2K20's pick-and-roll defense sound. He blames the later decline (2K21-2K22, "worst PNR defence ever") partly on Scott O'Gallagher, who had been "in charge of defence", leaving for Madden — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)

**Closeouts, contests and help (as revealed by sliders)**
- [Community, from OS slider-explainer threads summarised in Rudy's doc]
  - **Jump Shot Defense Strength (Gather/Takeoff)** controls **closeout intensity**. At 0, defenders close out weakly with hands down. At 100, they jump out with hands up. This slider does not change shot %.
  - **(Release)** controls **contest effectiveness**. At 0, players still hit contested shots. At 100, contested shots miss more.
  - Setting gather too low leaves too many open perimeter players, weakens defense against pick-and-roll and pick-and-fade, and reduces jump-shot animation variety.
  - Source: [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf), linking the [OS "shot defense strength sliders explained" thread](https://forums.operationsports.com/forums/nba-2k-basketball-sliders/842866-shot-defense-strength-sliders-explained.html)
- [Community] **Defensive Awareness** (attribute slider) "will help on rotations". **Help Defense** strength raises paint help. **Hands** governs deflections and stolen passes — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Community] Defensive "stickiness" is tuned with **Body-Up Sensitivity**, **On-Ball Defense** and **Lateral Quickness** (adjust lateral quickness only as a last resort). **Driving Contact Shot Frequency** together with **Acceleration** decide the "defender halo" on drives: high values give catch-up contact animations, low values let ball handlers break away — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Community/press] Review notes from search summaries:
  - Teammates are inconsistent on defence and "often let opponents drive right past them".
  - Some players turn their back to the ball handler, which is fixed by holding the intense-D trigger.
  - The CPU offense was "bumped up" and punishes gambling.
  - The CPU better fits the style of the team it controls.

  Which review says which could not be pinned down; the candidates are [Bleacher Report](https://bleacherreport.com/articles/2852684-nba-2k20-review-gameplay-videos-features-and-impressions), [WeGotThisCovered](https://wegotthiscovered.com/gaming/nba-2k20-review/), [GodIsAGeek](https://godisageek.com/reviews/nba-2k20-review) and [TheXboxHub](https://www.thexboxhub.com/?p=98064). Treat as anecdotal.

### Inferences
- [Inferred] A reimplementation should model each defender as a **per-possession assignment** (man or zone spot) plus a **coverage policy** per action type (on-ball screen: over/under/hedge(hard/soft/catch)/switch/ice/trap/drop; off-ball screen: chase/switch/stay). Help logic is a priority queue: stop the ball at the rim, then tag the roller, then x-out/rotate, then recover. Each step is gated by a defensive-awareness roll and by a global help-strength scalar.
- [Inferred] Splitting the contest model into **closeout effort** (animation choice, aggression, chance of a blow-by) and **contest effect** (shot-make penalty) is worth copying. Tuning space and defense separately from shot % is exactly what made 2K's sliders tunable.
- [Inferred] "Stay Home" style settings mean each scheme also defines **who is allowed to help** (e.g., do not help off elite shooters), which is a per-matchup flag.

### Gaps
- The full 2K20 Defensive Settings menu (exact option list and per-player overrides such as key-player focus, double-team triggers, deny/sag pressure levels, zone types such as 2-3/3-2/1-3-1) could not be verified. The primary pages (OS, NBA-Live) were blocked.
- No 2K source explains how the CPU picks defensive matchups or when it auto-switches. The community comment about "PG auto guarding PG" refers to later 2K titles.
- No official description was found of how CPU teams choose zone vs man or change coverage during a game.

---

## 3. Coach settings and strategy options (tempo, boards, pressure, focus, substitutions, minutes, fatigue)

### Takeaway
2K20 has a Coach Gameplan with team-level dials, as confirmed by community posts:
- **Offensive Tempo** (Patient / Balanced / Shoot at Will)
- **Defensive Focus** (Loose / Neutral / Aggressive)
- **Crash Offensive Boards** (Limit Transition / Some Crash / Play Physical) and Crash Defensive Boards
- play-calling (auto/manual)
- defensive scheme presets

In MyGM, access to these menus is gated behind head-coach rapport. Substitution and minutes logic is largely undocumented in retrievable sources.

### Cited Findings
- [Community, snippet only] A 2K20 MyLeague player lists the Coach Gameplan options as **Offensive Tempo: Patient / Balanced / Shoot at Will**, **Defensive Focus: Loose / Neutral / Aggressive**, **Crash Offensive Boards: Limit Transition / Some Crash / Play Physical**, plus Crash Defensive Boards options (page returned 403; from search snippet) — [OS thread "2k20 myleague help n00b"](https://forums.operationsports.com/forums/nba-2k-basketball/968270-2k20-myleague-help-n00b.html?nojs=1)
- [Community, snippet only] One NBA-Live thread suggests setting offensive-rebound tactics to crash only for teams with strong rebounders and leaving the rest on auto. An OS slider thread argues against setting every team's tempo to "push", which implies tempo is a per-team setting — summarised in search results from [NBA-Live forums](https://forums.nba-live.com/viewtopic.php?p=2008702) and [OS](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/nba-2k-basketball-sliders/881887-2k20-myleague-community-slider-set-user-v-user-and-user-v-cpu?p=23771686)
- [Official, via press] In 2K20 MyGM, "a strong enough rapport with the head coach is required to access the coach gameplan menus". Relationships now extend to roster, staff, owner and rival GMs — [Game Informer MyGM/MyLeague preview](https://www.gameinformer.com/index.php/preview/2019/07/29/nba-2k20-introduces-big-changes-for-the-mygm-and-myleague-modes)
- [Official] Stamina model: a flashing yellow warning appears below a threshold. After that, sprinting drops to run speed and drains stamina faster. Wang: "Once hit, you'll quickly ramp down to a run speed and get tired much faster." — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Community] Coach settings → **Auto play calling** is the community baseline for sim play — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Other year, 2K23] Defensive settings live under Pause → Game Plan → Defensive Settings, and include On-Ball Pressure (e.g., "Smother") and Off-Ball Pressure (e.g., "Tight") — summarised in search results from [PlayStation Compete 2K23 article](https://compete.playstation.com/en-us/nba_2k23/articles/228784)
- [Other year, 2K23] The simulation section adds **Player Fatigue Rate**, **Player Recovery Rate** and **Team Pace** sliders — summarised in search results from [HoopsGamers/nba2kw 2K23 MyNBA settings](https://nba2kw.com/nba-2k23-mynba-eras-settings-explained)

### Inferences
- [Inferred] Minimum coach model for the original game:
  - **Pace** (target seconds per possession, plus how willing the team is to take early-clock shots).
  - **Offensive rebounding**: number of crashers vs. players sent back, a trade-off against transition defense ("Limit Transition").
  - **Defensive focus/pressure**: on-ball distance, gambling for steals, risk of reach fouls.
  - **Play-calling mode**: auto, freelance-only, or a set-play list weighted by players' hot zones.
  - **Defensive scheme**: man/zone and a PnR coverage per opponent player.
  - **Substitution policy**: fatigue threshold, minutes targets, foul-trouble rules.
  - **Timeouts policy**: stop runs, advance the ball late in games.
- [Inferred] Gating coach menus behind relationships (MyGM) is a career-mode design hook separate from the sim engine.

### Gaps
- No retrievable 2K20 source documents the **substitution settings**: minutes-distribution sliders, "sub on fatigue %" thresholds, foul-trouble logic or rotation depth. Later 2Ks expose per-player minutes and rotation menus, but 2K20 specifics were not verified.
- No exact behavioural definition was found for each tempo, focus or crash option (e.g., how many players crash at "Play Physical").

---

## 4. Difficulty levels (Rookie → Hall of Fame) and what they change

### Takeaway
2K difficulty levels (Rookie, Pro, All-Star, Superstar, Hall of Fame) act mainly as **preset slider tables**: CPU success, ball security, awareness and foul-call frequency go up while user success goes down. A 2K community/dev figure also reportedly confirmed that **hidden tuning depends on the starting difficulty**, so a custom-slidered All-Star game is not the same as an equally slidered Superstar game. Exact 2K20 per-level tables were not found; the 2K23 table below shows the structure.

### Cited Findings
- [Community-reported dev statement] "Da_Czar confirmed the difficulty where you start matters. Behind the scenes tuning and adjustments are based on initial difficulty." Many community sets therefore say "start on Hall of Fame (or All-Star), then adjust" — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf); also [Shady's 2K20 sim sliders thread](https://www.forums.nba-live.com/viewtopic.php?p=1982846) (search snippet)
- [Other year, 2K23; structure likely similar] Default slider values by difficulty (CPU then User; R=Rookie, P=Pro, AS=All-Star, SS=Superstar, HOF) — [HoopsGamers (formerly nba2kw) 2K23 slider list](https://hoopsgamers.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more):

| Slider group | CPU R/P/AS/SS/HOF | User R/P/AS/SS/HOF |
|---|---|---|
| Inside/Close/Mid/3PT/Layup/Alley-oop/Contact shot success | 30/47/50/53/56 | 70/54/52/50/50 |
| Dunk in Traffic Success | 25/50/52/54/56 | 50 all |
| Ball Security | 0/80/80/90/100 | 100/80/50/50/50 |
| Shot Timing Impact | 0/50/50/50/50 | 50 all |
| Driving & Inside Contact Shot Freq | 35/40/45/50/50 | 65/60/55/50/50 |
| Layup & Jump Shot Defense Strength (all four) | 70/60/50/50/50 | 30/40/50/50/50 |
| Steal Success | 40/50/50/50/50 | 50 all |
| CPU Stealing/Blocking attr | 10/40/50/50/50 | (user 50) |
| CPU Off. Awareness / Def. Awareness | 10/30/50/50/50 ; 10/30/40/50/50 | (user 50) |
| CPU Off./Def. Consistency | 20/30/50/50/50 | (user 50) |
| CPU Hustle, Hands, Off/Def Rebounding | 30/40/50/50/50 | (user 50) |
| CPU Acceleration, Ball Handling, On-Ball D, Lateral Quickness | 40/45/50/50/50 | (user 50) |
| Contest Shots tendency | 25/35/45/50/50 | 60/55/50/45/40 |
| Foul freq (both sides): Over-the-back / Charging / Blocking / Reaching / Shooting / Loose-ball / Illegal screen | 30-40-50-50-50 / 20-30-40-50-50 / 20-30-40-50-50 / 30-40-60-70-70 / 30-50-90-90-90 / 30-40-50-60-60 / 50 all | same |

  The 2K23 source also lists a Semi-Pro level, omitted above. Its table had one mislabelled row (Layup Defense Strength Takeoff), which was corrected by the summariser.
- [Community, 2K20] Rudy's 2K20 doc says "start on ALL-PRO … sliders are user/cpu and are all 50/50 default unless stated otherwise" — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Official, MyGM only] MyGM difficulty also changes how restrictive Action Points are, and the leaderboard tracking length (5/10/15 years for Easy/Medium/Hard) — [Game Informer MyGM preview](https://www.gameinformer.com/index.php/preview/2019/07/29/nba-2k20-introduces-big-changes-for-the-mygm-and-myleague-modes)

### Inferences
- [Inferred] "All-Pro" in Rudy's doc is almost certainly 2K's **All-Star** level; 2K's ladder is Rookie, (Semi-Pro in later years), Pro, All-Star, Superstar, Hall of Fame. At All-Star, user and CPU values sit near 50, so "50/50 default" fits that level.
- [Inferred] Design pattern to copy: difficulty = (a) a named preset of every slider for user and CPU sides, plus (b) a hidden "AI cleverness" tier (awareness, consistency, gambling, timing quality) that is not fully exposed. Keep (b) as a separate data asset so custom sliders cannot wipe it.

### Gaps
- No verified **2K20-specific** default-slider table per difficulty was found. The 2K23 values are a structural proxy only.
- No official description was found of which hidden systems scale with difficulty (e.g., CPU shot-timing quality, AI reaction times, rubber-banding).

---

## 5. Full 2K20 gameplay slider list, what each controls, and community sim values

### Takeaway
2K20 exposes roughly 70 user/CPU-paired sliders in six groups:
- **Offense**: shot success by zone and type, passing, ball security, body-up
- **Defense**: contact frequencies, the layup/jump-shot defense strength split into gather/takeoff vs release, help, steal success
- **Attributes**: global multipliers on ratings
- **Tendencies**: global multipliers on decision weights
- **Fouls**: call frequency per foul type
- **Movement**: rating-to-speed mapping curves with max/min endpoints

There are also game settings (Game Speed, quarter length) and MyLeague settings (injury, morale). These amount to the engine's internal parameter set.

### Cited Findings
**Rudy's 2K20 "All-Pro" set** (values are User/CPU; base level as above; unlisted = 50/50) — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf). Values are [Community]; slider names and descriptions are as reported by the community.

*Game settings*: Game Speed 50; Quarters 6 min (preference); User shot timing = user % on FGs and FTs with shot meter.

*Offense*
| Slider | Value U/C | What it does (community/dev notes) |
|---|---|---|
| Free Throw Difficulty | 55 / n/a | Inverted: higher = harder FTs |
| Inside Shot Success | 44/50 | At-rim makes |
| Close Shot Success | 44/50 | 3-15 ft; "per dev" affects standing layups and hook shots |
| Mid-Range Shot Success | 53/59 (51/57 later in MyLeague) | Also affects post fades |
| 3PT Success | 53/59 (51/57) | |
| Layup Success | 44/50 | |
| Dunk in Traffic Frequency | 75/75 | More dunk attempts vs layups in traffic |
| Dunk in Traffic Success | 60/60 | |
| Pass Accuracy | 40/30 | |
| Alley-Oop Success | 40/35 | |
| Contact Shot Success | 60/60 | Makes on contact (and-one) shots |
| Ball Security | 45/35 | Resistance to strips/loose balls |
| Body-Up Sensitivity | 55/55 | Higher = harder to drive past defenders |
| Pass Speed | 50/50 | |

*Defense*
| Slider | Value | Notes |
|---|---|---|
| Driving Contact Shot Frequency | 50/50 | Contact while driving; with Acceleration it sets the defender "halo" (catch-up vs breakaway) |
| Inside Contact Shot Frequency | 50/50 | 0 = uncontested layups; 100 = hard challenges, but can cause odd interrupted layups from behind |
| Layup Defense Strength (Takeoff) | 75/75 | Effort/interaction at takeoff |
| Layup Defense Strength (Release) | 75/75 | Contest effect on layup % |
| Jump Shot Defense Strength (Gather) | 35/35 | Closeout intensity/animations, not % |
| Jump Shot Defense Strength (Release) | 40/40 | Contest effect on jumper % |
| Help Defense (Strength) | 75/75 | More paint help, more kick-outs |
| Steal (Success) | 50/50 | |

*Attributes* (global scalars on player ratings): Acceleration 50 (affects off-ball more than on-ball; raise this rather than Speed if the game feels sluggish); Speed 50 (bigger effect without the ball); Durability 50 ("very few injuries on default"); Ball Handling 50; Hands 55 (deflections, stealing passes); On-Ball Defense 50; Stealing 50; Blocking 50; Offensive Rebounding 25 and Defensive Rebounding 25 (lower = less rebound "warping"/aggression); Defensive Awareness 75 (helps rotations); Defensive Consistency 50; Lateral Quickness 50.

*Tendencies* (same value for user and CPU): Inside/Close Shots 30 (lower may increase kick-outs off rebounds); Mid-Range 50; Take 3PT 80; Post Shots 50; Attack Basket 50; Look For Post 50; Go For On-Ball Steals 50; Throw Alley-Oops 25; Attempt Putbacks 100; Back Door Cuts 40.

*Fouls* (higher = more calls; 50 default unless listed): Charging 100; Blocking 60; Reaching 60; Shooting 60; Loose Ball 60; Illegal Screen 25 (Over-the-Back left at default).

*Movement* (all 75 max / 52 min): Speed with Ball Max/Min, Acceleration with Ball Max/Min, Speed without Ball Max/Min, Acceleration without Ball Max/Min. "Increase max to boost speedy players. Min affects slow bigs more. Too low = quicksand." To get more separation, raise acceleration and movement sliders; to soften defense, lower body-up, on-ball defense and (last resort) lateral quickness.

*MyLeague*: Morale & Chemistry Difficulty and Effects 10; User Injury Frequency 75 (the author doubts the injury sliders work).

**Other 2K20 community sets**
- [Community] Operation Sports 2K20 sets include a community MyLeague set (User-v-User and User-v-CPU) and a "Realistic Shot Distribution Sliders (2K20)" thread, but their values could not be retrieved (403) — [OS community set](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/nba-2k-basketball-sliders/881887-2k20-myleague-community-slider-set-user-v-user-and-user-v-cpu?p=23843376); [OS shot-distribution thread](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/nba-2k-basketball-sliders/886718-realistic-shot-distribution-sliders-2k20?p=23868952); [OS news write-up](https://operationsports.com/it-came-from-the-forums-nba-2k20-myleague-slider-set)
- [Other year, 2K23] Additional slider names likely present in the same family (not confirmed for 2K20):
  - Offense: **Shot Coverage Impact** (how much openness or contest matters) and **Shot Timing Impact** (how much meter timing matters)
  - Attributes: **Vertical, Strength, Stamina, Hustle, Dunking Ability, Offensive Awareness, Offensive Consistency, Fatigue Rate**
  - Tendencies: **Take Close Shots** split from Inside, **Attempt Dunks, Play Passing Lanes, Contest Shots**
  - Fouls: **Over the Back**
  - Source: [HoopsGamers 2K23 slider list](https://hoopsgamers.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more)
- [Other year, 2K23] Default movement curves: Speed/Accel **with ball 60 max / 30 min**, **without ball 75 max / 35 min** — [HoopsGamers 2K23](https://hoopsgamers.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more)

### Inferences
- [Inferred] The slider set maps onto an engine parameter schema:
  - **ShotSuccess[zone/type][side]** multipliers
  - **ContestModel** {closeoutEffort, contestEffect} × {layup, jumper}
  - **ContactModel** {drivingContactFreq, insideContactFreq, bodyUpSensitivity, contactShotSuccess}
  - **BallSecurity / StealSuccess / Hands**
  - **PassModel** {accuracy, speed}
  - **AttributeScalars[rating]**
  - **TendencyScalars[decision]**
  - **FoulCallRates[type]**
  - **MovementCurves** {withBall, withoutBall} × {speed, accel} × {maxRatingValue, minRatingValue}
  - **GameSpeed** as a global animation/time scale
  In UE5 this fits a DataAsset per difficulty plus per-side overrides, read by gameplay systems.
- [Inferred] 2K's movement sliders imply speed = lerp(minSliderValue, maxSliderValue, normalisedRating). That is a simple, tunable rating-to-speed curve worth reproducing.
- [Inferred] The "free throw difficulty is inverted" quirk is a UX lesson: keep slider polarity consistent (higher = more of the named outcome).

### Gaps
- No complete 2K20 menu list with **official** default values was retrieved. Confirming whether 2K20 has Shot Coverage Impact, Shot Timing Impact, Fatigue Rate and the other later-year sliders needs the in-game menu or a 2K20-era screenshot thread.
- A search snippet claimed that on default 2K20 the CPU rarely took more than about 15 threes a game. The originating thread could not be identified, so this is unverified.

---

## 6. Teammate AI and the MyCAREER teammate grade

### Takeaway
2K20's teammate grade is a running score adjusted by tagged events. Positives include assists, good screens and screen assists, open shots, steals, blocks, good contests and defensive stops. Negatives include turnovers, bad (heavily contested or forced) shots, defensive breakdowns (your man scores), leaving your assignment, getting stripped, and bad steal or block attempts. Turnovers and breakdowns are the heaviest penalties. **Exact 2K20 point values were not found**; only qualitative 2K20 guides and later-year Low/Medium/High weights exist.

### Cited Findings
- [Community, 2K20] Selfish play such as forced shots and "hero drives" lowers the grade. Turnovers are "a massive hit", worse when the opponent scores off them — summarised from [Magic Game World 2K20 "Making the Grade"](https://magicgameworld.com/?p=38661) (search snippet)
- [Community, 2K20] Advice: stay within your position's role, take only open shots, set screens, avoid over-dribbling, sprint back after a turnover; blocks and steals raise the grade — [Magic Game World 2K20 "Getting a Good Teammate Grade"](https://www.magicgameworld.com/?p=38596)
- [Other year, 2K22-2K24] Community weight tables:
  - **High**: turnovers.
  - **Medium**: bad shot selection (very contested shot, possibly forgiven late in the shot clock), defensive breakdown (your assignment scores), stripped ball, bad defense.
  - **Low**: good screen; a **screen assist** (teammate scores off your screen) gives a bigger bump.
  - Positives: steals, assists, blocks, open shots, good contests, multiple defensive stops.
  - Sources: [Diamond Lobby 2K22](https://diamondlobby.com/nba-2k22/how-to-increase-teammate-grade-in-nba-2k22-mycareer/); [Diamond Lobby 2K24](https://diamondlobby.com/nba-2k24/how-to-get-teammate-grade-a-nba-2k24-mycareer/); [Dexerto 2K23](https://www.dexerto.com/nba-2k/nba-2k23-mycareer-how-to-increase-teammate-grade-1934143/); [nba2kw 2K24 list](https://nba2kw.com/nba-2k24-teammate-grade-mypoints-how-to-get-a-full-list-tips-more) (search snippets)
- [Other year, critique] An NBA-Live editorial argued that the "defensive breakdown" penalty seems to depend on whether the shot goes in, not on the defensive process — [NBA-Live "Fixing NBA 2K grading logic"](https://www.nba-live.com/monday-tip-off-fixing-nba-2k-grading-logic/) (search snippet)
- [Official] AI teammates' off-ball movement in 2K20 is driven by the new dynamic freelance engine, which centres on the user's best players — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)

### Inferences
- [Inferred] A fairer original design would grade **process, not outcome**: score expected-value deltas (shot quality vs. league average for that zone and contest; defensive positioning error at the moment of the shot) rather than make/miss. Weight in tiers (e.g., Low ±, Medium ±2×, High ±4×), apply a late-clock exemption for forced shots, and give a screen-assist bonus.
- [Inferred] The grade event tags (assignment lost, help rotation missed, bad shot) are the same signals the defensive and offensive AI already compute. Building one shared "play evaluator" yields both the grade and AI debugging telemetry.

### Gaps
- No primary or measured source gives **2K20 numeric point values** per event or letter-grade thresholds (A+ … F). This would need data-mining or a 2K20-era community spreadsheet, which was not found.

---

## 7. Simulation: box-score sim, fatigue, injuries, momentum

### Takeaway
Little about 2K20's off-screen sim engine is public. What is documented:
- MyLeague can **force winners** in sims.
- 2K20 MyLeague has injury and morale/chemistry settings (community reports doubt the injury sliders work, and say simulated games produce more injuries than played ones).
- Live-game stamina has a hard threshold that drops sprint to run.
- Takeover meters act as an in-game momentum/hot-streak system.
Later 2Ks expose sim sliders (fatigue rate, recovery rate, team pace), which shows the parameter shape.

### Cited Findings
- [Official, via press] 2K20 MyLeague sims gain a **"force winners"** option. Draft classes and player DNA tools were improved. Injuries are tracked across a player's career — [Game Informer MyGM/MyLeague preview](https://www.gameinformer.com/index.php/preview/2019/07/29/nba-2k20-introduces-big-changes-for-the-mygm-and-myleague-modes)
- [Official, via press] MyGM morale/chemistry was revamped, and **personality badges** (Media Ringmaster, Warm Weather Fan, Finance Savvy) steer free-agent decisions — [Game Informer MyGM preview](https://www.gameinformer.com/index.php/preview/2019/07/29/nba-2k20-introduces-big-changes-for-the-mygm-and-myleague-modes)
- [Official] **Takeover** returns, rebalanced to feel fair across positions and playstyles. Badges were overhauled to about **80** — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Official] Stamina threshold behaviour (sprint → run, faster drain) — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [Community, 2K20] An OS thread "another year without in-game injuries" reports **no in-game injuries across 48 played games** but injuries in simmed games, as summarised by search — [OS thread](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/881888-another-year-without-in-game-injuries?p=23760402). Rudy likewise avoids raising CPU injury frequency because of "increased simming injuries" and doubts the injury sliders work — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Community, unknown year] A Steam user said lowering User Injury Frequency from 50 to 40 "didn't work at all" and pointed to the injury severity/duration options in league setup instead — summarised in search results from [Steam discussion](https://steamcommunity.com/app/385760/discussions/0/1318836262652835708)
- [Other year, 2K23] The MyNBA settings separate: injuries on/off, career-ending injury frequency, CPU and user injury frequency (the CPU value covers both played and simulated games), user injury effects, and sim **Player Fatigue Rate / Player Recovery Rate / Team Pace** — summarised in search results from [nba2kw 2K23 MyNBA settings](https://nba2kw.com/nba-2k23-mynba-eras-settings-explained). A 2K21 community set used Fatigue 52 / Recovery 48, Injury Duration 15, Career-Ending 5, Injury Effects 25 — [OS 2K21 sliders + MyLeague setup](https://operationsports.com/nba-2k21-sliders-from-schnaidt1-plus-myleague-setup) (search snippet)

### Inferences
- [Inferred] A practical original design uses **two sim fidelities**:
  1. A **possession-level stochastic sim**. For each possession: pick the shot taker by usage × tendencies; pick shot zone and contest from team schemes; resolve make/miss with the same shot function as live play; resolve rebound, turnover, foul and FT from ratings and the foul-rate parameters; advance the clock by a pace-driven possession length; apply fatigue per minute and substitute by threshold and minutes targets.
  2. A **fast box-score sim** that samples team totals from ratings and calibrates to league averages.
  Use the **same injury model** (per-exposure hazard × durability × fatigue) in both, or simmed and played games will diverge, which is the very bug 2K20 users report.
- [Inferred] "Momentum" in 2K terms is mostly per-player hot/cold and Takeover meters fed by recent makes and stops. A team-level momentum scalar could bias home-crowd effects or AI timeout calls (e.g., call a timeout on a 8-0 run).

### Gaps
- No public description exists of 2K20's **box-score sim algorithm**, its sim stat calibration targets, or how the sim distributes minutes.
- No 2K20 source was found on in-game **momentum** systems beyond Takeover and badges.
- No 2K20 source gives fatigue recovery rates between games or in-game recovery on the bench.

---

## 8. Rules engine checklist (NBA ruleset as of 2019-20, plus FIBA variants)

### Takeaway
A pro-style rules engine needs about 40 enforceable rules, grouped as: timing (periods, OT, game clock stops), shot clock (24 with 14-second resets and greater-of rules), possession limits (8-second, backcourt, 5-second inbound and back-to-basket, 3-second offense and defense), ball-handling violations (travel, double dribble, out of bounds, kicked ball), basket-interference rules, a foul taxonomy with free-throw tables, team-foul bonus, foul-out/ejection, timeouts (with the late-game frontcourt advance), and jump-ball/possession rules. FIBA differs mainly in: 10-minute quarters, foul-out at 5, no defensive 3 seconds, the ball being playable after it hits the rim, alternating possession, timeouts structured by half, and smaller court and 3-point line. These should all be data-driven league-rule parameters.

### Cited Findings (NBA = official.nba.com rule pages unless noted; [U] = commonly known rule not verified from a fetched source this session)

**A. Timing and periods**
| Rule | NBA parameter | FIBA variant | Source |
|---|---|---|---|
| Period length | 4 × 12 min | 4 × 10 min | [NBA Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/); [NBA.com FIBA vs NBA](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules) |
| Overtime | 5 min, repeated until a winner; no change of baskets | [U] 5 min; FIBA counts OT as an extension of Q4 for team fouls | [Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/); [Wikipedia Rules of basketball](https://en.wikipedia.org/wiki/Rules_of_basketball) |
| Intermissions | Halftime 15:00; between quarters/before OT 2:30 (local TV) | [U] | [Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/) |
| Clock stops after made FG | Last 1:00 of Q1-Q3; last 2:00 of Q4 and each OT | [U] FIBA: last 2:00 of Q4/OT | [Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/) |
| Tenths display | Last minute of each period | — | [Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/) |
| End of period | A shot in flight at expiry counts if it goes in; the period ends when the ball is dead at 0:00.0; a foul on a shooter is penalised after expiry; a timeout requested as time expires is not granted | [U] similar | [Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/) |
| Minimum time for catch-and-shoot | [U] Under 0.3 s only a tip/tap can score ("Trent Tucker rule") | [U] | not on fetched page |
| Scoring | 2 inside or on the 3-point line, 3 beyond, 1 per FT; a tapped-in missed FT = 2 | same | [Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/) |

**B. Shot clock**
| Rule | NBA parameter | FIBA variant | Source |
|---|---|---|---|
| Length | 24 s; tenths shown under 5 s; the shot must leave the hand before expiry **and touch the rim** | 24 s (since 2000); resets on rim contact | [NBA Rule 7](https://official.nba.com/rule-no-7-24-second-clock/); [Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball) |
| Reset to 24 | Change of possession; foul/violation with backcourt inbound; jump ball not from a defensive held ball; flagrant/punching fouls | [U] | [Rule 7](https://official.nba.com/rule-no-7-24-second-clock/) |
| Reset to 14 | Offense regains possession after a **missed FG that touched the rim** or a missed FT in play; defensive loose-ball foul right after such a miss with frontcourt inbound; offense keeps the ball after it goes out of bounds in that sequence | [U] FIBA has a similar 14-second offensive-rebound reset | [Rule 7](https://official.nba.com/rule-no-7-24-second-clock/) |
| Greater of current or 14 | Defensive personal foul with frontcourt inbound; defensive 3-seconds; defensive technical/delay-of-game warning; defensive kicked/punched ball | [U] | [Rule 7](https://official.nba.com/rule-no-7-24-second-clock/) |
| No reset | Defender last touch out of bounds; offensive technical; shot that misses the rim; held ball by the defense, etc. | — | [Rule 7](https://official.nba.com/rule-no-7-24-second-clock/) |
| Shot clock off | When ≤24 s remain in the period after a change of possession (reactivates at 14 on an offensive rebound off the rim) | [U] | [Rule 7](https://official.nba.com/rule-no-7-24-second-clock/) |
| Violation | Ball to the defense at the nearest sideline, no closer to the baseline than the FT line extended | [U] | [Rule 7](https://official.nba.com/rule-no-7-24-second-clock/) |

**C. Violations** (NBA Rule 10 — [official.nba.com](https://official.nba.com/rule-no-10-violations-and-penalties/))
| Violation | NBA parameter and penalty | FIBA variant |
|---|---|---|
| 8-second backcourt | 8 consecutive seconds to advance; a new 8 s on a defensive kick/punch, foul or delay warning. Penalty: ball at midcourt | 8 s since 2000 ([Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball)) |
| Backcourt (over-and-back) | The team in control may not be first to touch a ball it sent from frontcourt to backcourt; not applicable on a jump ball, a shot try, or a tap from congestion. Penalty: ball at midcourt | [U] similar |
| Offensive 3 seconds | Max 3 s in the lane while the team controls the ball in the frontcourt; allowance while shooting or leaving. Penalty: turnover, inbound at FT line extended | [U] exists in FIBA |
| Defensive 3 seconds | A defender in the 16 ft lane (or 4 ft past the endline) must actively guard someone within arm's length within 3 s. Penalty: **technical foul** (1 FT), offense keeps the ball, shot clock = max(current, 14); ignored if the FG is made | **Not in FIBA** ([NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules)) |
| 5-second inbound | 5 s to release the throw-in. Penalty: turnover at the spot. After a made FG/FT or at the start of a period, the thrower may run the end line | [U] same |
| 5-second back-to-basket | An offensive player in the frontcourt below the FT line extended may not dribble with his back or side to the basket > 5 s | [U] FIBA instead uses 5 s "closely guarded" while holding the ball |
| Traveling | Two steps after gathering while progressing; a pivot foot must stay down until the ball is released on a dribble start; no hop on the same foot; cannot be first to touch own air-ball pass/shot | FIBA: a player not pivoting must start the dribble before stepping; the NBA allows a step after the catch ([NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules)) |
| Double dribble / carry | No second dribble after voluntarily ending one; no carrying/palming; a re-dribble is allowed after a shot hits the rim/board or after an opponent touch | [U] same |
| Out of bounds | The last player to touch the ball before it goes out loses possession; inbound at the nearest spot | [U] same |
| Kicked/punched ball | Intentional leg/foot contact only. Defensive kick: offense keeps the ball, shot clock max(cur, 14), new 8 s | [U] |
| Entering basket from below | Violation; turnover | [U] |
| Swinging elbows | Violation, even without contact | [U] |

**D. Goaltending / basket interference**
- NBA prohibits touching the ball once it is on or within the cylinder after hitting the rim. **FIBA allows any player to touch the ball once it has hit the rim** — [NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules). A blocked shot on its downward flight before reaching the rim is goaltending in both codes. This comes from search summaries of Olympic/NBA rule explainers ([NBC Olympics](https://www.nbcolympics.com/news/basketball-101-rules), [Olympics.com](https://www.olympics.com/ioc/news/olympic-basketball-101-terms-definitions-rules)); the exact source page was not verified
- Goaltending became a violation in 1944; offensive goaltending/basket interference in 1958 — [Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball)
- [U] NBA detail for the engine:
  - Defensive goaltending or basket interference (ball on its downward flight above rim level with a chance to score; touching the ball in the cylinder; touching the rim/net while the ball is on the rim; slapping the backboard) awards the basket.
  - Offensive interference cancels the basket and gives the defense the ball.
  - FT goaltending by the defense awards the point.
  - These details are from Rule 11, which could not be fetched.

**E. Fouls and free throws** (NBA Rule 12 — [official.nba.com](https://official.nba.com/rule-no-12-fouls-and-penalties/))
| Rule | NBA parameter | FIBA variant |
|---|---|---|
| Shooting foul | Missed 2 → 2 FT; missed 3 → 3 FT; made → count it + 1 FT | same structure ([Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball)) |
| Non-shooting defensive foul | Sideline inbound; in the penalty, 2 FT ("1 + penalty FT") | same structure |
| Team-foul penalty | **5th** team foul per quarter (**4th** per OT period) → 2 FT. If the team has fewer than its quota by the last 2:00 (4 fouls before 2:00 in regulation, 3 in OT), it gets one "free" foul, then the penalty | FIBA: 5th team foul per quarter → 2 FT; OT counts as part of Q4 ([Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball)) |
| Offensive foul (incl. charge, illegal screen) | No points, no FTs, **not a team foul**; turnover | [U] in FIBA an offensive foul counts as a team foul |
| Loose-ball foul | Team + personal foul; possession, or 2 FT in the penalty | [U] |
| Away-from-play foul | 1 FT (any player) + possession | [U] |
| Clear-path foul | 2 FT + possession (not on a shooter or a pass interception) | FIBA has no clear-path rule; its **unsportsmanlike foul** covers similar cases [U] |
| Flagrant 1 / Flagrant 2 | F1: 2 FT + possession, ejection on the 2nd F1; F2: 2 FT + possession + ejection | FIBA: unsportsmanlike (2 FT/possession [U]) and disqualifying fouls |
| Technical foul | 1 FT; ball to the team that had possession; max 2 unsportsmanlike technicals, then ejection; delay of game: warning first, then technical | FIBA: 1 FT and possession (per [NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules); verify against the current FIBA text) |
| Double foul | No FTs; possession retained, or jump ball | [U] |
| Foul out | **6** personal fouls (2 technicals = ejection) | **5** fouls of any kind, technicals included ([NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules)) |
| Restricted area (no charge drawn inside) | 4 ft radius | 1.25 m radius ([Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball)) |
| FT time limit | 10 s per attempt | [U] 5 s in FIBA |

**F. Timeouts, inbounds, jump balls**
| Rule | NBA parameter | FIBA variant | Source |
|---|---|---|---|
| Timeouts | **7** per team per game; max **4** in Q4; max **2** after the later of 3:00 in Q4 or the 2nd mandatory timeout; **2** per OT; 2 mandatory timeouts per period; team timeout = 1:15. Who may request: a player in the game or the head coach; only when the ball is dead or in the requesting team's control. An excess timeout = technical | 2 in the 1st half, 3 in the 2nd half, max 2 in the last 2:00 of Q4; [U] 1 per OT; [U] only the coach may request | [Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/); [NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules) |
| Late-game advance | Last 2:00 of Q4/OT: after a timeout, the offense may inbound at the **28-ft frontcourt hash** (a backcourt pass from the hash gets a new 8 s); both clocks unchanged | [U] FIBA: throw-in line in the frontcourt after a timeout in the last 2:00 | [Rule 5](https://official.nba.com/rule-no-5-scoring-and-timing/) |
| Inbound after a made basket | Defending team inbounds from the end line; may run the baseline or pass behind it | [U] same | [Rule 10](https://official.nba.com/rule-no-10-violations-and-penalties/) |
| Jump balls | Opening tip. NBA uses a **quarter-possession system** for Q2-Q4 (since 1975); held balls → jump ball between the two players | **Alternating-possession arrow** after the opening tip (since 2003/04) | [Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball) |
| Jump-ball violations | A foul before possession = loose-ball foul; a double violation or bad toss → re-toss | [U] | [Rule 10](https://official.nba.com/rule-no-10-violations-and-penalties/) |

**G. Court geometry and equipment**
| Item | NBA | FIBA | Source |
|---|---|---|---|
| Court | 94 ft × 50 ft | 28 m × 15 m (≈91'10" × 49'2.5") | [NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules) |
| 3-point line | 7.24 m (23'9"); corners 6.70 m (22') | 6.75 m; corners 6.60 m | [NBA.com](https://nba.com/news/international-basketball-101-olympic-vs-nba-rules) |
| Lane | 16 ft wide | [U] 4.9 m | [Rule 10](https://official.nba.com/rule-no-10-violations-and-penalties/) |
| Rim height | 10 ft (3.05 m) | same | [Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball) |
| Ball | Size 7 (29.5 in) | Size 7 men / size 6 women | [Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball) |
| Replay | Last-shot check, flagrant review; [U] coach's challenge added 2019-20 | Last-shot check (since 2006) | [Wikipedia](https://en.wikipedia.org/wiki/Rules_of_basketball) |

**H. Game-option toggles 2K exposes** (relevant to the engine)
- [Community] Quarter length is user-selectable (6 minutes is a common sim preference); Game Speed slider defaults to 50 — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf)
- [Community] Foul-type call frequencies are sliders (Over-the-back, Charging, Blocking, Reaching, Shooting, Loose Ball, Illegal Screen), so referee strictness is a parameter rather than a fixed rule — [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08/export?format=pdf); [HoopsGamers 2K23](https://hoopsgamers.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more)

### Inferences
- [Inferred] Implement rules as a **LeagueRules DataAsset**: period count and length; OT length; shot-clock length and offensive-rebound reset; backcourt seconds; 3-second toggles (offense/defense); closely-guarded mode (NBA back-to-basket vs FIBA holding); foul-out count (and whether technicals count); team-foul threshold and period scope (per quarter vs half; OT-as-extension flag); last-2-minute free-foul rule; timeout table (per game vs per half, late-game caps, OT allotment, who may call); late-game frontcourt-advance flag; goaltending model (NBA cylinder vs FIBA rim-touch-frees-ball); possession model (quarter-possession vs alternating arrow); clear-path rule on/off; 3-point distances; restricted-area radius; FT time limit.
- [Inferred] Use a **referee module** separate from rule definitions. The rules decide *what* is illegal; the referee decides *whether it is called*, using per-foul-type call probabilities (2K-style foul sliders) and visibility/contact severity. This mirrors 2K's split between rules and foul-frequency sliders.
- [Inferred] The shot-clock "greater of current or 14" rule and the shot clock switching off when ≤24 s remain are the most commonly mis-implemented edge cases. Unit-test them along with: a ball in flight at the buzzer, a foul on the shooter at expiry, and the last-2-minute clock stop on made FGs.

### Gaps
- NBA Rule 11 (goaltending/basket interference), Rule 9 (free-throw lane violations), Rule 6 (jump-ball specifics: who gets Q2/Q3/Q4 possession) and the 0.3-second rule could not be fetched. Items marked [U] should be checked against the 2019-20 NBA rulebook PDF before implementation.
- FIBA items marked [U] (14-second reset, OT allotments, 5-second closely-guarded rule, unsportsmanlike/disqualifying penalties, offensive fouls counting as team fouls, FT 5-second limit) need checking against the current FIBA Official Basketball Rules (the 2018+ edition). The technical-foul penalty reported by NBA.com may be outdated.
- No source was found confirming which **rule toggles** 2K20 exposes in its game options (e.g., turning individual violations or fouls on/off, FIBA rules mode).
