# Legal and IP Boundaries for an Original Basketball Game That Plays Like NBA 2K20 (as of December 2026)

> This is background research, not legal advice. It focuses on US law, with short EU/UK notes. Anything marked "lawyer" below needs a qualified IP/games attorney before launch. Two checks in particular can't be skipped: a patent freedom-to-operate (FTO) review and a trademark clearance search. Some primary sources (unrealengine.com, Justia patents/trademarks, uspto.report, the Ninth Circuit opinion on Justia) returned HTTP 403 to automated fetching during this session. Where that happened, findings come from secondary sources and are flagged.

---

## 1. Copyright vs game mechanics in US law (idea/expression, §102(b), clone cases, "look and feel")

### Takeaway
US copyright doesn't protect rules, systems or methods of play. So shot-timing gameplay, right-stick dribbling, the badge/attribute progression logic and the career-mode structure can all be copied as ideas. What copyright does protect is the specific expression: art, animation, UI/HUD visuals, audio, text, and the overall audiovisual "look." Tetris v. Xio (2012), and in 2026 Hungry Studio v. Oakever (Block Blast), show that cloning the mechanics *and* closely copying the visual and interface presentation loses. Swapping in "trivial" art changes doesn't cure it.

### Cited Findings
- **Statute:** 17 U.S.C. §102(b) says copyright never extends to "any idea, procedure, process, system, method of operation, concept, principle, or discovery, regardless of the form in which it is described, explained, illustrated, or embodied." — [17 U.S.C. §102 (Cornell LII)](https://www.law.cornell.edu/uscode/text/17/102)
- **Copyright Office position (as cited in Tetris):** "copyright does not protect the idea for a game, its name or title, or the method or methods for playing it." — [Wikipedia: Tetris Holding v. Xio](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.)
- **Data East USA v. Epyx, 862 F.2d 204 (9th Cir. 1988):** Karate Champ vs. World Karate Championship. The court found all 15 shared features unprotectable, mostly martial-arts moves. Some came from the sport itself (referee, scoring) and some from the technology of the time. After filtering, there was no substantial similarity, so Data East lost. — [Game Developer, "Clone Wars: the five most important cases"](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know)
- **Atari v. Amusement World, 547 F. Supp. 222 (D. Md. 1981):** Asteroids vs. Meteors. The court found 22 similarities but no substantial similarity. Elements needed for the genre (scènes à faire) and functional rules/controls were unprotectable. — [Game Developer](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know)
- **Capcom v. Data East (N.D. Cal. 1994):** Street Fighter II vs. Fighter's History. The preliminary injunction was denied even though the imitation was deliberate. Stock characters, public-domain fighting techniques and fireball-style moves were unprotectable, and the color and iconography differed. — [Game Developer](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know)
- **Tetris Holding v. Xio Interactive, 863 F. Supp. 2d 394 (D.N.J. May 30, 2012), Judge Freda Wolfson:**
  - Unprotected: falling blocks, rotating blocks to clear lines, and losing when blocks reach the top.
  - Protected expression that Xio copied: the 20×10 board, the display of random "garbage" blocks, the "shadow"/ghost piece showing where a block will land, the next-piece display, blocks changing color when they land, and the board filling up at game over.
  - The court found no purpose for the copying "other than to avoid the difficult task of developing its own take on a known idea." It said "if one has to squint to find distinctions only at a granular level, then the works are likely to be substantially similar."
  - Trade dress (the color and style of the pieces) was also held infringed. Tetris got summary judgment and a permanent injunction, and Xio didn't appeal.
  - Source: [Wikipedia: Tetris Holding v. Xio](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.). The court also held that trivial art changes don't avoid liability, per [Game Developer](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know).
- **Spry Fox v. Lolapps/6waves (W.D. Wash., No. 2:12-cv-00147-RAJ, Sept. 18, 2012):** Triple Town vs. Yeti Town. The infringement claim survived a motion to dismiss. The court compared the "total concept and feel," looked at similarities rather than differences, and treated the reskin (Arctic setting, yeti) as irrelevant. 6waves then settled and transferred Yeti Town to Spry Fox. — [Game Developer](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know)
- **Substantial similarity is judged after filtering out unprotectable elements** (*Cavalier v. Random House*, 9th Cir. 2002), and adding features or improvements doesn't defeat infringement. — [Game Developer](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know)
- **Newer case (2026): Hungry Studio/Aretis (Block Blast) v. Oakever Games (QBlock).** A California federal judge, Araceli Martinez-Olguin, ruled for Hungry Studio on April 15, 2026. The complaint alleged "essentially the same artwork and design interface" and copied audio effects. It was framed around expression (art, interface, audio), not rules. I couldn't confirm whether this is a final judgment or under appeal. — [MobileGamer.biz](https://mobilegamer.biz/vita-mahjong-amaze-go-and-meowdoku-maker-oakever-games-fights-cloning-accusations/); framing per [Anahata Interactive blog](https://anahatainteractive.com/blog/mechanics-are-free-art-isn-t-what-the-block-blast-cloning-case-means-for-puzzle-studios)
- **Other 2025–2026 disputes (context, not merits rulings on mechanics):**
  - Avia Games v. Oakever, filed December 2025, alleges copied ads and is ongoing. — [MobileGamer.biz](https://mobilegamer.biz/vita-mahjong-amaze-go-and-meowdoku-maker-oakever-games-fights-cloning-accusations/)
  - Aristocrat v. Light & Wonder settled in January 2026 for a reported $127.5M, with acknowledgement that "certain Aristocrat math information was used." This was a trade-secret/settlement matter, not a ruling that mechanics are protected. — [iGamingNews](https://www.igamingnews.biz/slot-game-mechanics-ip-cloning/) (secondary; verify)
  - A Korean first-instance court rejected copyright infringement in a 111% clone case but found "misappropriation of achievements" under unfair-competition law. — [Inven Global](https://www.invenglobal.com/articles/28912/imitation-disputes-shift-from-like-games-to-ai-cloning)
- **No US court has ruled on the 2026 wave of "AI cloning."** One search-result summary described a September 2026 Ninth Circuit game-clone decision, but its details were garbled and I couldn't verify it. Don't rely on it. — [Inven Global](https://www.invenglobal.com/articles/28912/imitation-disputes-shift-from-like-games-to-ai-cloning)

### Inferences
- **Safe to copy as ideas/systems (§102(b), Data East):**
  - The rules of basketball, court dimensions, shot clock, fouls, and the stats categories and ratings model. These come from the sport itself, so they're scènes à faire like the referee and scoring in Data East.
  - Timing-based shooting where release timing affects make percentage.
  - Right-stick dribble and shot controls.
  - An attribute and "badge"-style perk system.
  - A create-a-player-to-pro career loop, a social hub, and a virtual currency economy.
  - The tuning philosophy, e.g. green-window sizes and latency compensation. The numbers are facts or ideas, but get them by observation and playtesting, not decompiling (see the lawyer note).
- **Risky to copy (expression and trade dress, Tetris/Block Blast):**
  - The exact shot-meter graphic: shape, placement above the player, colors, fill animation and "green release" flash.
  - The HUD layout and score-bug design, menu and UI layouts and iconography.
  - Specific animation sequences or signature-move animations.
  - Camera presentation packages, audio stings and commentary.
  - Branding colors and the overall menu flow look.
  - Tetris treated UI display elements (ghost piece, next-piece preview) as protectable expression. So "it's just a HUD" isn't a safe assumption. Design your own visual vocabulary for each functional element.
- **Evidence of intent matters.** Tetris weighed the lack of any purpose "other than to avoid … developing its own take." Internal docs, marketing, store copy or code comments saying "2K20 clone," or reusing 2K terminology, would help a plaintiff. Marketing as a "spiritual successor" by naming 2K is a trademark and evidence risk (see §3).
- **Lawyer note:** Getting tuning data or animations by decompiling, datamining or ripping assets from NBA 2K20 would likely breach the 2K EULA, could raise DMCA §1201 anti-circumvention issues, and copying the extracted assets is plain infringement. Do clean-room observation only. This note is my inference; I didn't fetch the 2K EULA text this session.
- **EU/UK note (background knowledge, not re-verified this session):** EU and UK law reach the same basic idea/expression result. The CJEU in *SAS Institute v. World Programming* (C-406/10, 2012) held that software functionality and programming languages aren't protected by copyright. The UK has no general "look and feel" protection beyond copyright in specific artistic works plus passing off. EU national unfair-competition laws, e.g. German "slavish imitation" doctrine, can sometimes reach close imitations that copyright doesn't. Confirm with EU counsel if launching there.

### Gaps
- I couldn't retrieve the full Block Blast opinion or docket to confirm the holding scope or posture.
- I found no US appellate decision from 2024–2026 that squarely re-addresses game "look and feel." Tetris (a district court, unappealed) and Spry Fox (a motion-to-dismiss stage) remain the main reference points.
- There is no case on cloning a *sports simulation*. Data East (a sport-derived game) is the closest analogue.

---

## 2. Patents: Take-Two / 2K / Visual Concepts, and EA sports gameplay patents

### Takeaway
I found **no granted US patent assigned to Take-Two, 2K or Visual Concepts that claims basketball-specific mechanics**: shot meters, Pro Stick-style dribbling, badges, or MyPLAYER creation. Take-Two's portfolio is small (about 47 patents worldwide, 39 US) and mostly covers networking, online infrastructure, animation and mocap pipelines. The canonical "timing gauge with success zone and cursor" basketball shot-meter patent belongs to **Konami (US 6,500,065)** and **expired February 16, 2020**. Two active Take-Two patents deserve an FTO look if you build similar pipelines: the data-driven locomotion architecture and the ML hand-mocap method. EA's sports patents I located are either old (expired or near expiry) or not basketball-specific. A professional FTO search is still essential, because third-party and NPE patents are the more realistic risk (see the IBM v. Take-Two and Acceleration Bay litigation).

### Cited Findings
**Patent term baseline:** A US utility patent generally lasts 20 years from its earliest non-provisional US filing date, subject to term adjustment. — [35 U.S.C. §154 (Cornell LII)](https://www.law.cornell.edu/uscode/text/35/154)

**Take-Two portfolio overview:** About 47 patents globally in 26 families. Of these, 39 are granted and active, 39 are US, 3 UK and 1 European. The most-cited include:
- US8684819B2, US8142268B2 and US8678894B2 ("Simulating a particular user in an interactive computer system")
- US9814967B1 (time-flow adjustment in multiplayer)
- US9805067B1 (multiplayer network gaming)
- US9684975B2 (filtering visual objects)
- US8847958B2 (multi-resolution dynamic ambient occlusion)
- US7884275B2 (music creator, client-server)
- GB3008008S ("Games controller" design)

None was described as sports- or basketball-specific. The page is dated March 10, 2025, and the counts are internally inconsistent in places. — [GreyB Insights: Take-Two patents](https://insights.greyb.com/take-two-interactive-patents/)

**Relevant Take-Two and third-party patents:**

| Patent | Title / owner | Key dates | Plain-language claim summary | Relevance to a 2K20-like game |
|---|---|---|---|---|
| **US 6,500,065 B1** | "Image displaying method… for basketball based game with variable shot success feature" — **Konami** | Priority Feb 16, 1999; filed Feb 16, 2000; granted Dec 31, 2002; **Expired (Feb 16, 2020)** | An on-screen gauge with a shot-success zone and a moving cursor. The player's button press stops the cursor, and the shot succeeds if the cursor stops inside the zone. | This is the core "shot meter" timing concept, and it is now in the public domain as a patent matter. The meter's *graphics* remain copyright-relevant. — [Google Patents US6500065](https://patents.google.com/patent/US6500065); [Patent Arcade](https://www.patentarcade.com/2014/06/us-patent-no-6500065-image-displaying.html) |
| **US 11,620,781 B1** | "System and method for virtual character locomotion" — **Take-Two Interactive Software** | Priority Oct 25, 2019; filed Oct 23, 2020; granted Apr 4, 2023; est. expiry Dec 9, 2040 (Google estimate); Active | Claim 1 covers a locomotion system with a rendering engine and core game logic, plus three layers of data-driven blocks. Motion animation blocks are individual movements described by attributes. Motion type blocks group motions of a style. Archetype blocks group motion types into a character's full set. A "blackboard" driven by game logic supplies selection criteria, and the blocks operate independently of the core game logic. | **Medium.** Relevant if you build a near-identical archetype → motion-type → motion-block architecture with a blackboard. Needs an FTO review of the claim language against your animation system. — [Google Patents US11620781B1](https://patents.google.com/patent/US11620781B1/en) |
| **US 11,951,384 B2** (pub. US20220134218A1) | "System and method for virtual character animation using motion capture" — **Take-Two** | Priority Nov 2, 2020; filed Nov 2, 2021; granted Apr 9, 2024; est. expiry Oct 5, 2042; Active | An ML model (CNN/dense networks) predicts hand and finger poses from sparse optical markers plus glove sensors, trained on high-quality optical ground truth. | **Low** unless you build your own hybrid optical+glove finger-capture ML pipeline. — [Google Patents US20220134218A1](https://patents.google.com/patent/US20220134218A1/en) |
| **US 10,471,357** (family incl. US8142268B2, US8684819B2, US8678894B2) | "Systems and methods for simulating a particular user in an interactive computer system" — **Take-Two** | Priority Apr 13, 2005; '357 issued Nov 12, 2019 | Learns how a specific user plays and simulates that user, e.g. AI "ghost" or "play as your friend" opponents. | **Low–medium** if you build "AI that mimics a specific player's tendencies." Given the 2005 priority, family members are likely expired or near expiry, but verify each member's term. — [Patent Arcade](http://patentarcade.com/tag/take-two-interactive-software-inc); [GreyB](https://insights.greyb.com/take-two-interactive-patents/) |
| **US 9,839,838** | "System and method for online community management" — **Take-Two** | Priority May 14, 2013; issued Dec 12, 2017 | Online community management, tagged for cheating in multiplayer. | Low; review if you build similar anti-cheat or community-moderation flows. — [Patent Arcade](http://patentarcade.com/tag/take-two-interactive-software-inc) |
| **US 11,192,032 B2** | "Session management in a multiplayer network gaming environment" — **Take-Two** | Dates not retrieved | Multiplayer session management. | Review if you ship online "park"/hub matchmaking. — [GreyB](https://insights.greyb.com/take-two-interactive-patents/) |
| **US 12,029,985 B2** | Changing the virtual game world based on a player's real-world location — **Take-Two** | Granted (date not retrieved) | Changes game state when a player is detected at a physical location. | Low for a basketball sim. — [Verdict](https://www.verdict.co.uk/take-two-interactive-software-gets-grant-for-changing-virtual-game-worlds-based-on-players-real-world-locations/) |
| Take-Two "sweat"/fluid animation filing | Take-Two (reported Jan 2021; number not found) | Filing reported Jan 2021; grant status unconfirmed | One shared, repeating animation drives sweat that builds over a match across many characters. Press said it was aimed at sports titles. | **Check before shipping a similar sweat-buildup shader system.** — [GameRant](https://gamerant.com/take-two-interactive-patent-fluid-realism-games/); [COGconnected](https://cogconnected.com/2021/01/take-two-patent-realism/) |
| **US 12,343,632 B2** | "Simulating realistic ball behaviour in interactive videogames" — **Electronic Arts** | Filed Mar 31, 2023; granted Jul 1, 2025; est. expiry Mar 6, 2044; Active | Estimates how likely a *rolling* ball is to make small "dribble" bounces based on terrain slope. It then tilts the surface normal by an angle chosen from a speed-dependent range and computes the next position. The example is golf. | Not basketball dribbling, but note it if you simulate a loose ball rolling on uneven surfaces. — [Google Patents US12343632](https://patents.google.com/patent/US12343632) |
| **US 6,923,717 B2** | "Adrenaline feature for sports video games" — **EA** | Early-2000s patent; exact dates not retrieved | An analog (pressure) button sets play intensity. The example uses it to pick the type of dunk, block, dribble, steal or shot. | Likely expired given its vintage (verify). — [Google Patents US6923717](https://patents.google.com/patent/US6923717) |
| **US 7,109,994** | "Sequencing input control stick" — **EA** | Issued Sept 19, 2006 | Stick-type controller input sequencing for games. | An early "skill stick" style patent. With a 2006 issue date, the 20-year term from filing has very likely run by Dec 2026 (verify). — [Justia](https://patents.justia.com/patent/7109994) |
| **US 2005/0003877 A1 / WO 2004/102331** | "Systems and methods for playmaker control" — **EA** | Published 2004–2005; grant status not verified | Uses the analog stick to control a secondary teammate (e.g. steering a receiver) while the primary player is controlled separately. | Relevant to "call/steer an off-ball teammate" controls. If it was granted, a 2004 filing would have expired around 2024 (verify). — [Google Patents US20050003877A1](https://patents.google.com/patent/US20050003877A1/en) |

**Third-party and NPE litigation landscape:**
- IBM sued Take-Two in D. Del. (filed Sept 30, 2024) on US 7,072,849, 7,356,704 and 8,458,209. — [Justia Dockets](https://dockets.justia.com/docket/delaware/dedce/1:2024cv01087/86969)
- An appeals court affirmed that NBA 2K15/2K16 don't infringe two Acceleration Bay networking patents. — [Bloomberg Law](https://news.bloomberglaw.com/ip-law/take-two-wins-appeal-in-patent-fight-over-gaming-networks)
- Take-Two has also been a defendant in NPE cases, e.g. Babbage Holdings (E.D. Tex. 2:13-cv-00764). — [Stanford NPE Litigation DB](https://npe.law.stanford.edu/party/take-two-interactive-software-inc)

**Game-mechanic patents are real but challengeable (2025–2026):** The USPTO Director ordered sua sponte reexamination of Nintendo's US 12,403,397 (summoning/battling characters) on Nov 3, 2025, citing prior art including a 2002 Konami filing. The examiner then rejected all 26 claims in a *non-final* action, and Nintendo can respond. — [Engadget](https://www.engadget.com/gaming/nintendo/nintendos-patent-on-summoning-fighting-npcs-is-being-reexamined-180949135.html); [PC Gamer](https://www.pcgamer.com/gaming-industry/us-patent-office-revokes-nintendos-controversial-pokemon-battling-patent-in-nonfinal-decision/?type=Games)

**Claimed "Visual Concepts patented bokeh and motion blur":** This appears only in a Medium review. I found no patent record behind it, so treat it as unverified. — [Medium NBA 2K25 review](https://medium.com/dreamsportsjournal/nba-2k25-review-a-billion-dollar-design-58c58fc48538)

### Inferences
- The specific mechanics that make 2K20 "feel" like 2K20 appear free of Take-Two/2K patents in the US, based on the patents I could find: timing-meter shooting, right-stick Pro Stick dribbling and shooting, the badge system, and the MyPLAYER builder. The oldest relevant shot-meter patent (Konami) is expired.
- Patent risk is concentrated elsewhere:
  - (a) Implementation-level animation and locomotion architecture (Take-Two '781).
  - (b) Online infrastructure, where many companies and NPEs hold patents.
  - (c) Unknown third-party patents.

  Using UE5's built-in animation systems (e.g. Motion Matching/Chooser) is a different architecture from what '781 describes on its face. But that's not a legal guarantee, and Epic's EULA doesn't indemnify you against third-party patents. **Lawyer: do a formal FTO before launch.**
- Since 2K is the NBA licensee and doesn't appear to have asserted gameplay patents against others, the practical patent risk from 2K is lower than the copyright, trade-dress and trademark risks.

### Gaps
- Direct assignee searches on Google Patents, Justia and USPTO couldn't be run. The Google Patents query endpoint was blocked by this session's permission policy, and Justia returned 403. **The list above may be incomplete**, especially for:
  - patents assigned to "2K Games, Inc.", "2K Sports, Inc." or "Visual Concepts Entertainment"
  - pending applications (18-month publication lag)
  - continuations filed in 2025–2026
- Visual Concepts as a separate assignee: none found, but not exhaustively searched.
- Exact filing and expiry dates for the EA patents (6,923,717; 7,109,994; playmaker) and for Take-Two's 11,192,032, 12,029,985 and the sweat patent weren't retrieved.
- I couldn't identify the assignee of US 2006/0252538 A1 ("Analog stick input replacement for lengthy button push sequences") or confirm whether it was granted. — [Google Patents](https://patents.google.com/patent/US20060252538A1/en)
- I didn't search Sony, Konami or other basketball-game patent holders beyond Konami's expired shot-meter patent.

---

## 3. Trademarks and names ("NBA", teams, "2K", MyCAREER, MyPLAYER, Pro Stick, Neighborhood, VC)

### Takeaway
"NBA", "National Basketball Association", all 30 team names and logos, and court and jersey designs are NBA Properties, Inc. and team trademarks and copyrighted designs, so avoid them entirely. "2K", "2K Sports", "2K Games", "2K Play" and "T2" are registered Take-Two marks. I couldn't confirm USPTO registrations for MyCAREER, MyPLAYER, MyTEAM, Pro Stick, Neighborhood or "VC". But these are used as source-identifying feature brands on 2K's own sites and are protectable as unregistered marks, and reusing them is also evidence of intent to copy. Rename every system.

### Cited Findings
- The NBA 2K legal notice says "the NBA and individual NBA member team identifications reproduced on this product are trademarks and copyrighted designs, owned by NBA Properties, Inc. and the teams." — as quoted in search results summarizing [nba.2k.com](https://nba.2k.com/2k25/) / [2k.com NBA 2K](https://2k.com/games/nba2k/)
- 2K pages state that "2K, T2, and related logos, are all trademarks and/or registered trademarks of Take-Two Interactive Software, Inc." — [2k.com NBA 2K](https://2k.com/games/nba2k/)
- **2K GAMES** is registered to Take-Two (Reg. No. 3,670,959). — [Trademarkia](https://www.trademarkia.com/2k-games-78557233)
- **2KSPORTS** (Serial 78979573) is listed as "LIVE … REGISTERED AND RENEWED." — [TrademarkElite](https://www.trademarkelite.com/trademark/trademark-detail/78979573/2KSPORTS)
- Other "2K" filings by Take-Two include Serial 78976385, 78626687 and 85950853, plus **2K PLAY** (77977055, 77255259). — [TrademarkDir 2K 78976385](https://trademarkdir.com/trademark/2k-78976385); [Markinton 2K 85950853](https://markinton.com/trademark/2k-85950853); [Docket Alarm 2K PLAY 77977055](https://www.docketalarm.com/trademarks/77977055/2K_PLAY/)
- **T2 / T2 TAKE TWO INTERACTIVE** is registered and renewed (Reg. 3147137, Serial 76588919). — [Justia Trademarks](https://trademarks.justia.com/765/88/t2-take-two-76588919.html)
- 2K uses **MyCAREER**, **MyTEAM** and **MyPLAYER** as named game modes and features on official pages. — [NBA 2K27 MyCAREER page](https://nba.2k.com/2k27/features/mycareer/); [NBA 2K27 MyPLAYER Builder](https://nba.2k.com/2k27/features/myplayer-builder/)
- A New York court opinion describes MyCAREER as an NBA 2K18 "story mode" where the user takes "their self-created avatar through the process of becoming a National Basketball Association player." — [Champion v. Take Two, 64 Misc.3d 530 (N.Y. Sup. Ct. 2019) (vLex)](https://case-law.vlex.com/vid/champion-v-take-two-885744677)
- Take-Two actively polices marks: it has filed TTAB oppositions, e.g. Opposition No. 91297347. I didn't confirm what mark it covers. — [TTABVUE 91297347](https://ttabvue.uspto.gov/ttabvue/ttabvue-91297347-OPP-1.pdf)
- **Jack Daniel's v. VIP Products (U.S. 2023), 9-0:** "when an alleged infringer uses a trademark as a designation of source for the infringer's own goods, the Rogers test does not apply." Parody doesn't by itself earn Rogers protection. — [Jack Daniel's v. VIP (Cornell LII)](https://www.law.cornell.edu/supremecourt/text/22-148); [Bloomberg Law](https://news.bloomberglaw.com/daily-labor-report/jack-daniels-high-court-win-leaves-trademark-rogers-test-hazy)

### Inferences
- **Avoid entirely:**
  - NBA, team names and nicknames, city + nickname combinations, logos, court designs, jersey templates and the NBA logo silhouette.
  - "2K" in any form, including titles like "Hoops 2K-something" or "B-Ball 2K."
  - MyCAREER, MyPLAYER, MyTEAM, MyGM, MyLEAGUE, MyCOURT.
  - Pro Stick, The Neighborhood/The City, Park/Rec as branded modes, and "VC."
  - 2K's badge names if distinctive, and the "Takeover" branding.
  - "Spiritual successor to NBA 2K" in store copy. Comparative-advertising and nominative-fair-use questions are a lawyer call, but the safest course is not naming 2K at all.
- **Generally safe generic terms** (descriptive or generic in basketball and gaming, but run a clearance search on any you brand as a product name):
  - career mode, create-a-player, player builder, attributes, ratings, archetypes, perks or abilities
  - pick-and-roll, isolation, post-up, fadeaway, step-back, crossover, alley-oop
  - shot timing, release window, shot meter (generic description), stamina
  - season, franchise, league, draft, free agency, hub, playground, pickup games
  - virtual currency (generic noun, but don't abbreviate it "VC" with 2K-like presentation)
- Post-Jack Daniel's, any use of a third-party mark as a *source identifier* gets no Rogers protection: a mode name, a purchasable item name, or anything in the game title. That makes borrowed brand terms more dangerous for in-game store items.
- **Lawyer:** run a full clearance (USPTO plus common-law and app-store search) on your game title, league name, team names and mode names before announcing.

### Gaps
- I couldn't confirm USPTO registration status for MyCAREER, MyPLAYER, MyTEAM, Pro Stick, Neighborhood, "The City" or "VC". USPTO TSDR, Justia owner pages and uspto.report returned 403 or no matches. Treat them as protectable common-law marks regardless.
- No NBA Properties registration numbers were pulled. The marks' existence is well established from the 2K notice, but the specific registrations weren't retrieved.

---

## 4. Rights of publicity and likeness (real players, tattoos, number + position combos, NBPA licensing)

### Takeaway
Don't use real players' names, faces, bodies, signature animations, tattoos, or identifying combinations of team, number, position, era and physical stats. EA was held liable for unnamed but identifiable retired NFL players in Madden (Davis v. EA, 9th Cir. 2015). 2K itself pays the NBA and the players' union for these rights. Tattoo law is split: Solid Oak (S.D.N.Y. 2020) favored 2K, but Alexander (S.D. Ill. 2022/2024) found infringement. That case specifically pointed to letting users apply a real tattoo to custom avatars, which matters directly for a player-creator.

### Cited Findings
- **Davis v. Electronic Arts, 775 F.3d 1172 (9th Cir. 2015):** Former NFL players sued under Cal. Civ. Code §3344 and common law. The court affirmed denial of EA's anti-SLAPP motion.
  - The use wasn't "incidental" because it was central to EA's commercial purpose. "Accurate depictions of the players on the field are central to the creation of an accurate virtual simulation."
  - Transformative-use and public-interest defenses failed, and Rogers v. Grimaldi doesn't apply to right-of-publicity claims.
  - EA's cert petition was No. 15-424.
  - Sources: [Justia (9th Cir. opinion)](https://law.justia.com/cases/federal/appellate-courts/ca9/12-15737/12-15737-2015-01-06.html); [Loeb & Loeb](https://www.loeb.com/en/insights/publications/2015/01/davis-v-electronic-arts-inc); [NYU JIPEL](https://jipel.law.nyu.edu/davis-v-electronic-arts-inc/); [SCOTUSblog cert petition](https://www.scotusblog.com/wp-content/uploads/2015/11/EA-v.-Davis-Cert-Petition-w-Appendix.pdf)
- The district court's analysis turned on whether players were "readily identifiable." — [Justia docket filing](https://cases.justia.com/federal/district-courts/california/candce/3:2010cv03328/230203/386/0.pdf)
- **Who controls player rights:**
  - The NBPA's commercial arm **PLYRS UNTD** (which replaced Think450) manages collective name, image and likeness rights for 500+ NBA players. — [Sportcal](https://www.sportcal.com/news/nbpa-revamps-commercial-arm-with-plyrs-untd-launch/); [NBPA](https://nbpa.com/news/plyrs-untd-nbpa-launches-new-commercial-brand-to-amplify-collective-player-influence)
  - Team marks stay with the league, and game deals "require companies to pay the league still because they will want to use the NBA marks and names." — [Sports Business Daily (2017)](https://www.sportsbusinessdaily.com/Daily/Issues/2017/02/16/Marketing-and-Sponsorship/NBPA.aspx)
  - Take-Two reportedly agreed to pay up to $1.1B over seven years for NBA/NBPA rights (2020 reports). — [Sports Illustrated](https://www.si.com/nba/2020/04/06/nba-2k-ruling-tattoo-artists); [Bleacher Report](https://bleacherreport.com/articles/2815972-nba-nbpa-reportedly-agree-to-11-billion-licensing-agreement-for-nba-2k-series); [NBA PR (extension)](https://pr.nba.com/nba-nbpa-2k-partnership)
- **Solid Oak Sketches v. 2K Games (S.D.N.Y. Mar. 26, 2020, Judge Laura Taylor Swain):** Summary judgment for 2K/Take-Two over five tattoos on LeBron James, Eric Bledsoe and Kenyon Martin in three NBA 2K editions. The use was held de minimis and fair use (transformative: a different purpose from the tattoos' original one), and the tattoos appeared on a small fraction of player models. — [Loeb & Loeb](https://www.loeb.com/en/insights/publications/2020/04/solid-oak-sketches-v-2k-games); [ABA Judges' Journal (2024)](https://www.americanbar.org/groups/judicial/resources/judges-journal/2024-fall/does-inclusion-athlete-tattoos-video-games-constitute-copyright-infringement); [Copyright Office fair-use summary](https://www.copyright.gov/fair-use/summaries/solid-oak-sketches-2k-games-sdny2020.pdf)
- **Alexander v. Take-Two (S.D. Ill., No. 18-CV-966; JMOL denied Sept. 25, 2024, 2024 WL 4286349):** Randy Orton's tattoos in WWE 2K16–2K18. A jury found for the tattoo artist, and the court refused to overturn the verdict on fair use.
  - **Factor 1:** The use went beyond depicting Orton, because the "Create-a-Superstar" tool let users put the tattoos on their own custom avatars. So a "reasonable jury could have found that this factor favored Alexander."
  - **Factors 2 and 3:** These also favored Alexander. The court noted Take-Two had *altered other wrestlers' tattoos to avoid infringement*, undercutting its necessity argument.
  - **Factor 4:** Market harm favored Take-Two, since no market for licensing tattoos exists.
  - Sources: [U.S. Copyright Office Fair Use Index summary](https://www.copyright.gov/fair-use/summaries/Alexander-v-Take-Two-Interactive-Software-Inc-No-18-CV-966-S-D-Ill-Sept-25-2024.pdf); background in [Villanova Sports Law blog (2025)](https://www.villanova.edu/villanova/law/academics/sportslaw/commentary/mslj_blog/2025/Copyright_Smackdown.html); [Eric Goldman blog](https://blog.ericgoldman.org/?p=21774); [VGC](https://www.videogameschronicle.com/news/tattoo-artist-successfully-sues-2k-for-replicating-their-designs-on-a-wwe-2k-wrestler)
- A Harvard TagTeam/Goldman headline describes the outcome as "Tattoo Artist Wins Copyright Claim, But Gets Zero Damages." — [TagTeam](https://tagteam.harvard.edu/hub_feeds/3626/feed_items/12510564/content)

### Inferences
- **Fictional players must not be identifiable.** Davis shows that leaving out names isn't enough when other cues point to a real person. Avoid recognizable combinations such as:
  - the same jersey number + position + body type + skin tone + hairstyle + signature move or celebration
  - stats that track a real player, or era and team analogues
  - Example: a "6'9" small forward, #23, headband, chase-down blocks, from Akron/Ohio."
- **Avoid real-player cues in assets and tools.** Don't let AI or 3D tools generate faces from photos of real players. Don't ship "signature" jump shots or animation packages named after or mocapped to mimic real players' styles (e.g. "Curry release"). Also screen user-generated content in a create-a-player system for real names and faces; you may need moderation and ToS terms.
- **No real tattoo designs.** Alexander makes a create-a-player tattoo library built from real-world tattoo designs risky even without any real athlete. Commission or create original tattoo art with written assignment.
- Right-of-publicity law is state-by-state (e.g. California §3344, New York Civ. Rights Law §§50–51) and can last after death in some states. **Lawyer** review is needed if any historical or "legend" analogues are planned.
- **EU/UK note (background, not re-verified this session):** There is no unified EU publicity right. Protection comes through national personality, image and data-protection law; e.g. GDPR may apply to biometric face data used to make a likeness. The UK relies on passing off and false endorsement (*Irvine v. Talksport*; *Fenty v. Arcadia*). The practical advice is the same: no real-person likenesses.

### Gaps
- The exact attributes EA used for the unnamed historic-team avatars weren't retrieved from the opinion text. The 9th Cir. Justia page returned 403. They're commonly reported as position, years, height, weight, skin tone and relative skill. Verify in 775 F.3d 1172 before quoting.
- The Alexander jury's damages figure wasn't confirmed this session. It's commonly reported as small actual damages and no profits award.
- I found no case directly on "fictional player resembling a real NBA player" in a basketball game.

---

## 5. Arenas and venues, sneaker/apparel brands, and in-game music

### Takeaway
- **Arenas:** Use fictional arenas. Building exteriors visible from public places are carved out of architectural-work copyright, but arena *names* (naming rights), interior branding, court art and signage are trademark and copyright landmines.
- **Shoes and apparel:** Don't model real branded products (Nike, Jordan Jumpman, Adidas three-stripes, etc.). AM General v. Activision (2020) allowed realistic Humvees, but Jack Daniel's (2023) removed Rogers protection where a mark acts as a source identifier, e.g. a purchasable in-game shoe. That case also didn't involve microtransactions of branded goods.
- **Music:** Each licensed track needs both a sync license (composition) and a master-use license (recording), and streaming coverage needs separate attention. Commissioned original music under a written buyout or assignment is the clean path.

### Cited Findings
- 17 U.S.C. §120(a): The copyright in a constructed architectural work "does not include the right to prevent the making, distributing, or public display of pictures, paintings, photographs, or other pictorial representations of the work, if the building in which the work is embodied is located in or ordinarily visible from a public place." — [17 U.S.C. §120 (Cornell LII)](https://www.law.cornell.edu/uscode/text/17/120)
- **AM General v. Activision (S.D.N.Y. Apr. 1, 2020):** Summary judgment for Activision on all claims. AM General didn't show that Call of Duty "explicitly mislead[s]" consumers about endorsement, and Activision had a First Amendment right to depict Humvees for realism. — [AIPLA](https://www.aipla.org/detail/news/2020/04/08/activision-beats-humvee-trademark-claims-over-call-of-duty); [NYU JIPEL](https://jipel.law.nyu.edu/activision-humvee-trademark-suit/); [Game Developer](https://gamedeveloper.com/business/activision-scores-first-amendment-victory-in-humvee-trademark-lawsuit)
- **Jack Daniel's v. VIP (2023):** Rogers doesn't apply when the mark is used as a designation of source for the defendant's goods. Commentators flag trade dress as "the next battleground." — [Cornell LII](https://www.law.cornell.edu/supremecourt/text/22-148); [Bloomberg Law](https://news.bloomberglaw.com/daily-labor-report/jack-daniels-high-court-win-leaves-trademark-rogers-test-hazy)
- **Music licensing:**
  - A pre-existing song needs a sync license (composition, from the publisher) and a master-use license (recording, usually from the label). "Miss either and you're infringing."
  - Royalty-free library licenses usually bundle both, but "royalty-free" doesn't mean all rights.
  - Game licenses may not cover streaming, so streamers can get muted or Content-ID claimed.
  - Major commercial tracks are hard for indies to obtain.
  - Sources: [Foxi Music guide (2026)](https://www.foximusic.com/blog/music-licensing-for-video-games-guide/); [Epidemic Sound](https://www.epidemicsound.com/blog/music-licensing-for-video-games/); [Carlton Fields](https://www.carltonfields.com/insights/publications/getting-creative-video-games-sync-rights-wrongs)
- In Alexander, Take-Two altered other wrestlers' tattoo designs to avoid infringement. Even major licensees "de-brand" third-party art they haven't cleared. — [Copyright Office Fair Use summary](https://www.copyright.gov/fair-use/summaries/Alexander-v-Take-Two-Interactive-Software-Inc-No-18-CV-966-S-D-Ill-Sept-25-2024.pdf)

### Inferences
- **Arenas:**
  - Invent fictional arenas and sponsors.
  - Don't recreate a real arena's interior design, court floor art (team court designs are team IP) or naming-rights brands such as "[Brand] Center/Arena."
  - Generic real-world architecture styles are fine.
  - Streetball courts modeled on famous public courts (e.g. Rucker Park) raise name and trademark issues more than architectural copyright.
- **Shoes and apparel:**
  - Design fictional shoe and apparel brands with original logos.
  - Avoid recognizable silhouettes and trade dress: the Air Jordan 1 paneling, the Jumpman pose, three stripes, the Converse Chuck star patch. Distinctive shoe designs can be protected trade dress, and some have design patents.
  - Selling branded-looking cosmetics for virtual currency is the highest-risk version, because it's use as a source identifier of goods sold.
- **Music:**
  - Commission original tracks, or use a library whose license expressly covers commercial games plus streaming and creator content.
  - Get written work-for-hire or assignment terms from composers.
  - If licensing tracks, budget for both sync and master clearances, plus term, territory and platform scope.
  - Avoid "sound-alikes" of specific famous songs (risk of composition infringement).
- **Lawyer:** clear any real sponsor, brand or song; review composer agreements.

### Gaps
- I found no case specifically on sneaker trade dress in video games, or on arena-likeness claims in sports games.
- No source was retrieved this session on whether any NBA arena interior or court design has been asserted against a game outside NBA licensing.

---

## 6. Unreal Engine 5 EULA commercial terms (as of December 2026)

### Takeaway
For a game, the model is still royalties, not seats:
- **5% of gross revenue above the first US$1M lifetime gross per product.**
- **0% on Epic Games Store sales.**
- **3.5% on all platforms** if you qualify for "Launch Everywhere with Epic," meaning you release on EGS at or before launch elsewhere.

The new EULA effective **Dec 10, 2026 (UE 5.9)** left royalties unchanged. It raised the company revenue threshold for seat licenses (for non-game use) to **$10M**, exempted linear content from seats, and allowed public source forks. Two late-2026 updates also matter:
- Update 22 (Oct 30, 2026) added a $5M royalty exclusion for Oculus/Meta Store revenue and removed the coin-op arcade exclusion.
- Update 23 (Dec 10, 2026) moved the royalty terms into the main Agreement.

### Cited Findings
- **Standard royalty:** "all lifetime gross revenue above $1M that is directly attributable to the UE product, regardless of who collects it, will be subject to a 5% royalty." Epic Games Store sales are royalty-free (the Store's own 12% fee is separate). — Epic license page as summarized in search results: [unrealengine.com/license](https://www.unrealengine.com/license) (403 on direct fetch); [PC Gamer on the $1M threshold](https://pcgamer.com/unreal-engine-games-no-longer-owe-royalties-on-their-first-dollar1m-in-revenue)
- **Launch Everywhere with Epic:** Shipping an eligible UE title on EGS "before or at the same time as other stores on corresponding platforms" drops the rate to **3.5% for all platforms and stores**, applying to earnings above $1M. It was announced in 2025. — [TweakTown](https://www.tweaktown.com/news/100826/epic-offers-new-3-5-royalty-to-developers-if-they-launch-on-games-store/index.html)
- **UE 5.9 EULA, effective Dec 10, 2026:**
  - Royalties unchanged (5% after first $1M lifetime gross; 3.5% for Launch Everywhere).
  - Company revenue threshold for seat-free use raised to **$10M**. It's measured across the corporate group over the preceding 12 months and includes advances and funds raised; the previous line was $1M.
  - Linear content (rendered video and images) is seat-free at any company size.
  - Companies at or above the threshold still need seats for live broadcasts, digital twins and interactive experiences.
  - Engine source, including modified forks, may be shared publicly if the EULA is included, no extra restrictions are added, and forks are labeled.
  - Sources: [GamingOnLinux (Dec 2026)](https://www.gamingonlinux.com/2026/12/epic-games-get-more-generous-with-the-new-unreal-engine-5-9-eula/); [Gaming.net](https://www.gaming.net/unreal-engine-5-9-eula-opens-source-sharing-and-expands-seat-free-use/); [AI Game Dev blog](https://ai-game.dev/blog/unreal-engine-5-9-eula-changes)
- One analysis notes that Epic's announcement "does not say whether a game project at or above $10 million now needs seats in addition to royalties." Check the EULA's seat and royalty sections before budgeting. — [AI Game Dev blog](https://ai-game.dev/blog/unreal-engine-5-9-eula-changes)
- **EULA change log:**
  - **Update 22 (Oct 30, 2026):** Adds a royalty exclusion for up to **$5M** gross revenue from the Oculus Store and removes the royalty exclusion for coin-operated arcade games.
  - **Update 23 (Dec 10, 2026):** Implements language and structural changes to simplify the Agreement and moves royalty terms from the Royalty Addendum into the Agreement.
  - Source: [Unreal Engine EULA Change Log](https://www.unrealengine.com/en-US/eula-change-log/unreal) (summarized via search; direct fetch 403)
- Meta's docs: royalty-free for the first US$5,000,000 of revenue from sales in the Meta Horizon Store. — [Meta developer docs](https://developers.meta.com/horizon/documentation/unreal/unreal-oculus-license/)

### Inferences
- **Budget model for an indie basketball game:**
  - Revenue up to $1M lifetime gross per product: no royalty.
  - Above $1M: 5% of gross, not net, and "regardless of who collects it." Platform cuts don't reduce the base.
  - EGS revenue is excluded from royalties.
  - If you launch on EGS no later than Steam and consoles, the rate on non-EGS revenue drops to 3.5% (if eligible).
- **Royalty reporting is quarterly.** Read the royalty section now that it's in the main Agreement, including whether DLC, microtransactions and virtual currency count as gross revenue.
- **Seat fees** shouldn't apply to a game developer under the royalty model as historically structured. Confirm in the Dec 10, 2026 EULA text, given the ambiguity noted above.
- The UE EULA doesn't license any third-party IP. Fab/Marketplace content has its own license terms.
- **Lawyer or business affairs:** read the actual Dec 2026 EULA text, since direct access was blocked here.

### Gaps
- I couldn't fetch the primary Epic EULA, license page or FAQ (403), so exact current wording on gross-revenue definitions, reporting cadence and seat pricing for non-game use wasn't verified. The 2024 seat price of US$1,850/seat/year is from memory and not re-verified this session; it may have changed.
- I couldn't confirm the current eligibility rules for Launch Everywhere with Epic beyond simultaneous/earlier EGS release, e.g. platform-parity requirements or Epic account/Fortnite-related conditions.

---

## 7. Meshy commercial terms, copyrightability of AI-generated 3D assets, and platform AI disclosure

### Takeaway
- **Meshy terms:** Free-plan outputs are licensed **CC BY 4.0** (commercial use allowed *with attribution*). **All paid tiers** (Pro, Premium, Ultra, Studio, Enterprise) give a "Private" license with full commercial use and user ownership. Assets made while paid keep paid rights after a downgrade.
- **Copyright:** Meshy's contractual "ownership" can't create copyright the law doesn't recognize. Under the US Copyright Office's Part 2 report (Jan 29, 2025) and Thaler v. Perlmutter (D.C. Cir. 2025; cert denied Mar 2, 2026), purely prompt-generated output isn't copyrightable. Human modification, selection and arrangement can be.
- **Steam:** You must disclose pre-generated AI content players see (Meshy-made models count). Behind-the-scenes efficiency tools have been exempt since January 2026.

### Cited Findings
- **Meshy plan licensing:**

  | Tier | License | Commercial use | Ownership | Credits |
  |---|---|---|---|---|
  | Free | CC BY 4.0 | Allowed with attribution | User owns | 100/month |
  | Pro, Premium, Ultra (individual) | "Private" | Full commercial use | User owns | Not stated in docs |
  | Studio, Enterprise (team) | "Private" | Full commercial use | User owns | Enterprise: custom volume |

  Monthly credits reset at 00:00 UTC on the 1st, and purchased or permanent credits don't expire. — [Meshy Docs: Pricing and credits](https://docs.meshy.ai/webapp/pricing)
- **Attribution and resale:** Free users can sell models elsewhere with credit, e.g. "Model created with Meshy – CC BY 4.0 License." Paid customers own their assets "provided they didn't use materials that infringe others' copyrights." Models generated while on a paid plan keep those rights after downgrade, but new generations after a downgrade fall under CC BY 4.0. — [Meshy Help: commercial use](https://intercom.help/meshy/en/articles/16102098-can-i-use-meshy-assets-commercially); [Meshy Help: free plan](https://intercom.help/meshy/en/articles/15696428-what-is-included-on-the-free-plan); [Meshy Help: commercial projects](https://help.meshy.ai/en/articles/9992001-can-i-use-my-generated-assets-for-commercial-projects)
- The Meshy Terms of Service excerpt found was last updated **March 7, 2026**. — [Meshy Terms of Use](https://www.meshy.ai/cs/terms-of-use); pricing page: [meshy.ai/pricing](https://meshy.ai/pricing)
- **USCO Part 2 (Jan 29, 2025):**
  - "Purely AI-generated material" created by entering prompts isn't copyrightable under existing law.
  - Human selection and arrangement of AI material, or human modifications, can be protected.
  - Where AI merely assists an author, copyrightability is unchanged.
  - The Office doesn't recommend new legislation.
  - Sources: [U.S. Copyright Office NewsNet 1060](https://www.copyright.gov/newsnet/2025/1060.html); [DLA Piper](https://www.dlapiper.com/en/insights/publications/2025/03/copyrightability-of-genai-outputs-in-the-us-key-developments); [Sidley](https://www.sidley.com/en/insights/newsupdates/2025/02/us-copyright-office-issues-report-on-artificial-intelligence-and-copyrightability)
- **Thaler v. Perlmutter:** The D.C. Cir. affirmed refusal to register an AI-generated image on Mar 18, 2025 (130 F.4th 1039). The Supreme Court **denied certiorari Mar 2, 2026** (No. 25-449).
  - The ruling requires a human author but doesn't bar works made *with* AI assistance.
  - It didn't decide how much human input is enough. *Allen v. Perlmutter* (D. Colo.) is pending on that question.
  - Sources: [Mayer Brown (Mar 11, 2026)](https://www.mayerbrown.com/en/insights/publications/2026/03/supreme-court-denies-review-in-ai-authorship-case); [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/03/the-final-word-supreme-court-refuses-to-hear-case-on-ai-authorship); [Reed Smith](https://www.reedsmith.com/our-insights/blogs/viewpoints/102mlpl/supreme-court-denies-certiorari-in-thaler-v-perlmutter-human-only-rule-for-ai/); [SCOTUSblog case file](https://www.scotusblog.com/cases/case-files/thaler-v-perlmutter)
- **Steam (revised January 2026):**
  - The disclosure form now covers AI-generated content players consume, in two categories:
    - "Pre-generated": assets such as textures, voiceovers or story text, flagged on the store page.
    - "Live-generated": developers must describe guardrails against illegal content, and players get an overlay button to report it.
  - AI "efficiency tools" used behind the scenes no longer need disclosure.
  - Developers remain responsible for all AI-generated content in the game and on the store page.
  - Sources: [PC Gamer](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/); [VGC](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use); [GamingOnLinux](https://gamingonlinux.com/2026/01/valve-tweak-steam-ai-disclosure-form-for-developers-to-clarify-its-for-content-consumed-by-players); [TechPowerUp](https://www.techpowerup.com/345302/steam-ai-disclosure-gets-clarification-for-ai-in-dev-tools)
- **UK:** The March 2026 government report under s.136 of the Data (Use and Access) Act 2025 didn't repeal CDPA s.9(3), which protects "computer-generated works" with no human author. The government's preferred option remains repeal, with AI-assisted works protected where they reflect human intellectual creation. No legislation has been introduced, so s.9(3) is still in force. — [HSF Kramer (Mar 2026)](https://www.hsfkramer.com/notes/ip/2026-03/uk-government-report-on-copyright-and-ai-concludes-more-evidence-is-needed-although-s9-3-cdpa-could-go); [Simmons & Simmons](https://www.simmons-simmons.com/en/publications/cmn8tmopv0050ustoq2e6ndz2/a-masterclass-in-can-kicking-uk-government-views-on-ai-and-copyright); [Linklaters](https://www.linklaters.com/en/insights/blogs/digilinks/2026/march/hurry-up-and-wait-uk-government-still-non-committal-on-aI-copyright-reforms)

### Inferences
- **Use a paid Meshy tier for shipped assets.** That avoids CC BY 4.0 attribution obligations, and CC BY would also let others reuse those meshes under the CC license terms. Keep records of which plan was active when each asset was generated.
- **Raw Meshy meshes are likely not protected by US copyright.** Competitors or asset rippers could reuse them without infringing. To build protectable expression:
  - Substantially rework them by hand: retopology, sculpting, hand-painted textures, rigging, art direction.
  - Keep process documentation.
  - When registering copyright in the game, disclose and disclaim AI-generated material per Copyright Office registration guidance.
- **Image-to-3D doesn't launder IP.** Feeding Meshy screenshots of 2K20 players or arenas, NBA jerseys, Nike shoes or real people creates derivative or likeness problems. Meshy's ownership grant expressly excludes infringing inputs. Use only original concept art or reference you have rights to.
- **Steam:** Disclose Meshy-generated models under "Pre-generated" content. Disclose any runtime generation, e.g. AI commentary or AI-generated faces in a player creator, as "Live-generated" with guardrails.
- **EU AI Act transparency duties** for synthetic content mainly target deepfakes and AI-generated text published to inform the public. They likely don't bite on stylized game assets, but confirm for an EU launch. This is background knowledge, not verified this session.
- **Lawyer:** if the business depends on exclusivity over character models, consider human-authored hero assets and registration strategy.

### Gaps
- I didn't retrieve current Meshy prices per tier or whether Free-tier generations are publicly visible or community-shared by default.
- No source was retrieved on whether Meshy's ToS includes indemnity, warranty disclaimers or training-data rights over user uploads. Read the full ToS (Mar 7, 2026 version).
- Console platform AI-disclosure rules (Sony, Microsoft, Nintendo) and Epic Games Store AI-disclosure policy weren't researched.
- The outcome of *Allen v. Perlmutter* (D. Colo.) is still pending as of these sources.

---

## 8. Practical guidance: safe-practices checklist for a "spiritual successor" sports game

### Takeaway
Copy the *feel* through systems, timing and tuning that you reimplement yourself. Make every visible, audible and named element original. Keep a paper trail showing independent creation. Have counsel run FTO, trademark clearance and a pre-launch "substantial similarity" review against 2K20 screenshots and video.

### Cited Findings
- Mechanics, rules and methods of play are unprotected (§102(b)), and sport-derived elements are unprotectable (Data East). — [17 U.S.C. §102](https://www.law.cornell.edu/uscode/text/17/102); [Game Developer](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know)
- Copying UI displays and the overall look, even with art swaps, infringed (Tetris, including trade dress). "Total concept and feel" comparisons focus on similarities (Spry Fox). — [Wikipedia: Tetris v. Xio](https://en.wikipedia.org/wiki/Tetris_Holding,_LLC_v._Xio_Interactive,_Inc.); [Game Developer](https://gamedeveloper.com/business/clone-wars-the-five-most-important-cases-every-game-developer-should-know)
- Clone suits in 2026 still target art, interface and audio (Block Blast). — [MobileGamer.biz](https://mobilegamer.biz/vita-mahjong-amaze-go-and-meowdoku-maker-oakever-games-fights-cloning-accusations/)
- The Konami shot-meter patent expired in 2020. The active Take-Two patents found cover locomotion architecture and mocap ML, not basketball mechanics. — [Google Patents US6500065](https://patents.google.com/patent/US6500065); [US11620781B1](https://patents.google.com/patent/US11620781B1/en); [US20220134218A1](https://patents.google.com/patent/US20220134218A1/en)
- Real-player likeness, tattoos in creator tools, NBA and 2K marks: Davis; Alexander; the NBA notice; Jack Daniel's. — sources in §§3–4 above.

### Inferences
**Checklist: "Do" (safe or low risk)**
1. **Original league universe.** Fictional league name, cities or regions, team names and logos, uniforms, court designs, arenas, sponsors, and a season and playoff format. Clear the league name and title via trademark search.
2. **Rename every system.** For example:
   - MyCAREER → "Career" or a branded name of your own
   - MyPLAYER → "Player Builder"
   - Badges → "Perks" or "Traits"
   - Pro Stick → your own control-scheme name
   - VC → your own currency name and symbol
   - Neighborhood/City → your own hub name and theme

   Clear any new brand names.
3. **Reimplement mechanics from scratch.** Timing-based shooting, right-stick dribble and shot gestures, and contextual animations are fine. Tune feel by playtesting and frame-by-frame observation of *public* gameplay. No decompiling, datamining, asset ripping or memory scraping of 2K20 (EULA, DMCA §1201 and copyright risk; lawyer).
4. **Original shot-meter and HUD design.** Different shape, position, colors, animation, release-feedback effects and sounds. Different score-bug layout, menu architecture and iconography. Avoid 2K's distinctive color language and typography. Run a side-by-side "squint test" (Tetris).
5. **Original animation.** Your own mocap, licensed generic mocap libraries or hand-keyed animation. Don't trace or recreate specific 2K animations, and don't name animations after real players.
6. **Fictional players.** Procedurally or originally designed faces and bodies, and no number + position + physique + style combos that mirror real NBA players. Moderate create-a-player content for real names and likenesses.
7. **Original tattoos, shoes and apparel.** Commission designs with written assignments. Use fictional brands, and avoid famous silhouettes and logos.
8. **Original music and commentary.** Composer contracts with work-for-hire or assignment, streaming-safe terms, and original commentary scripts and VO under signed releases. If using AI voices, check platform disclosure and performer consent.
9. **Paid Meshy tier for shipped assets**, then substantial human rework. Keep generation logs, the plan in effect and input provenance. Disclose AI content on Steam.
10. **Engine compliance.** Track lifetime gross per product for the UE 5% royalty over $1M, and consider an EGS launch on or before other stores for 3.5% (Launch Everywhere). File quarterly royalty reports as the Dec 2026 EULA requires.
11. **Marketing hygiene.** Don't mention "NBA 2K", "2K20" or "2K" in store pages, trailers or social. Describe the game's own features, e.g. "authentic sim basketball with skill-based shot timing."
12. **Documentation for independent creation.** Keep design docs written in your own terms, version history and art-reference provenance. Avoid internal artifacts that say "copy 2K20's X."

**Checklist: "Don't" (high risk)**
- Use NBA, team or player names, logos, likenesses or tattoos.
- Use "2K" or any 2K-branded feature names.
- Clone the 2K20 HUD, shot-meter graphic, menus or camera presentation one-to-one.
- Rip, trace or reference-match 2K animations or art.
- Use real sneaker or apparel brands.
- Use licensed music without both sync and master licenses.
- Use Free-tier Meshy assets without attribution.
- Feed copyrighted or likeness reference into AI tools.

**Lawyer checkpoints:**
1. Patent FTO (animation and locomotion, online services, any novel control scheme).
2. Trademark clearance of title, league, teams, modes and currency.
3. Pre-launch similarity review of UI and visuals vs. 2K20.
4. Contractor IP-assignment agreements (artists, composers, mocap actors, VO).
5. A read of the actual Dec 2026 UE EULA and Meshy ToS.
6. Platform policy compliance (Steam AI disclosure; console certification and age ratings for virtual currency and loot mechanics).
7. EU/UK launch review: unfair competition / slavish imitation, GDPR for any face-scan feature, and UK s.9(3) status.

### Gaps
- There's no authoritative published "safe harbor" for sports-sim clones. This checklist is synthesized from case law and platform terms, not from a court or regulator.
- Virtual-currency, loot-box and consumer-protection rules (FTC; EU/UK gambling and consumer law) weren't researched, though they're relevant if copying 2K's VC economy.
