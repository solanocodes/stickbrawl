# NBA 2K20 Player-Rating, Attribute, Badge, Tendency and MyPLAYER Builder Systems (reference for an original UE5 data model)

Source-confidence legend used throughout:
- **[OFFICIAL]** = 2K / Visual Concepts statement, or a developer quote reported by press (Game Informer previews were built on developer briefings).
- **[DATA]** = values pulled from the shipped 2K20 roster file by a third-party site (2kauction.com "MyNBA 2K20" pages, roster v99). Not official, but this is what the game actually stores, not opinion.
- **[COMMUNITY]** = fan guides, build guides, forum testing.
- **[INFERRED]** = my own reasoning from the cited data; no direct source.
- **[OTHER YEAR]** = from a different 2K edition; labeled with the year.

All descriptions are paraphrased. No art, logos or UI captured.

---

## 1. Complete 2K20 attribute list, ranges, and what each controls

### Takeaway
The 2K20 roster file stores ~35 visible gameplay attributes (plus several hidden/legacy fields, 16 per-body-part durability values, Potential and Intangibles) on a 0–99 scale. The best complete per-player dump found is 2kauction's MyNBA 2K20 page for a real player, which exposes the attribute set, tendencies, hot zones, signature animations and durability from one record. That single record is effectively a schema for an equivalent data model.

### Cited Findings
- **[DATA] Full stored attribute set for one 2K20 player record** (Jaylen Brown, 79 OVR, SG/SF, roster v99), grouped as the site groups them: [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)

