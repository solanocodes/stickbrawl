# NBA 2K20: Defense, Steals, Blocks, Rebounding, Contact, Fouls and Ball Physics (mechanics notes for reimplementation)

Evidence labels used throughout:
- **[Official]**: Visual Concepts / 2K statements (Mike Wang's 2K20 gameplay blog as relayed by press, patch notes, Wang tweets).
- **[Community]**: player guides, slider-tuner notes, forum observations. Not verified by the developer.
- **[Other year]**: the claim is about a different 2K edition and is included only for contrast.
- **[Inferred]**: my reasoning from the cited material. It is not a sourced fact.

Source access note: the official 2K20 blog on nba.2k.com wasn't archived or reachable. operationsports.com and twinfinite returned 403, nba-live.com (NLSC) returned 503, and web.archive.org and reddit were blocked from this environment. The 2K20 blog content below therefore comes from press reproductions (Game Informer, Bleeding Cool, Hoops Gamers/NBA2KW) and from search-result summaries of the blocked pages. Each item is marked accordingly.

---

## 1. On-ball defense: stance/shuffle, intense D, hands up/down, positioning, body-up/ride, cut-offs, lateral quickness and perimeter ratings

### Takeaway
2K20's on-ball defense is a stick-driven motion system (the 2K18 motion engine, upgraded) with three layers on top. First, an anticipation cue called "Read & React": an arrow under the ball handler shows his lean or intended direction, and it appears earlier for better defenders. Second, a rebuilt "body-up ride" contact system: when the defender is in the right place, a drive turns into a stonewall, a ride-along, a forced pickup or a fumble. Third, a global tuning layer (Body-Up Sensitivity, On-Ball Defense, Lateral Quickness, Driving Contact Shot Frequency) that decides how "sticky" the defender is. Ratings mostly act on timing windows and probabilities. They aren't raw speed.

### Cited Findings
- **[Official]** Visual Concepts' internal name for the 2K20 defensive toolset is "Read and React Defense." Wang said the goal was to make on-ball defense feel more predictable and to push players to pick their spots instead of spamming steal. — [Game Informer preview, Aug 5 2019](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- **[Official]** On defense, a small arrow under the ball handler shows where he is leaning or trying to go. Per Wang, "the arrow shows up at different times based on the defender's abilities." Better defenders get the cue earlier. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/)
- **[Official]** Anticipating the handler and cutting off his path can produce three outcomes: a **stonewall**, a **forced pickup** (dribble killed), or a **fumble** (loose ball). — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers summary of Wang blog](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Official]** The blog cites "a greatly improved body-up ride system" plus improved defensive footwork, intended to make 1-on-1 battles resolve more predictably. — [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/); [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Official]** The 2K18 motion engine favors stick responsiveness over animation-driven play. 2K20 adds better foot planting, momentum modeling and motion-style variation, so "you'll quickly feel the difference between a lumbering big vs. a quick, explosive guard." Speeds were tuned against research on real NBA sprint speed and acceleration. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Official]** Sprint is a limited resource. Below an energy threshold the stamina bar flashes yellow and the player drops to run speed and tires faster. No threshold value was published. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/)
- **[Official]** Patch 1.05 (late Sept 2019) "widened the speed gap," mainly by slowing low-rated bigs. That changes how well bigs can guard in space. — [Fenix Bazaar on patch 1.05 / Wang tweets](https://fenixbazaar.com/2019/10/01/nba-2k20-patch-notes-update-1-05-looks-at-badges-roster-issues/)
- **[Community]** Controls: hold **LT/L2** for Intense-D (a low defensive stance). The **right stick** handles hands up, contest and steal. — [Magic Game World 2K20 defense controls](https://www.magicgameworld.com/nba-2k20-xbox-one-controls-for-basic-defense/)
- **[Community]** Hold **both triggers** for a fast shuffle that keeps you in stance while you cover dribble lanes. Near the sideline or corner, a **tap of Circle/B** nudges the dribbler back and can push him toward the boundary. — [RealSport101 2K20 defense tips](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster). Conflict: other 2K20 control lists map tap or double-tap Circle/B to **flop** ([Magic Game World](https://www.magicgameworld.com/nba-2k20-xbox-one-controls-for-basic-defense/)).
- **[Community]** A user-controlled on-ball defender guards tighter than the CPU defender, so guides say not to leave the CPU on a dribbler for more than a few seconds. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** Slider tuners say "defensive stickiness" is set by **Body-Up Sensitivity** ("higher means harder to drive"), **On-Ball Defense** and **Lateral Quickness**. Their advice is to lower those to loosen defense, and to touch Lateral Quickness only as a last resort. — [Rudy's NBA 2K20 All-Pro Sliders (Google Doc)](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** "Driving Contact Shot Frequency and Acceleration affect defender halo when driving vs blocked. High = catchup contact animations, Low = breakaway speed by ball handlers." Driving Contact Shot Frequency is described as "similar to body up sensitivity." — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** Another tuner set On-Ball Defense to 0 and still recommended defending manually with stance (LT) and hands up (RT). He saw occasional blow-bys and reported that a **Vertical** slider of 0 made "animations shorter," gameplay snappier and "reduces sliding." The **Hustle** slider, at high values, "trigger[s] animations faster." — [thaliveking 2K20 movement sliders](https://thaliveking.wordpress.com/2019/09/20/nba-2k20-player-movement-sliders-work-in-progress-9-20/)
- **[Community]** Movement sliders come in max/min pairs for Speed and Acceleration, with and without the ball. "Increase max to boost speedy players. Min affects slow bigs more. Too low = quicksand." Acceleration "affects off ball more than on ball." Speed "has bigger effect when [you] don't have ball." — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** "Clamps" was new in 2K20, aimed at perimeter defenders. A later description says it keeps the defender in front of the handler on the perimeter for longer. "Defensive Stopper" was removed and replaced by more context-specific badges. — [Hoops Gamers 2K20 badges list](https://hoopsgamers.com/nba-2k20-badges-list-several-new-modified-removed-remaining-badges-revealed)
- **[Community]** One forum commenter said bad defenders "give up blow-bys even after a contact animation a good amount," meaning a bump animation doesn't guarantee containment and the outcome still depends on ratings. — [Operation Sports forum, "Onball Defense is non existent" (search summary)](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/884131-onball-defense-is-non-existent?p=23806465)
- **[Community]** Da_Czar (2K community contact, relayed second-hand) said the starting difficulty level changes hidden "behind the scenes tuning and adjustments." Sliders therefore aren't the only tuning layer. — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Other year: 2K21 next-gen]** Wang called the prior-generation body-up interactions more "canned." In 2K21 next-gen, driving straight into a defender "will stop them in their tracks, lead to charges, or force pickups," and steps are procedural instead of sliding. — [PlayStation Blog, NBA 2K21 gameplay deep dive](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)

### Inferences
- **[Inferred] Shape of the 2K20 on-ball model.** It looks like a continuous stick-driven locomotion layer, with discrete contact "events" chosen from a library of paired animations when two capsules meet inside a contact radius (the "defender halo"). Wang's own "canned" remark about that generation supports the paired-animation reading. The event chosen (stonewall, ride/bump, pickup, fumble, blow-by) appears to depend on:
  - (a) whether the defender is ahead of the handler on the handler-to-basket line;
  - (b) whether he reacted to the Read & React cue in time. That window is widened by Perimeter Defense / Lateral Quickness and by badges like Clamps;
  - (c) attribute contests: defender lateral quickness, strength and perimeter D against handler speed with ball, ball handle and strength;
  - (d) global scalars: Body-Up Sensitivity, On-Ball Defense, Driving Contact Shot Frequency, difficulty.
- **[Inferred] Reimplementation sketch (UE5).** Give each defender a *DefenderContainScore* evaluated when the handler's predicted path enters the defender's halo, for example a 1.0–1.5 m radius ahead of the defender:
  - `contain = w1*PositionalAdvantage (dot of defender offset vs handler→rim) + w2*ReactedInTime (did stick input match the telegraphed direction within ratingWindow) + w3*(LatQuick - HandlerSpeedWithBall) + w4*(Strength diff) + BodyUpSensitivity`
  - Map contain bands to outcomes: very high → stonewall/forced pickup; high → ride-along (both slowed, handler redirected laterally); mid → bump then the handler continues at reduced speed; low → blow-by. Fumble is a separate roll when the handler's "ball exposure" state is high (see Steals).
  - Make the Read & React cue a gameplay telegraph whose lead time scales with defender rating, for example 0–250 ms earlier for elite defenders. That number is my placeholder; 2K published none.
- **[Inferred]** "Catch-up contact animations" at high Driving Contact Shot Frequency suggest 2K lets a trailing defender trigger contact (pulling himself into the handler) even after being beaten. Lowering the slider removes that rubber-band. A reimplementation should expose this as a tunable "catch-up assist" radius.
- **[Inferred]** Hands up vs hands down is mostly a closeout/contest animation and intensity choice. Its effect on make probability is governed separately (see Blocks/contests: the Gather vs Release slider split).

### Gaps
- No published numbers for halo radius, the Read & React lead-time-per-rating curve, or body-up outcome probabilities. Wang's 2K20 blog gave none, and I couldn't reach the original nba.2k.com post.
- I couldn't confirm the exact 2K20 rating names that feed on-ball defense; Perimeter Defense, Lateral Quickness, Strength and Defensive Consistency are likely. The slider list confirms "On Ball Defense," "Lateral Quickness," "Strength," "Defensive Consistency" and "Defensive Awareness" as attribute-level scalars, but not the per-player rating formula.
- The exact hands-up input in 2K20 is unclear. One source says RS, another says RT, and some guides conflate it with contest.

---

## 2. Steals: reach steals vs pass interceptions, success and reach-in determination, badges, foul rates

### Takeaway
2K20 retuned on-ball steals to be "much more predictable." Each ball handler carries a visible vulnerability ring: a **solid circle** means a steal will probably fail, and **broken lines** mean the ball is exposed. The more broken the ring, the more likely a strip. The ring breaks as the handler moves or performs moves. A steal attempt against a solid ring is the bad case: in practice it gets you a whiff, a reach-in, or beaten off the dribble. Pass interceptions run on a separate track driven by "Hands," Interceptor and passing-lane tendencies. 2K19's steals were seen as overpowered; 2K20 rebalanced them.

### Cited Findings
- **[Official]** On-ball steals were "re-tuned … to be much more predictable." The handler's indicator goes "from a solid circle to broken up lines," and the more broken it is, the likelier he is to lose the ball. — [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/); [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- **[Official]** The ring changes as the handler moves or performs moves, which gives a visible window of exposure. — [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Official, paraphrased by press]** The intent was to make reading the handler and "reaching at the right times" matter, instead of "running around randomly spamming the Steal button." — [Pastapadre (search summary)](https://www.pastapadre.com/2019/08/05/gameplay-improvements-for-nba-2k20); [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- **[Community]** Years later, a long-time player remembered that the CPU handler's circle "would change to a broken circle to flash when they were susceptible to a steal." The same player said the 2K20 ball was "more loose and live. More deflections, steals, bad passes, tips around the rim" than in the PS5-era games. — [Rudy's retrospective in the 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** Inputs: Square/X, or **flick RS down** when crowding the dribbler. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** In 2K19, steal attempts were "almost too successful" and often caused reach-ins. In 2K20 "the balance seems to have been restored." Recognizing the moment (traffic, careless dribbling) matters more than the attempt. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** Tunables: Steal Success (Defense category); Stealing (attribute scalar); **Hands** ("deflections, stealing passes"); **Ball Security** ("lower values make the ball looser and open up more deflections"); Go For On-Ball Steals and Play Passing Lanes (tendencies); **Reaching Foul Frequency** (Fouls). — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08); [thaliveking sliders](https://thaliveking.wordpress.com/2019/09/20/nba-2k20-player-movement-sliders-work-in-progress-9-20/)
- **[Community]** One tuner set Steal Success to 0 and reach-in frequency to about 0–5 so that steals came "more from pass interceptions." He noted that "reaching gets you beaten," yet the ball "can still be knocked loose because of the low ball security setting." That shows strip success, foul and deflection/looseness are separate knobs. — [thaliveking sliders](https://thaliveking.wordpress.com/2019/09/20/nba-2k20-player-movement-sliders-work-in-progress-9-20/)
- **[Community]** Community slider sets vary Steal Success widely (e.g. 20 vs 75; 55/60; 65/60) and Reaching Foul Frequency (55, 60, 70, 90/70, 100). These are user choices, not defaults. — [OS 2K20 MyLeague community set (search summary)](https://forums.operationsports.com/forums/forum/basketball/nba-2k-basketball/nba-2k-basketball-sliders/881887-2k20-myleague-community-slider-set-user-v-user-and-user-v-cpu); [Rudy's doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** Badges: **Interceptor** improves success on passing-lane steals (the list calls it "back"). **Pick Pocket** carried over. **Heart Crusher** (new) drains the opponent's Takeover meter on a block or steal. **Trapper** (new) makes trapped handlers struggle more. **Off-Ball Pest** (new) improves bumping and harassing off the ball. — [Hoops Gamers 2K20 badges list](https://hoopsgamers.com/nba-2k20-badges-list-several-new-modified-removed-remaining-badges-revealed)
- **[Community]** The "Lockdown defender" Takeover (one of three defensive Takeovers) raises the chance of blocks and steals. Fouls and turnovers drain the Takeover meter faster. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)

### Inferences
- **[Inferred] Steal resolution model consistent with the sources.** When the defender presses steal and the ball is within reach (distance and facing check):
  - `P(strip) = base * StealSuccessSlider * f(StealRating) * Exposure(ring state) * AngleFactor * BadgeMult(Pick Pocket) * TakeoverMult`
  - `P(reach-in | no strip) = ReachFoulSlider * g(contact with handler body, reaching across/behind, exposure LOW, low defender rating)`
  - `P(defender off-balance)`: a failed reach puts the defender in a recovery animation, which is the "reaching gets you beaten" penalty.
  - `Exposure` is a 0–1 state driven by the handler's current action: dribble moves, crossovers into traffic, dribbling with the ball on the defender's side, sprinting/turbo dribbles, fatigue, and his Ball Handle / Ball Security. The UI ring is just a visualization of it, quantized from solid to broken.
- **[Inferred]** The community idea of "steal on the dribble" corresponds to this exposure window: the ring breaks while the ball is exposed during a move or an unprotected dribble. A faithful reimplementation should time-gate exposure to dribble-cycle phases (ball out of hand on the defender's side = high exposure; ball in the off-hand behind the body = low).
- **[Inferred]** Pass interception is a separate per-pass check: a lane-proximity test at pass launch and in flight, then a reaction check on Hands / Pass Perception / Interceptor / Play Passing Lanes. Ball Security and Hands also produce non-possession **deflections**, which create loose balls. That matches the "more deflections" feel players remember.
- **[Inferred]** Rough foul-rate design target: calibrate defaults so user steal rates land near real NBA team steals per game. The 2K20 tuner above calibrated against TeamRankings' steals-per-game table, which the doc links. Reach-ins should punish button spam enough to keep steals in that band. This is a design suggestion, not a measured 2K figure.

### Gaps
- I found no official or community-measured numbers for strip probability, how the ring maps to probability, or reach-in rates. nba2klab-style tests couldn't be reached.
- Pick Pocket's 2K20 effect is described inconsistently: "strip success," "steal without reach-in," and a likely mix-up with post defense. I couldn't verify the official tooltip.
- 2K20 default values for Steal Success and Reaching Foul Frequency aren't confirmed. One tuner says all sliders default to 50/50 "unless stated otherwise," but that is unverified and difficulty-dependent.

---

## 3. Blocks: timing, jumping, verticality and hands-up contests, goaltending, ratings, badges, chase-downs

### Takeaway
In 2K20, contesting and blocking are **manual, timing-based jump inputs**: Triangle/Y or an RS flick up. Earlier games stuck a hand up automatically from stance. A good contest has two parts: the closeout/takeoff (whether the hands come up and how hard the defender jumps out) and the contest at the release (how much it lowers make probability). Sliders tune these separately, and they're separate for layups and jumpers. Rim protection came from a large library of new in-air collision, grab-block, swat and hard-foul animations. Players remember great shot blockers as very hard to score on at the rim.

### Cited Findings
- **[Official]** Paint defense gained "hundreds of new in-air collision animations," plus hard fouls, grab blocks and swats. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Community]** In past editions, LT/L2 plus the RS put a hand up automatically. In 2K20 contesting is manual and timing matters more. Contest once the shooter's feet leave the ground, using Triangle/Y or a quick RS flick up. The same inputs block when you're close: "there's a good chance you'll get a hand on the ball." — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** **Verticality:** push the LS *away* from the shooter while contesting and the defender jumps straight up. That avoids the foul and still lowers the shot's openness. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** Advice to use the contest button sparingly unless you trust your timing, because mistimed jumps cause fouls or get you beaten. — [Tom's Guide 2K20 tips (search summary)](https://www.tomsguide.com/uk/news/8-essential-nba-2k20-tips-to-up-your-game-on-the-court)
- **[Community, generic 2K, not year-specific]** Start the block a split second before release. Sprint + Block gives a more aggressive swat that also draws more fouls. Chase-down blocks are high-risk, high-reward and timing-dependent. — [NBA Blast blocking guide](https://nbablast.com/mastering-the-art-of-blocking-in-nba-2k-games/)
- **[Community]** Shot-defense sliders: **Layup Defense Strength (Takeoff)**, **Layup Defense Strength (Release)**, **Jump Shot Defense Strength (Gather = closeouts)**, **Jump Shot Defense Strength (Release = contest)**. Takeoff/Gather at 0 gives "weak closeouts … often hands down." At 100 you get "hands up, jumping out at shooters." Release at 0 makes "shot contests … ineffective." At 100, players "hit less shots when closely guarded." Takeoff/Gather "has no effect on the shot %"; Release controls contest effectiveness. — [Rudy's 2K20 sliders doc, summarizing OS slider-explanation threads](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** The relative Gather vs Takeoff settings steer CPU shot selection. If Layup Takeoff is lower than Jump Shot Gather, the CPU forces its way into the paint. If Jump Shot Gather is too low, you get open perimeter players and "a lack of proper … jump-shot animations." — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** **Inside Contact Shot Frequency:** "0 results in uncontested layups, 100 challenges hard but can cause goofy interrupted layups from behind." **Contact Shot Success** (offense) scales how often contact shots still go in. — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** New 2K20 badges: **Intimidator** ("impact on all block and contest attempts"), **Pogostick** (faster re-jumps on blocks; "spamming jump has limited benefit"), **Post Move Lockdown** (paint). **Chasedown Artist** and **Rim Protector** carried over. Rim Protector can go on any build but is capped at Bronze unless the player is built as a secondary defender. — [Hoops Gamers 2K20 badges list](https://hoopsgamers.com/nba-2k20-badges-list-several-new-modified-removed-remaining-badges-revealed)
- **[Community]** Rim Protector is described as improving shot blocking and boosting the Takeover meter for the blocker and his teammates. "Rim protector" is one of the three defensive Takeovers. — [SegmentNext 2K20 badges (search summary)](https://segmentnext.com/2019/09/07/nba-2k20-badges-unlocks-guide/); [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** "Great shot blockers were really tough at the rim" in 2K20, compared with the PS5-era games. — [Rudy's retrospective](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Other year: 2K21]** 2K21 reworked block targeting to rely more on IK, so the defender's hand tracks the ball and clips less. That implies 2K20 blocks were more animation-canned, with hand-ball alignment approximated. — [PlayStation Blog 2K21 deep dive](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)
- **[Other year: 2K21 next-gen]** Wang said the previous system would "snatch" or pull defenders into position to force in-air outcomes. The new Impact Engine resolves in-air contact as it happens. — [PlayStation Blog 2K21 deep dive](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)

### Inferences
- **[Inferred] Block model.** When the defender jumps, compute a window: shot type (layup/dunk/jumper), the shooter's phase (gather, apex, release), the defender's hand reach (height + wingspan + vertical + jump timing) relative to the ball path, and approach direction (front, side, chase-down from behind). If the reach envelope intersects the ball inside the window, roll `P(block) = f(BlockRating, timing error, Intimidator/Rim Protector, Takeover) - g(shooter's Contact Finisher / layup package)`. A positive outcome plays a matched pair from the library (swat, grab block, chase-down pin). Otherwise choose between clean contest, in-air collision (altered shot), or shooting foul.
- **[Inferred] Verticality rule.** A foul is less likely when the defender's horizontal velocity toward the shooter is near zero, which is what "LS away from shooter → jump straight up" produces. Fouls rise with lateral or forward momentum into the shooter's cylinder and with Sprint + Block.
- **[Inferred] Two-stage contest.** Stage 1, the closeout: hand height, jump-out animation and the "openness" metric, driven by distance, closing speed, Takeoff/Gather and hands-up state. Stage 2, the release penalty: a multiplier on make probability from openness at release × Release slider × Intimidator. Copy 2K's separation of layup and jumper versions.
- **[Inferred] Snatching.** 2K20's "snatching" (inferred from Wang's 2K21 remark) means paint collisions were resolved by aligning both players into a pre-authored pair. For a UE5 build, motion warping (UE5's Motion Warping plugin) can reproduce that feel; physics-based contact would match 2K21 next-gen instead.
- **[Inferred]** Pogostick's "limited benefit to spamming" implies a re-jump cooldown that the badge shortens.

### Gaps
- I couldn't confirm goaltending logic or an explicit goaltending call frequency for 2K20. Goaltending is presumably rule-based (ball on downward arc, above rim, or touching the cylinder), but I found no 2K20 source.
- No numeric block windows, chase-down rules or block-rating curves were found.

---

## 4. Rebounding: how the outcome is decided, box-outs, tip-ins/putbacks, loose balls

### Takeaway
2K20 rebounding combines ball-off-rim flight, positioning, an explicit **box-out (hold LT/L2)**, ratings (Offensive/Defensive Rebounding, plus height, vertical and strength), and a new 2K20 badge triangle: **Rebound Chaser** (long rebounds), **Worm** (beat box-outs) and **Box** (counter the Worm). Possession is then claimed through animation. Community tuners describe rebounders "warping" toward the ball, and higher rebounding sliders make that magnetism more aggressive. Rebounding wasn't featured in Wang's 2K20 blog.

### Cited Findings
- **[Official]** Wang's 2K20 gameplay blog, as relayed by Game Informer and Hoops Gamers, doesn't discuss rebounding mechanics. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Community]** New 2K20 rebound badges: **Rebound Chaser** (chase down long rebounds), **Worm** (get around box-outs), **Box** (makes it harder for Worm users). **Putback Boss** carried over. — [Hoops Gamers 2K20 badges list](https://hoopsgamers.com/nba-2k20-badges-list-several-new-modified-removed-remaining-badges-revealed)
- **[Community]** Hold L2/LT when switching onto an offensive rebounder to box him out. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community, later years]** Guides agree across later 2K titles: get between the opponent and the hoop, hold LT/L2 to box out, and press Triangle/Y to go for the ball once it hits the rim. — [VideoGamer 2K24 rebound guide (search summary)](https://www.videogamer.com/?p=376856); [NBA2KW Rebound Chaser badge](https://nba2kw.com/nba-2k-rebound-chaser-badge)
- **[Community]** Tuning notes: **Offensive Rebounding** and **Defensive Rebounding** attribute sliders set to 25 because lower values reduce "warping/aggressiveness." **Attempt Putbacks** is a tendency slider (one tuner set it to 100). Lowering the Inside/Close Shots tendency "may increase kick outs off rebounds." — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** Foul sliders include **Over the Back Foul Frequency** and **Loose Ball Foul Frequency**. — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08); foul-slider list also in [NBA2KW slider explainer (2K23, same category)](https://nba2kw.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more)
- **[Community]** "Dominant rebounder" is one of the three defensive Takeover boosts in 2K20. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** Players remember "tips around the rim" as more frequent in 2K20. — [Rudy's retrospective](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Other year: 2K26, Official]** The 2K26 Courtside Report says the ideal time to jump for a rebound is just before the ball's final bounce off the rim, higher rebounding ratings make that timing easier, and a green indicator flashes on a well-timed attempt. That is a 2K26 feature and not present in 2K20. — [NBA 2K26 Courtside Report: Gameplay (search summary)](https://nba.2k.com/2k26/courtside-report/gameplay/)
- **[Other year: 2K21 next-gen]** Haptic feedback during box-outs scales with the strength of the players and the severity of impact, which implies box-outs are strength-weighted contests. — [PlayStation Blog 2K21 deep dive](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)

### Inferences
- **[Inferred] Likely 2K20 rebound pipeline.**
  1. A miss produces a physically integrated ball trajectory off rim and backboard (see Ball physics).
  2. The game predicts the landing zone early, and AI/assist positioning drives players toward it.
  3. Box-out pairs (defender holding LT, in contact, between attacker and rim) run a strength/rating contest each tick to hold or yield position. Worm adds a chance to slip around; Box resists it.
  4. When the ball enters a "grab envelope" (height/reach + vertical + timing), the eligible players' claims are compared by `rating × position quality × reach-to-ball × badge (Rebound Chaser widens envelope for long boards)`, and the winner's rebound animation snaps or warps the ball to his hands. That is the "warping" tuners complain about.
  5. A tip-in or putback is a branch for offensive players in the envelope, gated by the Attempt Putbacks tendency and Putback Boss.
  6. Over-the-back fouls are rolled when a player from behind makes body contact during the claim.
- **[Inferred]** For an original game, expose "rebound magnetism" (max warp distance and speed) as a tunable. It's the single biggest feel lever and the most criticized one.

### Gaps
- No 2K20-specific developer explanation or community measurement of how rebound winners are chosen. The detailed Reddit rebounding guide (r/NBA2k, Dec 2020, likely 2K21-era) couldn't be fetched.
- Whether 2K20 auto-boxes out for user players without LT, and how strongly height counts against rating, remains unverified.

---

## 5. Collision and physicality: contact resolution, screens and navigation, post defense, charge/block, flopping

### Takeaway
2K20 resolves player contact by detecting contact and then playing **paired, pre-authored animations**: body-up rides, off-ball bumps, screen collisions, post body-ups and in-air collisions. These are layered on stick-driven locomotion. The 2K20 upgrades were a rebuilt body-up ride system, off-ball collisions "reworked from the ground up" on that system, rebuilt screen interactions so defenders stop getting "pulled into animations," an expanded post body-up system, and hundreds of in-air collisions. Badge pairs (Brick Wall vs Pick Dodger) and strength decide screen battles. Wang's own 2K21 next-gen comments describe this generation as "canned" and relying on "snatching" defenders into position.

### Cited Findings
- **[Official]** "Off-ball collisions were reworked from the ground up," using the improved body-up system. Defenders can counter fake first steps, spins and stutters, and can cut off anticipated moves ("put them in a box"). — [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/); [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Official]** Screener vs screen-defender interactions were rebuilt so defenders get around screens without being pulled into animations or getting stuck on other players. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Official]** An expanded post body-up system lets post defenders counter spins, drives, dropsteps and hopsteps. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- **[Official]** Off-ball jukes are tiered into 3 levels to separate elite off-ball movers. Wang noted players spend "90% of the time on the floor without the ball." — [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/)
- **[Official]** Patch 1.05 buffed **Pick Dodger** to match **Brick Wall**'s strength. Screen outcomes are therefore a weighted contest between the screener's and the defender's badge tiers. — [Fenix Bazaar patch 1.05](https://fenixbazaar.com/2019/10/01/nba-2k20-patch-notes-update-1-05-looks-at-badges-roster-issues/)
- **[Community]** Pick Dodger: "doesn't get caught up on screens very easily." Off-Ball Pest: better bumping and harassing off the ball. Brick Wall carried over. Contact Finisher (offense, modified from Posterizer) reduces the penalty on contact dunks and layups in traffic. — [Hoops Gamers 2K20 badges list](https://hoopsgamers.com/nba-2k20-badges-list-several-new-modified-removed-remaining-badges-revealed)
- **[Community]** Take a charge: **hold Circle/B**. Flop: **double-tap Circle/B** (one Xbox description: release B, then press again). — [Magic Game World](https://www.magicgameworld.com/nba-2k20-xbox-one-controls-for-basic-defense/); [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** Charges work best against aggressive drivers. Drivers who run into a set defender get knocked over and usually called for a foul. — [search summary of 2K20 control guides (gameshedge / magicgameworld)](https://www.magicgameworld.com/controls-for-nba-2k20/)
- **[Other year: 2K21 next-gen, Official]** Previous-gen body-ups were more "canned," and the old in-air logic would "snatch" defenders into position to force outcomes. 2K21 next-gen added "let throughs" and hard collisions for off-ball contact, stopped screens pulling defenders in unintended directions, and made charge vs block depend on **beating the driver to the spot** (early → charge, late → block). — [PlayStation Blog 2K21 deep dive](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)
- **[Other year: 2K21 current-gen]** 2K21's blog said contact coverage was increased to slow overpowered moves such as the prior year's (2K20's) hop-step layup, and that bigs get a stronger paint presence. — [Operation Sports, 2K21 gameplay blog (search summary)](https://www.operationsports.com/nba-2k21-gameplay-blog-pro-stick-changes-shooting-motion-styles-more-nba-2k21-demo-arrives-on-8-24/)
- **[Official]** Patch 1.05 also adjusted the Pro Stick window for "hop step gathers," so left or right input now produces normal dunks/layups. — [Fenix Bazaar patch 1.05](https://fenixbazaar.com/2019/10/01/nba-2k20-patch-notes-update-1-05-looks-at-badges-roster-issues/)

### Inferences
- **[Inferred] Contact architecture to reproduce the 2K20 feel.**
  - (1) Kinematic locomotion with capsule avoidance, not rigid-body physics between players.
  - (2) A contact-event classifier on capsule overlap or predicted overlap, typed by context: on-ball drive, off-ball cut, screen, post, in-air, rebound.
  - (3) Per-type resolution: a weighted roll on Strength, relevant ratings, badges, sliders and difficulty, which picks a pair from an animation library.
  - (4) Motion-warp both actors into the pair's alignment. This is the "snatch" and is responsible for the "canned" feel.
  - (5) After the pair, return control with momentum carried over.
- **[Inferred] Screen navigation.** On defender-screener contact, evaluate `navigate = PickDodger tier + defender lateral/strength + whether the defender pre-positioned (over/under via stick) - BrickWall tier - screener strength`. Outcomes: slip through cleanly, get bumped/ridden (delay), or get stuck (a hard collision animation). An Illegal Screen roll applies when the screener is moving.
- **[Inferred] Charge vs block for 2K20.** The 2K20-era rule was probably "defender in take-charge state (holding B), set (low velocity) and in the driver's path" → charge probability, scaled by Charging Foul Frequency. The cleaner timing rule (beat to the spot) is documented for 2K21 next-gen and is a good target for an original game.
- **[Inferred]** Flopping on double-tap is a gamble state. It either draws a charge/foul call or leaves the defender out of the play.

### Gaps
- No information found on 2K20 flop penalties (technical fouls or flop warnings) or flop success rates.
- No published thresholds for screen outcomes or post body-up resolution.
- I couldn't reach the Operation Sports "Gameplay Deep Dive" or the forum threads describing 2K20 contact in detail (403).

---

## 6. Fouls and whistle logic: shooting fouls, reach-ins, blocking fouls, charges, foul likelihood, foul sliders

### Takeaway
Fouls in 2K20 appear to be **probabilistic per event type**, each scaled by its own frequency slider: Over the Back, Charging, Blocking, Reaching, Shooting, Loose Ball and Illegal Screen. They fire when the contact classifier detects the relevant contact and the context matches (reach during a steal attempt, forward momentum into a shooter, a moving screener, and so on). Separate "Contact Shot" sliders decide how often contact *shots* (and-ones, altered layups) happen and succeed, as opposed to whistles. Hidden difficulty tuning sits underneath.

### Cited Findings
- **[Community]** 2K20 foul sliders: **Over the Back, Charging, Blocking, Reaching, Shooting, Loose Ball, Illegal Screen** (frequency, 0–100, user/CPU). One tuner's set: "50/50 on everything except" Charging 100, Blocking 60, Reaching 60, Shooting 60, Loose Ball 60, Illegal Screen 25. His note "I like a low number and this is default" is ambiguous about the stock values. — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** Each foul slider controls how often that specific call happens (the explainer is for 2K23, but the category is unchanged). — [NBA2KW 2K23 sliders explained](https://nba2kw.com/nba-2k23-gameplay-sliders-explained-cpu-user-full-list-default-settings-difficulty-level-more)
- **[Community]** Contact-related non-foul sliders: **Driving Contact Shot Frequency** ("affects contact while driving, similar to body up sensitivity"), **Inside Contact Shot Frequency** (0 → uncontested layups; 100 → hard challenges, sometimes "goofy interrupted layups from behind"), **Contact Shot Success** (offense). — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** Raising foul frequencies is the community's way to punish steal-spamming and running into players. — [realsport101 2K19 sliders guide (search summary)](https://realsport101.com/nba-2k/nba-2k19-sliders-guide-for-a-realistic-experience)
- **[Community]** Contest technique affects shooting-foul risk: pushing LS away from the shooter while jumping reduces fouls. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Official]** 2K20 added "hard foul" animations to paint defense. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- **[Community]** Fouls drain the Takeover meter faster. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** Starting difficulty drives hidden tuning ("behind the scenes tuning and adjustments are based on initial difficulty"), relayed from Da_Czar. — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)

### Inferences
- **[Inferred] Whistle model to reimplement.** For each contact event `e` of type `T`:
  - `P(foul) = clamp(BaseRate_T(context) * Slider_T/50 * DifficultyMult * f(defender ratings, e.g. Defensive Consistency / IQ) * BadgeMods, 0, 1)`
  - Context terms by type:
    - Reaching: was the ball exposed? Did the hand path cross the handler's body? Approach from behind?
    - Shooting: defender horizontal velocity toward the shooter, overlap of the shooter's cylinder, airborne collision severity.
    - Blocking/Charging: defender set state, take-charge input, defender velocity at contact, inside or outside the restricted area.
    - Illegal Screen: screener velocity.
    - Over the Back: contact from behind during a rebound claim.
    - Loose Ball: contact during a loose-ball scramble.
  - Keep "contact shot" (play-on contact that alters or allows an and-one) as a separate roll from "foul called." 2K exposes them separately, and they're major feel levers.
- **[Inferred]** Expose the same slider set in your own game (0–100, 50 = default, user/CPU split). Designers and players will expect it, and it maps cleanly to the probability multipliers above.

### Gaps
- No official default values, base rates or formula for 2K20 foul probability were found.
- No detail on 2K20's restricted-area handling, flagrant/hard-foul escalation, or technicals for flops.

---

## 7. Ball physics: simulated vs scripted, rim/backboard bounces, loose balls, deflections

### Takeaway
None of the 2K20 sources I reached contains a developer statement about ball physics. The evidence points to a **hybrid**: the shot ball and loose balls behave physically (rim and backboard bounces, deflections, tips), while possession changes and catches are animation-driven, with the ball snapped or warped to hands. Tuners talk about rebound "warping." The Ball Security and Hands sliders change how "loose" the ball is, and players remember 2K20's ball as "more loose and live" than later games.

### Cited Findings
- **[Community]** In 2K20 "the ball was more loose and live. More deflections, steals, bad passes, tips around the rim" (retrospective comparison against the PS5 generation). — [Rudy's retrospective](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** The **Ball Security** slider: "lower values make the ball looser and open up more deflections." With low Ball Security, a reach can knock the ball loose even when the steal fails. — [thaliveking sliders](https://thaliveking.wordpress.com/2019/09/20/nba-2k20-player-movement-sliders-work-in-progress-9-20/)
- **[Community]** **Hands** slider: "deflections, stealing passes." — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Community]** Rebounding sliders change "warping/aggressiveness," which implies possession acquisition uses position snapping rather than pure physical catching. — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Official]** Read & React defense can cause a handler **fumble** (loose ball). — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- **[Other year, fan site]** A 2K25-era fan guide says NBA 2K uses "real basketball rim physics," so deflections behave as in real basketball. That is not an official 2K20 statement. — [NBA2KW 2K25 rebound guide (search summary)](https://nba2kw.com/?p=46705)
- **[Other year: 2K21 next-gen]** IK hand-tracking for blocks reduced hand/ball clipping. Ball attachment to hands was still animation- and IK-driven, not a physical grip. — [PlayStation Blog 2K21 deep dive](https://blog.playstation.com/2020/10/14/nba-2k21-gameplay-deep-dive-movement-impact-and-more/)

### Inferences
- **[Inferred] Recommended UE5 approach to match the feel.**
  - (a) Simulate the ball in flight and on rim, backboard and floor with a custom deterministic integrator (gravity, drag, spin/Magnus optional, restitution about 0.75–0.85 on the rim and about 0.55–0.65 on the backboard). Chaos physics alone is less deterministic for netcode. These are design placeholders, not 2K numbers.
  - (b) Use physically resolved deflections for tips, blocked shots and poked dribbles, giving the ball an impulse from the contacting hand's velocity.
  - (c) When a player claims the ball (catch, rebound, steal), play the claim animation and blend or snap the ball to the hand socket over about 50–150 ms. Cap the warp distance and expose it as a slider ("rebound magnetism"/"catch assist").
  - (d) Bias rim outcomes with shot quality, since 2K-style games decide make/miss before release and then choose a trajectory that produces that result. That is consistent with 2K's slider-driven make percentages, but I found no source documenting it for 2K20.
- **[Inferred]** The "rattle in" or "rim bounce" look is best produced by simulating the outcome-constrained trajectory physically, so bounces look real while the make/miss decision stays deterministic.

### Gaps
- No developer statement on 2K20 ball physics was found. I also couldn't verify a search-summary claim that 2K20 reviewers saw realistic bounces with occasional three-pointers that "rattle around the rim," because the source page wasn't identifiable.
- Unknown whether 2K20 decides make/miss before release (very likely, given the shot-success sliders) and then fits the trajectory, or resolves it physically.

---

## 8. Help defense and team defense from the user's perspective: switching, double teams, assignments

### Takeaway
The user controls one defender and can swap to others. A button jumps to the man guarding the ball handler, a hold or double-flick of the right stick selects a specific player, and (inferred from 2K21's change) the L1/LB hold triggered a double team in 2K20. Team defense is otherwise AI, with ACE coaching adjustments, a rewritten transition-defense module, and global Help Defense Strength / Defensive Awareness tunables. The CPU guards the ball less tightly than a good user does.

### Cited Findings
- **[Community]** Press X/A to switch to the defender guarding the ball handler, and switch again once the ball moves. Hold L2/LT after switching to box out. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Official/press summary]** Manual player switching: hold the Swap Player button or double-flick the right stick. — [Hoops Gamers summary of Wang blog](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Official]** The transition-defense module was rewritten with new options including "Protect the Perimeter" and "Wall up," meant to defend threes on the break. — [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20)
- **[Official]** ACE (AI coaching) includes team- and player-specific adjustments, e.g. Utah's on-ball adjustments to Harden, Toronto's lock-deny on Curry, and player-specific Takeover awareness. — [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more)
- **[Community]** Sliders: **Help Defense Strength** (one tuner set 75 for "more paint help and more open kick outs"; another 100). **Defensive Awareness** ("will help on rotations"). — [Rudy's 2K20 sliders doc](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08); [thaliveking sliders](https://thaliveking.wordpress.com/2019/09/20/nba-2k20-player-movement-sliders-work-in-progress-9-20/)
- **[Community]** The **Trapper** badge (new in 2K20) makes trapped handlers struggle more. **Tireless Defender** cuts stamina loss from defensive effort. — [Hoops Gamers 2K20 badges list](https://hoopsgamers.com/nba-2k20-badges-list-several-new-modified-removed-remaining-badges-revealed)
- **[Other year: 2K21]** In 2K21, holding L1/LB "now calls for help defense instead of only a double team." That implies the 2K20 L1 hold was a double-team call. 2K21 also rewrote switching logic to cut bad switches and improved hedge positioning, suggesting those were weak spots in 2K20. — [Operation Sports 2K21 blog (search summary)](https://www.operationsports.com/nba-2k21-gameplay-blog-pro-stick-changes-shooting-motion-styles-more-nba-2k21-demo-arrives-on-8-24/); [PlayStation Blog 2K21 Courtside Report](https://blog.playstation.com/2020/10/21/nba-2k21-next-gen-gameplay-courtside-report-myplayer-ai/)
- **[Community]** A long-time offline player recalled a claim, made before 2K21 next-gen, that the old games had "bad defensive logic" being cleaned up. He also called 2K21's pick-and-roll defense worse, and said it took until 2K23 to fix. — [Rudy's retrospective](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)

### Inferences
- **[Inferred]** For a 2K20-like experience, give the user: (1) "switch to ball defender" (one press); (2) "switch to nearest / pick by RS direction"; (3) a hold-to-double-team call (nearest helper leaves his man); (4) on-the-fly coverage presets for pick-and-roll (over, under, switch, hedge, trap), plus pressure, deny and help levels. Back these with team-level tunables equivalent to Help Defense Strength and Defensive Awareness.
- **[Inferred]** A deliberate gap between CPU and user on-ball tightness rewards manual defense. It's part of the 2K feel and should be a tunable ("AI on-ball containment" multiplier).

### Gaps
- I couldn't verify 2K20's full on-the-fly coaching menu (pick-and-roll coverage options, pressure/deny settings, the switching matrix) from an accessible source.
- The L1 double-team mapping for 2K20 is inferred from the 2K21 change note, not confirmed by a 2K20 source.

---

## 9. 2K20 vs 2K19 changes, post-launch patches on defense, and community criticisms

### Takeaway
Versus 2K19, 2K20 replaced spammable, overly successful steals with a readable vulnerability ring. It added a rating-timed anticipation cue (Read & React), rebuilt body-up, off-ball and screen contact, added hundreds of in-air paint collisions, made contests manual and timing-based, and replaced the generic "Defensive Stopper" with context-specific defensive badges (Clamps, Intimidator, Pogostick, Off-Ball Pest, Trapper, Box/Worm/Rebound Chaser, and others). Patch notes were sparse. The main defense-adjacent changes were a wider speed gap (slower low-rated bigs), a Pick Dodger buff to Brick Wall parity, and a hop-step gather window adjustment. The main criticisms were blow-bys inherited from the 2K18 motion engine, overpowered hop-step layups and baseline drives, rebound warping, and dominant elite scorers. Players also found the game too similar to 2K19.

### Cited Findings
- **[Official]** Changes listed in Wang's 2K20 blog: Read & React defense (arrow cue, rating-timed), steal ring and retuned steals, improved body-up ride, defensive footwork, hundreds of in-air collisions / hard fouls / grab blocks / swats, expanded post body-ups, off-ball collisions rebuilt, screen interactions rebuilt, transition defense rewritten, ACE adjustments, about 80 badges revamped, motion engine upgrade, sprint as a limited resource, and offline AI using user-style shot timing instead of Real Player %. — [Game Informer](https://gameinformer.com/preview/2019/08/05/seven-major-gameplay-changes-coming-to-nba-2k20); [Hoops Gamers](https://hoopsgamers.com/nba-2k20-gameplay-news-details-improvements-feat-motion-engine-dribbling-badges-takeover-defense-ai-more); [Bleeding Cool](https://bleedingcool.com/games/nba-2k20-releases-new-info-on-system-improvements/)
- **[Community]** 2K19 steals were overly successful and drew reach-ins; 2K20 restored balance. Contesting moved from an automatic hand (stance plus RS) to manual timing. — [RealSport101](https://realsport101.com/nba-2k/nba-2k20-tips-improve-your-defense-mycareer-myteam-rush-2v2-patch-update-roster)
- **[Community]** Badge changes: Defensive Stopper removed. New: Clamps, Post Move Lockdown, Heart Crusher, Intimidator, Pogostick, Off-Ball Pest, Trapper, Tireless Defender, Rebound Chaser, Worm, Box. Interceptor "is back." — [Hoops Gamers 2K20 badges list](https://hoopsgamers.com/nba-2k20-badges-list-several-new-modified-removed-remaining-badges-revealed)
- **[Official]** Patch 1.05 (Wang tweets, Sept 30 2019): fewer missed "full white" releases (Wang said percentages were unchanged and this only fixed meter/outcome mismatches), Pick Dodger buffed to match Brick Wall, a Steve Nash signature-dribble bug fixed, the speed gap widened (especially slowing low-rated bigs), the hop-step gather Pro Stick window adjusted, and baseline dunks fixed. — [Fenix Bazaar](https://fenixbazaar.com/2019/10/01/nba-2k20-patch-notes-update-1-05-looks-at-badges-roster-issues/); [NLSC patch 1.05 (search summary)](https://www.nba-live.com/nba-2k20-patch-1-05-addresses-gameplay-technical-issues/)
- **[Community/press]** Earlier patches had sped up pacing, and 1.05 was meant to restore balance. — [Forbes, patch 1.05 (search summary)](https://www.forbes.com/sites/brianmazique/2019/09/30/nba-2k20-patch-105-notes-latest-update-addresses-badge-progression-and-roster-creation-issues/)
- **[Community]** Most later 2K20 patch notes (through 1.14) were generic ("Many, many more fixes…"). I found no patch note that explicitly retuned steals or blocks. — [NLSC official patch notes thread (search summary)](https://forums.nba-live.com/viewtopic.php?p=1980185); [Operation Sports patch 1.11 (search result)](https://www.operationsports.com/nba-2k20-patch-1-11-available-patch-notes-here)
- **[Community]** Criticism: "The new motion system for 2K18 came riddled with blow by defense that heavily favored the offensive side of the ball," and 2K20 carried that over. — [NLSC forum, "Player Movement Issues" (search snippet)](https://forums.nba-live.com/viewtopic.php?p=1984902). Context: "in 2K18, it was easy to blow past defenders of all kinds." — [Game Informer 2K20 wishlist (search snippet)](https://gameinformer.com/the-sports-desk/2019/06/04/the-nba-2k20-wishlist). Counterpoint: Operation Sports found 2K20's blow-by animations "much better than last year's effort." — [OS 2K20 Gameplay Deep Dive (search snippet)](https://www.operationsports.com/nba-2k20-gameplay-deep-dive)
- **[Community]** Retrospective weaknesses: baseline moves and drives "a bit too easy," elite scorers dominant ("Harden … practically unstoppable"), weaker drive-and-kick. Strengths: transition urgency, a loose/live ball, strong rim protectors. — [Rudy's retrospective](https://docs.google.com/document/d/1RKmUNXm3MZyHSmIYPIiV9a5choqSsUv0IFqkE4VXY08)
- **[Other year: 2K21]** 2K21 increased contact coverage specifically to slow overpowered moves like 2K20's hop-step layup. — [Operation Sports 2K21 blog (search summary)](https://www.operationsports.com/nba-2k21-gameplay-blog-pro-stick-changes-shooting-motion-styles-more-nba-2k21-demo-arrives-on-8-24/)
- **[Press]** Digital Trends said 2K20 "feels pretty similar to last year's iteration," with "uninspired gameplay." — [Digital Trends review (search summary)](https://digitaltrends.com/gaming/nba-2k20-review)

### Inferences
- **[Inferred] Lessons for an original game.**
  - (1) Make steal success **readable**, with a visible exposure state, and punish blind attempts. That was 2K20's main design fix over 2K19.
  - (2) Gate on-ball containment on **anticipation plus position plus ratings**, not raw speed, or blow-bys dominate, as in the 2K18-era complaints.
  - (3) Give each paint move (especially hop-steps and baseline drives) enough contact coverage so it can't become an unstoppable animation path.
  - (4) Cap rebound and catch warping.
  - (5) Expose the 2K-style slider families (Body-Up Sensitivity, Steal Success, Ball Security, Hands, Help Defense, the Takeoff/Gather vs Release contest split, per-type foul frequencies, movement max/min) for tuning and player customization.

### Gaps
- I couldn't retrieve the official nba.2k.com 2K20 blog text or the full Operation Sports/NLSC copies (403/503, and web archive blocked), so some official phrasing is reconstructed from press summaries.
- There's no explicit official statement of how Read & React or steal tuning changed between launch and later patches. Sparse patch notes make it impossible to say whether steals or blocks were silently retuned.
- I found no reachable Reddit or YouTube community test data (e.g. nba2klab steal or contest tests) for 2K20.