| Group (site's grouping) | Attribute (exact stored name) | Example value (79 OVR wing) |
|---|---|---|
| Finishing | Driving Layup | 76 |
| Finishing | Driving Dunk | 85 |
| Finishing | Standing Dunk | 40 |
| Finishing | Post Hook | 42 |
| Finishing | Post Fade | 44 |
| Finishing | Draw Foul | 66 |
| Finishing | Hands | 88 |
| Shooting | Shot Close (Close Shot) | 82 |
| Shooting | Shot Mid (Mid-Range) | 84 |
| Shooting | Shot 3PT (Three-Point) | 78 |
| Shooting | Free Throw | 66 |
| Shooting | Shot IQ | 70 |
| Shooting | Offensive Consistency | 60 |
| Playmaking | Pass Accuracy | 75 |
| Playmaking | Pass Vision | 34 |
| Playmaking | Pass IQ | 82 |
| Playmaking | Ball Handle | 82 |
| Playmaking | Speed with Ball | 76 |
| Defense | Interior Defense | 58 |
| Defense | Perimeter Defense | 85 |
| Defense | Steal | 49 |
| Defense | Block | 55 |
| Defense | Help Defense IQ | 81 |
| Defense | Pass Perception | 80 |
| Defense | Defensive Consistency | 80 |
| Rebounding | Offensive Rebound | 42 |
| Rebounding | Defensive Rebound | 61 |
| Physical | Speed | 77 |
| Physical | Acceleration | 81 |
| Physical | Strength | 69 |
| Physical | Vertical | 84 |
| Physical | Stamina | 80 |
| Physical | Hustle | 80 |
| Physical | Intangibles | 70 |
| "Other" (raw fields) | Lateral Quickness | 88 |
| "Other" | Post Moves (= Post Control) | 48 |
| "Other" | Shot Contest | 89 |
| "Other" | Pick and Roll Defensive IQ | 84 |
| "Other" | Reaction Time | 75 |
| "Other" | Emotion Ability | 50 |
| "Other" | Potential | 86 |

- **[DATA] Durability is stored per body part, not as one number:** Back, Head, Neck, Misc, and Left/Right Ankle, Elbow, Foot, Hip, Knee, Shoulder (16 fields, values 78–85 for this player). — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)
- **[DATA] Non-rating player fields in the same record**: height (6'7"), wingspan (7'0"), weight (220 lb), peak-age window (25–32), motivations 0–100 (Loyalty, Playing for a Winner, Financial Security), "Play initiator" flag, ordered offensive play types (e.g., pick & roll wing, handoff, three-point screens, cutter). — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)
- **[DATA] Example values from other 2K20 records**: Speed with Ball 89 (Erick Boenisch) vs 73 (Gerald Wallace); Help Defense IQ 92 (Wallace) vs 60 (Andrew Harrison). — [2kauction search results, e.g. Gerald Wallace](https://2kauction.com/mynba/2k20/players/gerald-wallace)
- **[COMMUNITY] Developer process**: the ratings lead enters roughly 50 individual attributes and a formula combines them with position and player type into the overall (reported in press coverage of 2K's ratings process; 2K17/2K18-era articles). — [Complex – How NBA 2K determines player rankings](https://www.complex.com/sports/2017/10/how-nba-2k-determines-player-rankings); [Bleacher Report – brains behind 2K18 ratings](https://bleacherreport.com/articles/2727751-meet-the-brains-behind-the-nba-2k18-player-ratings)
- **[COMMUNITY][OTHER YEAR – 2K15 discussion] Pass Vision vs Pass IQ**: Pass Vision widens the cone/window of teammates a passer can "see"; Pass IQ is the awareness/decision quality of passing; Shot IQ is the successor to old "Offensive Awareness". — [NLSC forum thread](https://www.forums.nba-live.com/viewtopic.php?p=1758160)
- **[OFFICIAL] Defensive IQ drives a visible cue**: 2K20's "Read and React" defense draws an arrow under the ball handler showing lean/direction; how early it appears depends on the defender's ability. A steal indicator shows a solid circle (steal unlikely) or broken lines (vulnerable). — [Game Informer – Seven major gameplay changes in 2K20](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- **[COMMUNITY] Builder-facing attribute list** (the attributes a MyPLAYER build allocates "potential" to, per a 2K20 build guide): Close Shot, Driving Layup, Driving Dunk, Mid-Range Shot, Three-Point Shot, Free Throw, Post Fade, Ball Handle, Post Moves, Perimeter Defense, Lateral Quickness, Steal, Block, Defensive Rebound (and by implication the rest of the builder set). — [FenixBazaar – 2K20 Kobe build](https://fenixbazaar.com/2019/08/25/nba-2k20-kobe-bryant-build/)

### Inferences
- [INFERRED] What each attribute plausibly controls (for an original design; 2K does not publish this mapping):

| Attribute | Likely gameplay role |
|---|---|
| Close Shot / Mid / 3PT / Free Throw | Make-probability (or green-window size) for jumpers by zone; FT timing window |
| Shot IQ | CPU shot selection quality (avoid contested/bad shots) |
| Offensive / Defensive Consistency | Variance of the player's effective ratings game-to-game / possession-to-possession |
| Driving Layup, Standing/Driving Dunk | Finish success; also gates layup/dunk packages (see Section 6) |
| Post Hook, Post Fade, Post Moves/Control | Post scoring success; post move effectiveness and ball security |
| Draw Foul | Chance contact results in a foul call in your favour |
| Hands | Catching difficult passes, loose balls, fumble avoidance |
| Pass Accuracy / Vision / IQ | Pass error spread; passing cone; AI pass decision quality |
| Ball Handle / Speed with Ball | Dribble move speed/chaining, strip resistance; top dribble speed |
| Interior / Perimeter Defense, Lateral Quickness, Shot Contest | Contest impact on shot %, staying in front, slide speed |
| Steal / Block / Pass Perception | Steal/block success; reading passing lanes |
| Help Defense IQ / PnR Defensive IQ | AI rotations and screen coverage quality |
| Off/Def Rebound, Hands | Rebound positioning win rate and secure rate |
| Speed / Acceleration / Vertical / Strength | Locomotion caps, burst, jump height/reach, body-up/contact outcomes |
| Stamina / Hustle | Energy pool & recovery; effort plays (loose balls, chasing) |
| Intangibles, Reaction Time, Emotion Ability | Hidden modifiers (clutch, reaction delay, composure) |
| Potential + per-body-part Durability | Progression ceiling; injury risk by body region |
- [INFERRED] The displayed scale is 0–99 with 99 as hard cap; real rosters cluster roughly 25–99. The Jaylen Brown record ranges from 34 (Pass Vision) to 89 (Shot Contest).
- [INFERRED] Several "Other" fields (Shot Contest, Reaction Time, PnR Defensive IQ, Emotion Ability) look like hidden or legacy fields kept in the file but not shown as headline attributes in 2K20's UI. A clean original design can either expose them or keep them hidden.

### Gaps
- No official 2K20 document defines each attribute's exact effect or curve. All per-attribute effects above are inferred.
- Could not confirm whether 2K20's UI showed "Overall Durability" as one number. The data stores per-body-part durability only.
- Operation Sports' 2K20 rating-edit and simulation wiki threads were blocked (HTTP 403), so community attribute definitions for 2K20 could not be read directly.

---

## 2. How the overall rating is computed

### Takeaway
No exact 2K20 overall formula was found, official or reverse-engineered. 2K describes it as position- and player-type-weighted, and community analysis agrees that position strongly affects the overall. The data shows it is not a plain average. Treat it as a weighted, top-heavy function you must design yourself.

### Cited Findings
- [OFFICIAL, via press] The overall comes from a formula over ~50 individual attributes, plus position and player type/playstyle. — [Complex](https://www.complex.com/sports/2017/10/how-nba-2k-determines-player-rankings); [Bleacher Report (2K18)](https://bleacherreport.com/articles/2727751-meet-the-brains-behind-the-nba-2k18-player-ratings)
- [COMMUNITY, 2K20] Operation Sports' "DBG" column argues the overall weights certain attributes more heavily by position, that height may factor in, and that giving a player the "wrong" primary position lowers his overall. It notes 2K does not comment on this. — [Operation Sports – 2K20 MyTEAM: overalls mostly meaningless](https://operationsports.com/nba-2k20-myteam-dbg-with-a-reminder-that-overalls-are-mostly-meaningless-at-this-point)
- [DATA] Example: a 79 OVR SG/SF has category means of Finishing 63, Shooting 74, Playmaking 70, Defense 70, Rebounding 52, Physical 78 (2kauction's own category aggregation). — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)
- [COMMUNITY tool] A fan MyPLAYER build tool ranks builds by a "custom formula" across a pool of 11,200 builds, not by 2K's formula. — [HoopsGamers (ex-NBA2KW) 2K20 MyPLAYER builder](https://hoopsgamers.com/nba-2k20-myplayer-builder)

### Inferences
- [INFERRED] The mean of those six category scores is ~67.8, yet the overall is 79. So the overall rewards a player's strongest, position-relevant attributes (top-weighted and/or rescaled), and does not penalize weak off-role attributes linearly. A practical original formula: `OVR = clamp(a + b * Σ_i w_pos,i * attr_i, 25, 99)`, where weights depend on position (and optionally archetype) and the affine rescale (a, b) is tuned so league talent maps to ~60–99. Optionally add a bonus for elite (90+) attributes in-role.
- [INFERRED] Because position changes the weights, keep the overall as a derived display value. Gameplay should read the individual attributes. The OS columnist's point that overalls are "mostly meaningless" in MyTEAM supports this.

### Gaps
- No community reverse-engineered 2K20 weight table was found. Searches returned only qualitative claims. Later-year community formulas exist (not verified here), but none for 2K20.

---

## 3. Badges: full list, tiers, effects, points and counts

### Takeaway
2K20 overhauled badges into four skill categories (Finishing, Shooting, Playmaking, Defense/Rebounding) with four tiers (Bronze, Silver, Gold, Hall of Fame). 2K said there were about 80 badges, including ~50 new ones and some Neighborhood/Playground-only badges. Community lists contain 74–75 names. Badges are bought with per-category badge points earned from category progress meters. Points are capped per category (30 upgrade points cited), and Hall of Fame is limited to a build's primary skill(s). No measured percentage effects were found.

### Cited Findings
- [OFFICIAL, via press] The badge system was overhauled for 2K20: ~80 badges, including Neighborhood-specific ones tied to Playground play. — [Game Informer – Seven gameplay changes](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [OFFICIAL, via press] Four categories (finishing, shooting, playmaking, defense/rebounding), 50 new badges plus returning favourites. Badge unlock meters are per category, so any action in that category advances it. Each category level-up grants a chance to respec badges in that category. — [Game Informer – VC promises to ease the grind](https://www.gameinformer.com/index.php/preview/2019/08/21/visual-concepts-promises-to-ease-the-grind-in-mycareer)
- [COMMUNITY] Up to 30 upgrade points per category, to stop every badge reaching Hall of Fame. Players can choose between two Takeover badges rather than being assigned one. — [RealSport101 – Every 2K20 badge](https://realsport101.com/article/nba-2k20-every-badge-available-to-you-on-myplayer-demo-defense-finishing-shooting-download-release-date)
- [COMMUNITY] Hall of Fame tier is available only in a build's Primary Skill(s). — [HoopsGamers 2K20 MyPLAYER builder](https://hoopsgamers.com/nba-2k20-myplayer-builder)
- [COMMUNITY] Example badge-point budgets per build: a PG build with 60 badge points (Finishing 12 / Shooting 15 / Playmaking 24 / Defense 9). A post-scorer build at 18 / 16 / 9 / 9. — [KeenGamer – Best PG build](https://www.keengamer.com/articles/guides/nba-2k20-guide-to-creating-the-best-pg-build/); [KeenGamer – Best post scorer build](https://www.keengamer.com/articles/guides/nba-2k20-best-post-scorer-build/)
- [COMMUNITY] Personality badges existed alongside skill badges in 2K20 (guide title: "How to Unlock Personality and Skill Badges"). — [SegmentNext – 2K20 badges unlock guide](https://segmentnext.com/guides/nba-2k20-badges-unlocks-guide)
- [COMMUNITY] One guide (HoopsGamers) claims badges can be equipped, upgraded, lowered or removed at any time without re-grinding, and that a higher overall unlocks more badge slots (e.g., "80 overall = 5 slots"). — [HoopsGamers – 2K20 complete badges guide](https://hoopsgamers.com/nba-2k20-all-in-one-complete-badges-guide). *Caution:* this conflicts partly with Game Informer's "respec when a category levels up" description. The "slots" wording may belong to a different mode or year.
- **[COMMUNITY] Badge list with paraphrased effects** (names agree between [RealSport101](https://realsport101.com/article/nba-2k20-every-badge-available-to-you-on-myplayer-demo-defense-finishing-shooting-download-release-date) and [HoopsGamers](https://hoopsgamers.com/nba-2k20-all-in-one-complete-badges-guide). Effects paraphrased from HoopsGamers. "TO" = the badge interacts with the Takeover meter):

**Finishing (18)**
| Badge | Effect (paraphrased) |
|---|---|
| Acrobat | Better success on hard layups (spin, hop, euro, reverse) |
| Backdown Punisher | Wins more back-down battles |
| Consistent Finisher | Smaller penalty for mistimed layups |
| Contact Finisher | Better contact layups/dunks in traffic (required for consistent contact dunks) |
| Cross-Key Scorer | Boosts layups/hooks/short pull-ups when driving across the paint |
| Deep Hooks | Less distance penalty on long hooks |
| Dropstepper | Better post drop/hop steps and ball protection |
| Fancy Footwork | Advanced gathers beat defenders more often |
| Fastbreak Finisher | TO: meter gain on fastbreak dunks |
| Giant Slayer | Better layups over taller defenders, fewer blocks |
| Lob City Finisher | Better alley-oop finishing |
| Pick & Roller | Roller shot boost shortly after the catch |
| Pro Touch | Bonus for well-timed layups |
| Putback Boss | Putback boost right after offensive rebound |
| Relentless Finisher | Less energy lost on contact finishes |
| Showtime | TO: teammates' meters gain on and-1s and flashy dunks |
| Slithery Finisher | Avoids contact at the rim |
| Tear Dropper | Better floaters/runners |

**Shooting (19)**
| Badge | Effect |
|---|---|
| Catch & Shoot | Jumper boost just after a catch |
| Clutch Shooter | Boost late in 4th quarter and OT |
| Corner Specialist | Boost on baseline-corner mid/3 |
| Deadeye | Smaller closeout-contest penalty |
| Deep Fades | Less distance penalty on post fadeaways |
| Difficult Shots | Boost on hard dribble jumpers |
| Flexible Release | Smaller penalty for mistimed releases |
| Green Machine | Growing bonus for consecutive perfect releases |
| Hot Start | Boost after early makes, lasting until first miss |
| Hot Zone Hunter | Boost in the player's hot zones |
| Ice in Veins | Clutch FT boost and wider timing window |
| Pick & Popper | Boost on jumpers after setting a screen |
| Pump Fake Maestro | Shorter recovery after pump fakes |
| Quick Draw | Faster release |
| Range Extender | Extends effective mid/3 range |
| Slippery Off-Ball | Better navigation through off-ball traffic |
| Steady Shooter | Smaller contest penalty but smaller open-shot bonus |
| Tireless Shooter | Smaller fatigue penalty on jumpers |
| Volume Shooter | Boost that grows with attempts |

**Playmaking (18)**
| Badge | Effect |
|---|---|
| Ankle Breaker | Defenders stumble more on dribble moves |
| Bail Out | Fewer errant passes out of jumpers/layups |
| Break Starter | Better deep outlets after defensive rebounds |
| Dimer | Shot boost for open teammates after this player's pass |
| Downhill | Faster with ball in transition |
| Dream Shake | Better post fakes and shots after post moves |
| Flashy Passer | TO: meter gain on flashy assists |
| Floor General | Teammates' offensive attributes boosted while on court |
| Handles for Days | Less energy lost on chained dribble moves |
| Lob City Passer | Better alley-oop passes |
| Needle Threader | Passes through tight windows |
| Pass Fake Maestro | Quicker, tighter pass fakes |
| Post Spin Technician | Better post spins/drives, less stripping |
| Quick First Step | Explosive first step from triple threat/size-ups |
| Space Creator | More separation on step-backs |
| Stop & Go | Quicker starts/stops with ball |
| Tight Handles | Better handling in size-ups |
| Unpluckable | Fewer strips during dribble moves |

**Defense/Rebounding (19 per RealSport101; 20 per HoopsGamers, which adds Defensive Leader)**
| Badge | Effect |
|---|---|
| Box | Better box-outs |
| Brick Wall | Stronger screens, drains opponents' energy on contact |
| Chase Down Artist | Better chase-down blocks |
| Clamps | Better on-ball perimeter defense |
| Defensive Leader (HoopsGamers only) | Teammates' defense boosted; HOF reveals opponents' shot % |
| Heart Crusher | TO: lowers opponents' meters after defensive highlights |
| Interceptor | More tips/steals in lanes |
| Intimidator | Opponents miss more when contested |
| Lightning Reflexes | Earlier Read-and-React cue |
| Moving Truck | Pushes post players out |
| Off-Ball Pest | Harasses off-ball players better |
| Pick Dodger | Navigates screens better |
| Pick Pocket | More steals, fewer reach fouls |
| Pogo Stick | Faster consecutive jumps/blocks |
| Post Move Lockdown | Better post defense |
| Rebound Chaser | Larger rebound pursuit radius |
| Rim Protector | Better blocks, unlocks block animations; TO: meter gain on blocks |
| Tireless Defender | Less energy lost on hard defense |
| Trapper | Traps force more pickups/turnovers |
| Worm | Escapes box-outs |

- [DATA] A real 79 OVR wing has 14 badges, all Bronze: 3 inside scoring, 4 outside, 1 playmaking, 6 defense. NPC badge loads are light. — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)

### Inferences
- [INFERRED] Cost model consistent with the sources: each tier step costs 1 upgrade point, so Bronze→HOF = 4 points per badge. A 30-point category cap would then allow, e.g., 7 HOF + 2 Bronze, or 10 Gold. This is a clean, original-friendly model: `badgePoints[category] = f(build potential in that category)`; `maxTier[category] = HOF if category ∈ primary skills else Gold`.
- [INFERRED] Badge effects split into four mechanical types for an original design: (1) additive shot/finish % or timing-window modifiers, (2) animation unlocks (Rim Protector, contact dunks with Contact Finisher), (3) energy cost modifiers (Relentless, Handles for Days, Tireless *, Brick Wall), and (4) aura/teammate buffs (Floor General, Dimer, Defensive Leader). Stateful streak badges (Hot Start, Green Machine, Volume Shooter) act as the hot-streak system.
- [INFERRED] Several badges (Fastbreak Finisher, Showtime, Flashy Passer, Heart Crusher, Rim Protector) reference a Takeover meter. That fits with Takeover existing in 2K20 (Section 4).

### Gaps
- No community-measured percentage boosts per tier for 2K20 badges were found. The magnitudes are unknown.
- Exact badge-point formula (how many points a given potential allocation yields) not found. Only example totals (52–60 for full builds).
- Full personality badge list for 2K20 not retrieved.
- Category counts don't reconcile with "about 80": community lists total 74–75. The remainder are likely Neighborhood-only badges (not enumerated).

---

## 4. Hot zones, hot/cold streaks, momentum, and Takeover (2K19 vs 2K20 vs 2K21)

### Takeaway
2K20 stores a 14-zone shot chart per player (Hot/Neutral/Cold), plus per-zone shot-frequency tendencies. Shooting streaks are modeled mostly through badges (Hot Start, Green Machine, Volume Shooter, Hot Zone Hunter). **Takeover was not introduced in 2K21.** It debuted in 2K19 (archetype-based meter), returned in 2K20 "more balanced", and was reworked in 2K21 (eight archetype takeovers became 24 separate abilities).

### Cited Findings
- [DATA] 2K20 hot-zone schema, 14 zones: Under Basket; Close Left/Middle/Right; Mid Left, Left-Center, Center, Right-Center, Right; 3PT Left, Left-Center, Center, Right-Center, Right. Each is Hot/Neutral/Cold. The site's shot profile also counts "Lethal" (0 for this player). — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)
- [DATA] Same 14 zones also have a *shot-frequency tendency* each (e.g., shot_3pt_right_center 65, shot_close_middle 51, shot_mid_right 58). Where a player shoots is separate from how well he shoots there. — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)
- [COMMUNITY][OTHER YEAR] Hot zone colours: red = hot, gray = neutral, blue = cold. — [Gamepur](https://gamepur.com/?p=247835)
- [COMMUNITY][OTHER YEAR – 2K23] MyPLAYER hot-zone unlock thresholds cited as 60% (paint), 55% (at rim), 50% (mid-range), 40% (three) over the last ~25–50 games; the guide says these carry over from earlier games. — [NBA2KW – 2K23 hot zones](https://nba2kw.com/nba-2k23-hot-zones-explained-how-to-get-check-hot-zones)
- [COMMUNITY][OTHER YEAR – 2K21] Hot zones changed little from 2K20 to 2K21. — [Diamond Lobby – 2K21 hot zones](https://diamondlobby.com/nba-2k21/how-to-get-hot-zones/)
- [COMMUNITY][OTHER YEAR – 2K24] "Lethal" zones are a later addition documented for 2K24. — [NBA2KW – 2K24 hot & lethal zones](https://nba2kw.com/nba-2k24-hot-zones-lethal-zones-explained-how-to-get-check-hot-zones)
- [OFFICIAL, 2K19] Takeover introduced in 2K19 as an archetype-specific meter, likened to NBA Jam's "On Fire", that builds as the player contributes. — [Game Informer – Eight changes coming to 2K19 gameplay](https://www.gameinformer.com/preview/2018/07/21/eight-exciting-changes-coming-to-nba-2k19s-gameplay); boosts applied by archetype (shooter → shooting bonuses, lockdown → defensive) — [Bleacher Report 2K19 review](https://bleacherreport.com/articles/2795029-nba-2k19-review-gameplay-videos-features-and-impressions); meter rises with good plays and falls with poor ones; a "Team Takeover" could be triggered — [Twinfinite – 2K19 Takeover](https://twinfinite.net/?p=381542)
- [OFFICIAL, 2K20] "Takeover returns" and should feel more balanced across positions and play styles. — [Game Informer – Seven gameplay changes 2K20](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [OFFICIAL, 2K20] Builder lets you "choose your takeover". — [Game Informer – ease the grind](https://www.gameinformer.com/index.php/preview/2019/08/21/visual-concepts-promises-to-ease-the-grind-in-mycareer); a PG build was offered Playmaker, Slashing or Shot Creator takeovers — [KeenGamer PG build](https://www.keengamer.com/articles/guides/nba-2k20-guide-to-creating-the-best-pg-build/); RealSport says you choose between *two* — [RealSport101](https://realsport101.com/article/nba-2k20-every-badge-available-to-you-on-myplayer-demo-defense-finishing-shooting-download-release-date) (conflict: 2 vs 3 options; may vary by build).
- [OFFICIAL, 2K21] 2K21 moved from eight archetype-based takeovers to 24 separate abilities. — [Game Informer – new-gen 2K21 MyPLAYER](https://www.gameinformer.com/2020/10/21/get-the-scoop-on-new-gen-nba-2k21-myplayer-ai-improvements) (via search summary)
- [OFFICIAL, 2K20] Offline CPU shooting no longer uses "Real Player Percentage" to decide makes. It uses the same shot-timing mechanics as humans. — [Game Informer – Seven gameplay changes](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)

### Inferences
- [INFERRED] An original "hot/cold" system can be layered: (a) static per-zone hot/cold modifiers from the shot chart, (b) dynamic streak state (makes in a row → bonus that resets on a miss, like Hot Start / Green Machine), and (c) a performance meter (Takeover-like) that unlocks archetype boosts. 2K20 kept these as separate systems.
- [INFERRED] The 8 archetype takeovers in 2K19/2K20 likely map to the builder's skill families (shooting, slashing, playmaking, shot creating, post, glass-cleaning, lockdown, rim protecting). This is consistent with the PG options above, but the full list was not retrieved.

### Gaps
- No 2K20 source found for an on-screen hot/cold streak indicator or a team "momentum" mechanic (crowd/run momentum). Treat as unknown.
- Takeover meter fill rates, duration and per-takeover boosts for 2K20 not found.
- 2K20-specific hot-zone unlock thresholds not found. Only 2K23-era figures.

---

## 5. Tendencies (CPU behaviour)

### Takeaway
2K20 stores ~100 tendencies per player on a 0–100 scale, spanning shot selection, shot zones, post moves, drive finishes, drive direction and dribble moves, triple-threat and setup behaviour, passing, transition, and defensive aggression. The AI samples these to decide actions. Attributes then decide success, now through human-style shot timing in 2K20.

### Cited Findings
- [DATA] Full tendency list for one 2K20 player (values 0–90 observed): [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)

| Family | Tendencies (exact stored names; example values) |
|---|---|
| Shot selection | Shot 65, Shot Close 30, Shot Mid 10, Shot 3PT 55, Use Glass 5, Spot Up Mid 45, Spot Up 3PT 65, Off Screen Mid 40, Off Screen 3PT 35, Contested Mid 20, Contested 3PT 25, Stepback Mid 35, Stepback 3PT 10, Spin Jumper 0, Transition Pull-Up 3PT 0, Drive Pull-Up Mid 20, Drive Pull-Up 3PT 0 |
| Usage | Touches 75 |
| Post | Post Up 20, Shoot From Post 75, Post Shimmy Shot, Post Face Up, Post Back Down, Aggressive Backdown, Post Hook Left 4 / Right 12, Post Fade Left 30 / Right 46, Post Up-and-Under, Post Hop Shot 10, Post Stepback, Post Drive 25, Post Spin, Drop Step, Hop Step |
| Finishing | Driving Layup 75, Standing Dunk 25, Driving Dunk 90, Flashy Dunk 65, Alley-Oop 50, Putback 10, Crash 15, Spin Layup 15, Hop Step Layup 5, Euro Step Layup 0, Floater 10, Step Through 0 |
| Drive | Drive 75, Drive Right 90, Spot Up Drive 60, Off Screen Drive 65, Attack Strong 65 |
| Triple threat / setup | TT Pump Fake 5, TT Jab Step 5, TT Idle 50, TT Shoot 0, Setup Sizeup, Setup Hesitation, No Setup |
| Drive dribble moves | Driving Crossover 20, Driving Spin, Driving Step Back 15, Driving Half Spin, Driving Double Cross, Driving Behind Back, Driving Hesi 15, Driving In-and-Out, No Driving Move 80 |
| Passing | Dish To Open Man 35, Flashy Pass 25, Alley-Oop Pass 10 |
| Off-ball / system | Roll vs Pop 55, Transition Spot Up 60, Play Discipline 75 |
| Shot selection vs defender quality | vs Elite 10, vs Good 10, vs Average 20, vs Poor 30 |
| Defense | Pass Interception 50, Take Charge 20, On-Ball Steal 40, Contest Shot 65, Block Shot 25, Foul 60, Hard Foul 45 |
| Shot location (14 zones) | shot_under_basket 47, shot_close_left/middle/right 5/51/44, shot_mid_left…right 10/10/4/18/58, shot_3pt_left…right 5/16/11/65/3 |

- [COMMUNITY] Nearly every individual and team tendency is editable in roster editing. Accurate edits are time-consuming, so prioritize. — [Operation Sports – Beginner tips for editing a 2K roster](https://www.operationsports.com/beginner-tips-for-editing-your-own-nba-2k-roster)
- [COMMUNITY, 2K20] Roster editors report post-up tendencies are over-represented compared with modern NBA usage, and the CPU still posts often after lowering them. One 2K20 thread warns there is "a lot of misinformation" about how tendencies work. — [Operation Sports forum – Individual tendencies](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/884202-individual-tendencies) (via search summary; page itself returned 403)
- [OFFICIAL] CPU make/miss in 2K20 uses shot timing rather than Real Player Percentage. — [Game Informer – Seven gameplay changes](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)

### Inferences
- [INFERRED] The structure is hierarchical: a top-level "Shot" vs "Drive" vs "Pass/Touches" weight, then sub-tendencies (zone, move type, finish type) used as relative weights in a weighted random choice. Left/right pairs (Drive Right, Post Hook Left/Right) model handedness. "Play Discipline" and "vs Elite…Poor" gate whether the AI follows plays and whether it shoots over better defenders. That makes a good template for an original Utility-AI or behavior-tree weighting table.
- [INFERRED] Tendencies are decoupled from ratings (Jaylen Brown has Shot Mid 84 rating but Shot Mid tendency 10). An original game should keep "how often" (tendency) separate from "how well" (attribute).

### Gaps
- No official description of how tendencies are sampled (normalization, cooldowns, context modifiers).
- Team-level tendencies/playbooks not covered in this research.

---

## 6. Signature animations and attribute/height gates

### Takeaway
2K20 stores signature slots per player (jump shot base + release(s), free throw, dribble style, moving dribble move variants, size-up package, triple-threat style, layup package, a list of dunk packages, post hook/fade/hop/spin shots). It added 27 signature dribble styles. Animation access for created players is gated by attribute thresholds, overall and position/height. Example 2K20 gates: Pro Contact Dunks need 84 Driving Dunk; Bigman Contact Dunks need 75 Standing Dunk.

### Cited Findings
- [DATA] Signature slots in one 2K20 record: Upper Release (and Upper Release 2), Lower Base (jump shot), Free Throw, Spin Jumper, Hop Jumper, Dribble Pull-Up, Dribble Style (e.g., SLASHER), Moving Crossover/Behind-Back/Spin/Hesitation variants, Size-Up Package, Triple Threat Style, Layup Package, Dunk Package plus a list of dunk sub-packages (e.g., basic one-handers off two, under-basket regular, rim grazers off one, quick drops off two, leaning slams; up to ~15 slots, rest NULL), Post Hook, Post Fade, Post Hop Shot, Post Spin Shot, Post Shimmy Hook/Fade, Dunk Emotion, Animation Blending %, Contested style. — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)
- [OFFICIAL] 2K20 added 27 Signature Dribbling Styles: 7 generic (Base, Big, Power, Fundamental, Quick, Slasher, Shifty) and 20 based on real players. Available in MyCAREER. The left stick changes dribble rhythm/pace. A new size-up mechanic chains standing moves by flicking the right stick. New advanced moves (wrap escapes, fake step-back, stutter chop, shammgods, fake sham-hesi). Triple-threat options expanded. Motion engine continues with better foot planting, momentum modeling and motion-style variation. — [Game Informer – Seven gameplay changes](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [COMMUNITY, 2K20] Contact dunk gates (consistent contact dunks also need the Contact Finisher badge): — [Lockercodes – 2K20 contact dunk requirements](https://lockercodes.io/nba-2k20/contact-dunk-requirements/) (via search summary; direct fetch returned 403)

| Package | Overall | Attribute gate | Position |
|---|---|---|---|
| Pro Contact Dunks | 70 | Driving Dunk 84 | any |
| Elite Contact Dunks | 70 | Driving Dunk 85 (single source; unconfirmed) | any |
| Small Contact Dunks | 65 | Driving Dunk 85 | PG/SG/SF |
| Bigman Contact Dunks | 65 | Standing Dunk 75 + Driving Dunk 50 | PF/C |

- [COMMUNITY] Pro/Bigman contact dunk gates were unchanged from 2K20 to 2K21. — [Diamond Lobby – 2K21 contact dunks](https://diamondlobby.com/nba-2k21/how-to-get-contact-dunks/)
- [COMMUNITY] A 2K20 PG build reaches 84 Driving Dunk at 99 OVR, which is exactly enough for Pro Contact Dunks. Builders aimed attributes at these thresholds. — [KeenGamer PG build](https://www.keengamer.com/articles/guides/nba-2k20-guide-to-creating-the-best-pg-build/)
- [COMMUNITY][OTHER YEAR claim about 2K20] A 2K21 guide states the 2K20 Pro Dribble Moves requirement was 70 Ball Handle (2K21 raised it to 85, later patched to 80). — [Lockercodes – 2K21 animation requirements](https://lockercodes.io/nba-2k21-animations/) (via search summary)
- [COMMUNITY][OTHER YEAR – 2K24] Later games list dunk packages with Driving Dunk/Standing Dunk/Vertical minimums *and* height ranges (e.g., a basic two-foot two-hand package at 45 with height 5'7"–7'3"). This is the same gating pattern with height added. — [Dexerto – 2K24 dribble requirements](https://dexerto.com/nba-2k/all-nba-2k24-dribble-animation-requirements-crossovers-size-ups-more-2287090); [Prima Games – 2K24 dribbling requirements](https://primagames.com/gaming/all-dribbling-animation-requirements-in-nba-2k24)
- [COMMUNITY] Rim Protector badge unlocks additional block animations, so badges also act as animation gates. — [HoopsGamers badges guide](https://hoopsgamers.com/nba-2k20-all-in-one-complete-badges-guide)

### Inferences
- [INFERRED] Data model: `AnimPackage { id, category, minAttr{attr:value}, minOverall, heightRange, positions[], requiredBadge? }`. Players own a loadout of package IDs per slot. Equip validation runs against current attributes. 2K20 data shows a "dunk package list" (multiple equipped dunk sub-packages) rather than a single dunk style.
- [INFERRED] The 2K20 gates are thresholds that builders target exactly (84 DD, 70 BH), and this shapes how players build. An original game should publish thresholds in-UI to avoid the "hidden requirement" frustration.

### Gaps
- Complete 2K20 tables for layup packages, jump-shot bases/releases, dribble styles, size-ups, and non-contact dunk packages were not found. Searches returned 2K21+ tables only.
- 2K20 height ranges for animation packages not found.

---

## 7. MyPLAYER builder (2K20)

### Takeaway
2K20 replaced 2K19's fixed archetypes with a multi-step builder: position → Skill Breakdown pie (four skills: Finishing, Shooting, Playmaking, Defense/Rebounding; the primary + secondary emphasis names the archetype) → Potential (per-attribute caps from a budget) → Physical Profile pie (Agility/Strength/Vertical) → height/weight/wingspan sliders that shift caps ± a few points → Takeover choice → test drive at any overall with badges. It yields "over 100" archetypes. Category potential determines badge points per category, and HOF is available only in primary skill(s). Reviewers praised the flexibility; some found it still limiting, and VC-gated upgrades drew heavy criticism.

### Cited Findings
- [OFFICIAL, via press] Builder lets players tweak base values, choose their takeover, and set a potential cap for each major skill. "Over 100 different archetypes". Up to 10 saved archetypes. Pick a test overall and assign badges before committing. — [Game Informer – ease the grind](https://www.gameinformer.com/index.php/preview/2019/08/21/visual-concepts-promises-to-ease-the-grind-in-mycareer)
- [COMMUNITY] Skill Breakdown pie categories: Finishing, Shooting, Playmaking, Def/Reb. Physical Profile pie: Agility, Strength, Vertical. Badge tiers Bronze–HOF, with HOF only in Primary Skill(s). — [HoopsGamers 2K20 builder](https://hoopsgamers.com/nba-2k20-myplayer-builder)
- [COMMUNITY] Pie charts are pre-set per position. You pick a chart rather than drawing your own, then go to the Potential screen. One guide recommends the even Physical Profile chart (a third each). — [DBLTAP – 2K20 pie charts](https://www.dbltap.com/posts/nba-2k20-pie-charts-which-one-should-you-choose-01dmxekxza9x); [search summary of 2K20 builder guides](https://apptrigger.com/2019/08/23/nba-2k20-myplayer-builder)
- [COMMUNITY] Test builds can be tried up to 99 overall. ~100 archetypes. — [RealSport101](https://realsport101.com/article/nba-2k20-every-badge-available-to-you-on-myplayer-demo-defense-finishing-shooting-download-release-date)
- [COMMUNITY] Worked example of the build flow (PG): choose the playmaking-dominant pie → Physical Profile pie #1 (speed/accel/some vertical, less strength) → allocate attribute points (staying near category targets preserves badge counts) → height 6'3"→6'5" (+Driving Dunk to 80, +7 Defensive Rebound) → weight 178 lb (+2 Lateral Quickness, more vertical, small Interior Defense loss) → wingspan 78.9" (+2 shooting; 3PT 77, reaching 81 at 99 OVR) → Takeover (Playmaker / Slashing / Shot Creator). Ball Handle cap 95 (99 at 99 OVR per guide). Badge points 12/15/24/9 = 60. — [KeenGamer PG build](https://www.keengamer.com/articles/guides/nba-2k20-guide-to-creating-the-best-pg-build/)
- [COMMUNITY] Height trade-off example: at 6'6" a guard build loses cap points on key skills, up to −5 Ball Handle, so the guide stops at 6'5". Minimum weight (175 lb) lowers Strength but raises Vertical and Speed. A shorter wingspan (75.8") slightly raises shooting and ball handling. The guide's "Potential" step maxes 13 chosen attributes, then spends leftover points (e.g., Defensive Rebound 52). — [FenixBazaar – 2K20 Kobe build](https://fenixbazaar.com/2019/08/25/nba-2k20-kobe-bryant-build/)
- [COMMUNITY] Wingspan trade-off: longer wingspan improves block, rebound, steal and shot contest, but guides say shorter wingspan favours shooting. — [KeenGamer – Sharpshooter build](https://www.keengamer.com/articles/guides/nba-2k20-the-best-sharpshooter-build/); [KeenGamer PG build](https://www.keengamer.com/articles/guides/nba-2k20-guide-to-creating-the-best-pg-build/)
- [OFFICIAL – 2K League variant] The NBA 2K League's archetype list uses 25 archetypes (5 per position), each a primary + secondary skill pair (e.g., PG "Scoring Machine" = Sharpshooting primary / Defending secondary). This is the League's version, not retail MyPLAYER. — [NBA 2K League – Official archetype info](https://2kleague.nba.com/official-archetype-info)
- [COMMUNITY] A fan build tool enumerates/ranks builds within a pool of 11,200 builds. — [HoopsGamers 2K20 builder](https://hoopsgamers.com/nba-2k20-myplayer-builder)
- [COMMUNITY reception] Praised: Wccftech called the revamped creator a reason MyCAREER improved (8.5/10). Digitally Downloaded welcomed the "heavily modified player builder". — [Wccftech review](https://wccftech.com/review/nba-2k20-veteran-comeback/); [Digitally Downloaded review](https://www.digitallydownloaded.net/?p=42551). Criticized: Digital Trends said online competitors may fall behind without grinding VC (pay-to-win feel). Kotaku said the core is still compromised by VC, "less rotten" than prior years. Prima noted skill improvement requires in-game currency. — [Digital Trends](https://digitaltrends.com/gaming/nba-2k20-review); [Kotaku](https://kotaku.com/surprise-nba-2k20-is-still-full-of-bullshit-microtrans-1838000636); [Prima Games PC review](https://primagames.com/featured/nba-2k20-pc-review-glitz-glamor-and-gambling)

### Inferences
- [INFERRED] Builder model for an original game:
  1. `Position` → selects allowed pie presets and height range.
  2. `SkillPie` preset (4 slices) → primary = largest slice, secondary = 2nd. Archetype name = f(primary, secondary), e.g., "Playmaking Shot Creator". With 5 positions × several pies × takeover choices, you get ~100+ named archetypes.
  3. `Potential`: a cap budget distributed to individual attributes. Per-attribute max depends on pie slice and body.
  4. `PhysicalPie` (Agility/Strength/Vertical) → caps for Speed/Accel/Lateral vs Strength vs Vertical.
  5. `Body`: height, weight, wingspan apply ± deltas (the sources show typical ±2 to ±7 per notch range). Taller → better rebounding/finishing inside, lower handle/speed caps. Heavier → strength up, speed/vertical down. Longer → defense/rebounding up, shooting down.
  6. `Takeover`: pick from 2–3 options derived from primary/secondary.
  7. `BadgePoints[cat] = g(sum of potential caps in cat)`, max tier HOF only in primary.
  8. Test-drive mode at any OVR before committing. This was a widely liked feature to copy.
- [INFERRED] Main criticism to avoid: hidden trade-offs (caps that silently drop at a height notch) and monetized attribute progression.

### Gaps
- Exact pie-chart presets per position, the potential budget size, and the cap-delta table per height/weight/wingspan notch were not found in text. A YouTube walkthrough (Austin MVP) reportedly shows them but wasn't accessible.
- Height/weight/wingspan min/max ranges per position not retrieved.
- Full official list of 2K20 archetype names and the 2K20 takeover list not retrieved.
- A Forbes review reportedly called the builder "too limiting". URL not retrieved, so it is not cited.

---

## 8. Progression (systems level)

### Takeaway
2K20 MyPLAYERs start at 60 OVR. Attributes are raised toward the build's potential caps (with VC, the monetized currency). The developer target was the 80s in "weeks, not months". Above 95 OVR, progress is earned only through on-court performance, in decimal increments up to 99, with a 95 floor. Badges progress by filling per-category meters through any relevant action.

### Cited Findings
- [OFFICIAL, via press] Start at 60 OVR. Reaching the 80s takes "weeks instead of months" (senior producer Ben Bishop). Above 95, progression is performance-based rather than VC-based, in small increments (e.g., 95.6, 96.3) toward 99. Rating can fall with poor play but never below 95. Progression from 95–99 is weighted toward competitive play against other humans rather than beating the CPU. — [Game Informer – ease the grind](https://www.gameinformer.com/index.php/preview/2019/08/21/visual-concepts-promises-to-ease-the-grind-in-mycareer)
- [OFFICIAL, via press] Badge meters are per category. Any action in the category progresses it. A level-up allows a respec in that category. — [Game Informer – ease the grind](https://www.gameinformer.com/index.php/preview/2019/08/21/visual-concepts-promises-to-ease-the-grind-in-mycareer)
- [COMMUNITY] Doing well in a category's area of play earns its upgrade points. Leveling a category lets you unlock/upgrade one badge there. Solo games were reported as fastest for badge points. — [search summary of Twinfinite/RealSport 2K20 badge guides](https://twinfinite.net/guides/nba-2k20-get-badges-how/)
- [COMMUNITY] Upgrading skills requires spending in-game currency (VC). — [Prima Games PC review](https://primagames.com/featured/nba-2k20-pc-review-glitz-glamor-and-gambling); [Digital Trends](https://digitaltrends.com/gaming/nba-2k20-review)
- [DATA] NPC players store Potential (e.g., 86) and peak-age window (25–32) for franchise-mode development. — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)

### Inferences
- [INFERRED] Two progression tracks: (1) attribute points filling toward per-attribute caps, where OVR is recomputed; (2) badge XP per category giving badge points. An original game can drop the currency link and award attribute points from XP, keeping the "last stretch earned by performance only" idea for prestige.

### Gaps
- Exact attribute-upgrade cost curve and per-category badge XP thresholds for 2K20 not found. Monetization detail intentionally skipped.

---

## 9. Fatigue / energy and how it scales performance

### Takeaway
2K20 uses a visible per-player energy bar. Below a threshold the bar flashes yellow, sprint drops to run speed, and the player tires faster. Energy also reduces shooting and other effectiveness, as shown by the badges that exist to offset fatigue penalties. Stamina sets the pool and Hustle covers effort plays.

### Cited Findings
- [OFFICIAL, via press] Visual Concepts researched real NBA sprint speeds to tune bursts. When energy falls below a threshold, a flashing yellow effect appears around the stamina bar. The player then slows to run speed and tires faster, so sprint must be used selectively. — [Game Informer – Seven gameplay changes](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- [COMMUNITY] Energy-linked badges: Tireless Shooter (smaller jump-shot penalty when fatigued), Relentless Finisher (less energy lost on contact finishes), Handles for Days (less energy per chained dribble move), Tireless Defender (less energy lost on hard defense), Brick Wall (drains opponents' energy on screen contact). — [HoopsGamers badges guide](https://hoopsgamers.com/nba-2k20-all-in-one-complete-badges-guide)
- [DATA] Stamina and Hustle are stored physical attributes (e.g., 80/80 on a 79 OVR wing). — [2kauction – Jaylen Brown 2K20](https://2kauction.com/mynba/2k20/players/jaylen-brown)

### Inferences
- [INFERRED] The energy model has (a) actions with energy costs (sprint, dribble moves, contact finishes, defensive effort), (b) a low-energy state that removes sprint and speeds up drain, and (c) a fatigue multiplier on shot success/timing window. Badges scale (a) or (c). For an original game: `effectiveAttr = baseAttr * lerp(fatigueFloor, 1, energy01)` for shooting and athletic attributes, plus a hard state change below ~X% energy. The exact threshold and floor are design choices; 2K's values are unpublished.

### Gaps
- Numeric energy threshold, per-action costs, recovery rates and the exact attribute scaling vs energy for 2K20 were not published or found.
