# 02 — Game Design, Retention & Going Viral (Tizzy RBLX, 6 videos)

Source: auto-generated captions of six videos from the Tizzy RBLX YouTube channel (@TizzyRBLX12). All six transcripts were read in full: CRCcsYEB_6A, FnsIL4zPCQg, 4ms4cp2mrtM, HFcegpPPvpI, _JyiKfNNqls, mNIV-kOU20w.
Everything is paraphrased. Short phrases in quotes are his wording, a few words at most. "(?)" marks a game name or term that the captions probably got wrong; my best reading is given.

**Who he is (what he says about himself in these videos):** He calls himself a producer / project manager / investor. He does not code. He partners with developers and takes co-ownership of their games. He says he previously ran conversion-rate optimization and A/B tests for 8- and 9-figure e-commerce brands, and did copywriting. By late 2026 he says he has been making Roblox games for about a year. His games in these videos are Hack a Business, Build a Base and Steal, Raise an Anomaly and Boats Go Boom. He also mentions Build or Get Robbed, which is probably the earlier name of Build a Base and Steal (my inference, not confirmed), and an older game he calls "Farmer Die / Farm a Dye" (?), which is dead.

**Order:** The videos are covered in chronological order, oldest first, so you can see how his advice changed. The order you gave them in is noted in each heading.

---

## PART 1 — Per-video notes

### Video A — "How to Improve Your Roblox Game Stats FAST" (2026-06-10) — HFcegpPPvpI [your #4]

**Core thesis:** Every bad stat has a usual cause. You fix it with a loop borrowed from e-commerce CRO: research using three kinds of evidence, write a hypothesis, ship one update, check the stat, and keep the change or revert it. Updating daily this way took Hack a Business to about 1K CCU and $6K/month within roughly two weeks of launch.

**The case study he uses: Hack a Business** (also captioned "Hacker Business")
- He co-owns it. The developer is David, who updated daily and sometimes twice a day, "following the data".
- It peaked at about 1K CCU on the day of recording, and he expected about 2K that weekend.
- Revenue was about $6K USD/month, roughly two weeks after launch.
- Almost every stat was "green" except D7, which he called "a little cooked".
- He says it is heavily inspired by Oil Empire. He refuses the word "clone" but the game is close to one.

**Stat-by-stat diagnosis and fixes**
- **Low average playtime** means the core loop is not satisfying.
  - Every action needs a sound effect or visual effect ("action and response").
  - Example: hitting a rock with a pickaxe should make a hit sound and a small camera shake.
- **Low D1** usually means a broken onboarding or tutorial.
  - Track each tutorial step with Analytics → Funnels. He is surprised how many devs don't.
  - Rule: **show, don't tell.** Let the player see cause and effect from their own action. In Grow a Garden you plant a seed and watch it become a carrot; no text explains it.
  - His analogy: a toddler learns to catch by catching, not by being told how.
- **Low D7:** He admits this is not his strength. What he checks:
  - Is there a social-flex element?
  - Is there enough content?
  - Are there admin abuses and events? He credits "Lucky Matthew" in his Discord as the expert on admin abuse.
- **Low payer conversion rate:**
  - Quickest win: **always have a cheap starter pack.**
  - Sell **consumable** dev products, meaning items that can be bought again and again.
  - Hack a Business example: when a player collects offline earnings, a prompt offers to **double them for 19 Robux.** He says this raised payer conversion a lot.
- **Low ARPPU** (average revenue per paying user):
  - Revenue here comes from game passes. Have **expensive passes for whales.**
  - Use **three price tiers**, like small, medium and large fries at McDonald's. Hack a Business sells a Starter pack (cheapest), a Pro pack (middle) and an OP pack (most expensive).
  - He says he learned this on Hack a Business and Farm a Dye (?).
- **Low QPTR** (qualified play-through rate):
  - This is a packaging problem: the **thumbnail and title**.
  - He calls marketing his strongest area and points to earlier videos for detail.

**Mental model: the iterative update loop**
- **Every update is an educated guess**, a hypothesis like in the scientific method.
- Each update either **adds, removes or improves** something: a feature, action, economy setting or progression step.
- Template: "If I add/remove/improve Y, then stat X will improve."
- Don't ship updates and hotfixes "willy-nilly". **Cross-reference several data points** before acting.
- **Three data sources:**
  1. **Qualitative data**, the "voice of the player":
     - Creator Hub → Audience Feedback (surveys).
     - Bug reports and suggestions in the game's Discord.
     - **Watching players live in-game.** This is his favorite, and he calls qualitative data the most overlooked data in Roblox development.
  2. **Quantitative data:** dashboard stats, funnels, and new-user first-session retention.
  3. **Competitor research:** the top games in your genre that are beating you.
- **The four-step cycle:**
  1. Research.
  2. Form a hypothesis.
  3. Launch the update.
  4. Check results. If it worked, research the next one. If not, revert and form a new hypothesis.
- **Worked example: raising average playtime in Hack a Business**
  - **Qualitative:** A Discord player suggested letting each antenna collect data from several servers at once, as Oil Empire lets you collect from several refineries. At the time you could only collect from one server at a time.
  - **Competitor:** Does the biggest game in the genre have this feature? Yes. That makes two pieces of evidence.
  - **Quantitative:** Look at Engagement → **new-user first-session retention**, preferably over **7-day windows**. He compares this curve to a YouTube hook/retention graph. There was a steep drop at about **2:30**.
  - **How he investigates a drop:** start a 5-minute timer, play through the tutorial, and see what happens at 2:30. If it matches the suggestion, that is a third piece of evidence.
  - **Hypothesis:** collecting from all servers at once makes the game more engaging, especially on mobile, so playtime rises.
  - Ship the change and check the result. Revert if it didn't help.
- He says this is the same process he used for CRO at e-commerce brands.

**Metrics given in this video:** No numeric targets for D1, D7, playtime, conversion or QPTR. The only numbers are Hack a Business's own: about 1K CCU, $6K/month, and roughly two weeks since launch.

**What not to do**
- Don't ship blind updates or hotfixes.
- Don't rely on one data point.
- Don't explain mechanics in text when you can show them.
- Don't ignore qualitative data.

**Sales and promo:** "ask me in the Discord". He shouts out David and tells viewers to follow him on Twitter.

---

### Video B — "How I Make My Roblox Games Go Viral Everytime" (2026-06-29) — 4ms4cp2mrtM [your #3]

**Core thesis:** Before investing in or building a game, he runs a checklist he credits to his mentor **Cole** (captioned "1 Cole"):
1. Is there clear demand, off and on Roblox?
2. Is there a gap in the market, and is the idea fresh?
3. Is every mechanic readable, i.e. already proven in a popular Roblox game?
4. Is the mobile UX low-friction?

On top of that he applies the **Pareto / 80-20 idea**: take a proven concept and change about 20% of it.

**Context and track record he claims**
- He invests in games, partners with developers, and works as producer/project manager. He does not code.
- **The prediction:** on **June 14** he tweeted "watch this game blow up" about **Secure the Airport**, which had 50–100 CCU at the time. It reached **38K CCU**. It is not his game.
- He also says he spotted **My Gaming Cafe** at about **1K CCU**. It peaked around **15–20K CCU**.
- He admits he is sometimes wrong, but says he is building intuition and learning to spot patterns.

**1. Clear demand signals, mostly off-platform**
- **Secure the Airport case**
  - The Steam game "Totally Secure Airport" (?) had **about 200K wishlists** before it was even released. He calls that a huge demand signal.
  - The Roblox developer "beat them to the punch" by shipping first.
  - He says he had made an AI prototype of an airport game himself before Secure the Airport came out.
- **CrazyGames as a source**
  - Web-game portals show gameplay videos next to each game.
  - An airport-security game there had a gameplay video with **6.2M views from about 4 years ago**. That shows the fantasy works for a young audience.
- **On-platform validation with "Creator Exchange" (?)**
  - He calls it a Roblox game-database site; the name may be mis-captioned.
  - Search a fantasy keyword ("airport"), sort by visits, and check the genres of the existing games.
  - Every existing airport game was roleplay or simulator roleplay. None was action or checkpoint-style.
  - Secure the Airport is a checkpoint game ("Papers, Please"-style) in a fantasy that only had roleplay games. That gap is the third reason he was bullish.
- **Firefighter fantasy (an idea he gives away)**
  - Essentially one firefighter game, created in 2018, has sat at about **1K CCU** for years with about **225M visits**.
  - He suggests combining that fantasy with a current, trendy genre: **checkpoint**, or a **firefighter extraction** game.
  - He "almost guarantees" it would do well if the genre is current.
- **Steam → Roblox ports**
  - Mecha Chameleon (?) reportedly sold **10M copies on Steam**. Roblox versions reached **55K and 42K CCU**.
  - He calls this "probably the easiest way to print money".
  - His reasoning: a kid (his example is Indonesia) sees creators playing the Steam game but can't or won't pay about $10, so they search Roblox for a free version.
  - Caveat: don't copy one-for-one. Mix in other mechanics already proven on Roblox.

**2. Clear gap in the market / fresh idea**
- Ask: is the idea new, **or is nobody dominating the fantasy well** on Roblox? The firefighter fantasy is "begging to be innovated on".
- **Negative example:** an unnamed, well-polished first-person team-deathmatch FPS with a good weapon system and classic Call of Duty maps. It struggles because **nothing about it is new**. ("Strafe" (?) is mentioned nearby, possibly as this game or as the comparison.)
- **Positive example: Bonk and Block** (?), an FPS that adds:
  - building mechanics,
  - Mario Kart-style mystery boxes that grant abilities mid-match,
  - destruction physics,
  - and a different kind of title.
  It is polished and fresh, and doing about **3.8K CCU**. He estimates it at **$30–50K USD/month** depending on monetization, adding that "FPS games print".

**3. Readability: does a popular Roblox game already use this mechanic?**
- A game is "a bunch of systems stitched together". He wants **every system to be one already proven on Roblox.**
- **Why it works:** if Grow a Garden (he says **35B visits**) uses a mechanic, that many players have already learned it, so your onboarding gets easier.
- Examples:
  - **HUD side-buttons** in Hack a Business are copied from how Grow a Garden lays out its HUD.
  - The **base-lock / laser door** from Steal a Brainrot (he says **70B visits**) is understood by almost every Roblox player.
- **Copy the function, never one-for-one.**
- He runs a full audit: for each mechanic, has it appeared in a popular game? Is it readable, understandable and easy on mobile?

**4. Mobile UX / user experience**
- **Build or Get Robbed** is a new game with dev **Gage**, launched the night before recording. Gage reportedly has games up to about **700M visits**.
- **Upgrade-board fix:**
  - Originally players could only spam a buy-one button.
  - **During live playtesting** players asked to max a stat without endless tapping. He notes a player could spend about **10 minutes** tapping on one stat instead of playing the core loop.
  - He checked a proven incremental game, **Cut Grass** by **Pob**, which has both buy-1 and buy-max.
  - They added a second column with bulk-buy buttons (buy 100, 99, 249 and so on).
  - Rule: borrow systems from a proven game **in the genre that system comes from** (incremental systems from incremental games), even if your own game isn't that genre.
- **Biggest UX trick:** **have your little cousin play the game.** Don't teach them; just watch what they do on their phone.
- **"Death by a thousand cuts":** many small friction points add up until the game feels like a chore. Details matter.
- Many devs never test on a phone or tablet, yet that is where **about 80% of Roblox players** are.
- **Level design fix**
  - Build or Get Robbed's first map was large and spread out, with player plots separated by water and boats to travel between them. It was innovative but unproven.
  - They switched to a proven layout:
    - plot spacing from **Grow a Garden 2**,
    - mixed with **BedWars** floating islands (he says **11.3B visits**),
    - giving sky islands joined by small bridges.
  - The result: you can knock players into the void, which he calls hilarious and more satisfying than Steal a Brainrot's knockback.

**The Pareto / 80-20 principle**
- Take a proven loop or concept that you have researched and validated, and make it about **20% better or different**.
- Copying one-for-one is a "copout" and boring. A 20% change gives the game its own identity while the inspiration stays clear.
- Example: the Grow a Garden 2 layout plus BedWars, moved into the sky.

**What not to do**
- Don't build without researching demand.
- Don't release a "nothing new" game into a crowded genre.
- Don't invent unproven systems when proven ones exist.
- Don't skip phone testing.
- Don't copy a game one-for-one.

**Launch notes:** None specific to day one. The only launch-adjacent tactics are being first to Roblox with a Steam concept (speed to market) and live playtesting right after launch.

**Sales and promo:** He mentions people asking for help "in Discord". There is no explicit pitch.

---

### Video C — "I Found 5 Things That Guarantee a Viral Roblox Game" (2026-07-28) — FnsIL4zPCQg [your #2]

**Core thesis:** These five things predict a viral game:
1. a clickable core fantasy,
2. onboarding that creates emotional investment,
3. socialization built into the core loop,
4. simple mechanics with lots of depth (and easy on mobile),
5. clippability and a strong community.

He claims that doing all five well "guarantees" at least **10K CCU**.

**Credibility claims he makes:** **Build a Base and Steal** is a top-100 Roblox game with **33M visits**. It **peaked at 60K CCU** "last Saturday" during an admin abuse event. It ranked **#81 Most Popular** and **#10 Up-and-Coming**.

**1. Clickable idea / core fantasy** (learned from Cole)
- **Test:** picture a **7-year-old trying to fall asleep**, imagining wild scenarios like a monster in the closet. Your game should let players live out that fantasy (it doesn't have to be only kids).
- Game examples:
  - **Animal Hospital**: a hospital run by animals.
  - **Flight to Space** (?): flying to the moon.
- Film parallels (strong fantasies):
  - Zootopia 2: a city run by animals.
  - Toy Story: toys that live their own lives.
  - Inside Out: little characters who run your emotions.
  - Osmosis Jones: a white blood cell fighting a virus inside a body.
- **Packaging:** the kid should see your game on the home page and be unable not to click.
- **MrBeast idea:** an idea so wild that people who scroll past still wonder about it at bedtime.

**2. Great onboarding** ("highly overlooked")
- Build a Base and Steal went through **7–9 tutorial iterations.**
- **Onboarding is more than a tutorial.** Don't just say click this, buy this, place this.
  - Explain **why the player should care.**
  - Example from Farmer Die (?): the core mechanic was curing survivors. Opening with world-building (survivors are sick and you must save them) or a title card makes it meaningful. "Give this survivor medicine" on its own does not.
- **Get players emotionally invested in the first 90 seconds.**
- **Cutscenes are "low-key OP"** and help a lot with **bounce rate.**
- **Introduce one mechanic at a time.**
- **Tutorial completion rate is only part of the story.** A high completion rate doesn't mean players care. Rushing to a high completion rate is a trap.
- **Build a Base and Steal sequence:**
  - The cutscene shows a pet being stolen, so the threat is felt.
  - The player goes straight into the tutorial, now attached to the pet and wanting to protect it.
  - The **build mechanic is taught first.**
- **Use level design to guide the player.** In Escape Tsunami for Brainrots you see giant tsunamis within the **first 5 seconds**. The name, the threat and the goal register instantly, and you want to see how far down the runway you can get. He defends the game against the "slop" label.
- **Best onboarding he has seen: Sell Lemons.** He tells you to play it on an alt account.
  - **No UI during onboarding.**
  - Very fast progression.
  - One mechanic at a time.
  - No spamming starter packs or "2x money for 9 Robux" at the start.
  - First the player gets invested. Only then introduce the HUD and products.
- **How to diagnose onboarding**
  - Engagement → **new-user first-session retention** curve. His Build a Base and Steal numbers:
    - **95% retained at 30 seconds**
    - **87% at 1 minute**
    - **65% at 5 minutes**
  - Games he sees from Discord members show **20–30%** first-session retention. He blames onboarding and missing emotional investment.
  - **Funnels:** track every micro-step. Example: open gear shop → bought a bat → close shop, as three steps, not one "bought gear" step. That shows where friction actually is.
  - **Segment funnels by device.** Some games have great tutorial metrics overall but terrible ones on console.
  - **Don't overlook console:** console players play long, often and a lot.
  - **Play your own game on mobile and console**, especially mobile. He says he can tell a game will fail from mobile friction alone: clunky mechanics, not knowing where to tap.
- **Study top games and ask why they did things. Copy "functionality, not style."**

**3. Socialization**
- Kids in his Discord make good incrementals and tycoons with **no way to interact with other players**, which kills viral potential.
- The game should be **about 10x more fun with friends.** Then friends invite friends, and you get a word-of-mouth **flywheel** (a kid shows a friend on the school bus, the friend plays after school, and so on).
- Ideally **interaction with other players is part of the core loop**, decided at the initial design stage.
- Examples and tools:
  - **99 Nights** (99 Nights in the Forest) is far more fun with friends.
  - **Leaderboards** give a social-flex element.
  - Level design and cosmetics can also create interaction.
  - **"+1 Speed Keyboard Escape" (?):** when you load in, you see a fast kid zoom past. That creates FOMO, envy and emotional investment.
  - **Missiles vs. Cities** (?): interaction is part of the core loop.
- "Do not skip this part."

**4. Simple mechanics with tons of depth**
- **Build a Plane:** one mechanic (voxel block building) with endless depth.
  - TikTok is full of fan tutorials on how to build a fighter jet or a helicopter.
  - It is community-driven.
- **Brookhaven** (roleplay): every session you can be someone new.
- **Build a Boat for Treasure:** a new boat every time.
- **PvP works for the same reason:** every session is different.
- **99 Nights:** each run asks how far you'll get, which monster you'll see, what you'll unlock, and how you'll lay out your base this time so the cultists don't get you.
- **Mobile UX and accessibility are a must** for whatever core mechanic you choose.
- **Mistake he admits:** he thinks Build a Base and Steal would be at **100–150K CCU** if voxel building weren't clunky on mobile.
  - Snap-to-grid works fine. The problem is how many taps it takes to build a base before your pet gets stolen.
  - Steal a Brainrot avoids this because the base is pre-built.
  - He says an unnamed "sandwich game" from his previous video makes the same point.

**5. Clippable / strong community** ("commonly overlooked")
- **Mecha Chameleon** (?, a Steam hide-and-seek game where you paint your character) went big on clips of unique hiding spots and paint jobs.
- Roblox clones followed: **Paint or Die** (?) and **Paint 'n' Seek**. He notes the trend seems to be slowing.
- **Imagine a content creator playing your game** while you design it.
- He watches **nearly every creator video about his game** and notes which moments they keep. For Build a Base and Steal it's building a cool base and stealing a cool pet.
- **Build a Boat for Treasure** has held about **8–9K CCU for 1.5–2 years** because of its community. (The captions blur Build a Boat and Build a Plane here.)
- A Build a Plane "how to build an F-22 Raptor" video has **143K likes**.
- **Build a Plane** is credited to **Blaze**, whom he calls "a coach inside of our community".

**Closing claim:** do all five well and you are "without a doubt" guaranteed **at least 10K CCU**.

**What not to do**
- Don't treat a tutorial as a list of instructions.
- Don't spam monetization during onboarding.
- Don't chase tutorial completion rate on its own.
- Don't ignore console.
- Don't make single-player-only games if you want to go viral.
- Don't pick a core mechanic that is clunky on mobile.
- Don't copy style instead of function.

**Sales and promo:** Discord members' graphs are used as negative examples. Blaze is introduced as a coach in "our community", which implies a coaching or paid community.

---

### Video D — "Roblox Game Design Explained Like You're 5 Yrs Old" (2026-09-23) — CRCcsYEB_6A [your #1]

**Core thesis:** Hit simulator/tycoon games are mechanically the same game underneath; they swap out a few building blocks. To build one:
1. Map the top games in your niche block by block.
2. Pick one reference game.
3. Change at least about 20% of it, mainly the **fantasy** and the **unique mechanic**.

He says this reliably reaches about 1–5K CCU, maybe 10K. Bigger hits (100K CCU) stack several innovations, roughly a 40% change.

**Framework: a game is a house**
- The **foundation is the fantasy plus the unique mechanic.** These matter most for differentiation, and he calls that his personal opinion.
- **The building blocks he compares across games:**
  1. **Fantasy.** In practice this is the **primary verb**: steal, kick, dig, raise, ride, save. World-building sits on top.
  2. **Unique mechanic.**
  3. **Core loop.** He simplifies it to "**leave base, get thing**", the same in every game here.
  4. **RNG placement:**
     - from a **spawn table** (random items spawn in the world) or from a **roll**;
     - **pre-acquisition** (the roll happens before you carry the item home) or **post-acquisition** (the roll happens once it is in your base, at least from the player's point of view).
  5. **Level design:** linear, exploration/"radial" (?), or pressure-valve.
  6. **Tension:** PvE, PvPvE, or time pressure.
  7. **Progression:** "get faster" or "get stronger".
  8. **Long-term collection:** pets, or treasure.

**Game-by-game breakdown**
- **Ride a Pet** (?)
  - Fantasy: in the title.
  - Unique mechanic: **exploration**. They took the exploration feel of **Creatures of Sonaria** (captioned "Sinaria") and added a simulator progression loop.
  - RNG: eggs spawn randomly in the world; the roll happens post-acquisition.
  - Innovation: **level design** ("radio level design", probably radial/open exploration rather than linear).
  - Tension: **time pressure** (your egg cracks after X seconds), with no chasing monster.
  - Progression: get faster. Collection: pets.
  - He estimates it changed **about 40%** compared with Steal an Egg, across fantasy, mechanic, level design and tension, which is why it scaled toward 100K-class.
- **Steal an Egg**
  - Fantasy: steal a thing.
  - Unique mechanic: Grow a Garden's **stock refresh every 5 minutes**, moved from a UI shop into the world (eggs restock every 5 minutes). He calls that smart. He also mentions a "doom scrolling" (?) element at the start.
  - RNG: spawn table, post-acquisition.
  - Level design: **linear**, the same as Escape Tsunami, Kick a Lucky Block and Surf and Rescue.
  - Tension: **PvPvE**. A monster chases you and other players can also steal from you. That was new; earlier games were PvE only.
  - The restock combined with PvP stacks **FOMO, urgency and scarcity.**
  - Tension is constant from the steal until you reach the safe zone.
  - Progression: get faster. Collection: pets.
- **Escape Tsunami for Brainrots** (one of the originals)
  - Possibly the first game he saw with this linear layout.
  - Fantasy: escape with something valuable.
  - Unique mechanic: **"pressure valve" level design**. You run out, hide in troughs that are safe from the tsunami, then decide whether to push further. It is a compressed **tension, release, tension, release** cycle.
  - RNG: spawn table, pre-acquisition. You see the brainrots in the level; there is no roll.
  - Tension: PvE.
  - The others are spin-offs of it.
- **Kick a Lucky Block**
  - He thinks its **live-ops team must be excellent** to keep it alive.
  - Fantasy: kick to unlock.
  - Innovation: a **skill check** (tap as the bar fills).
  - RNG: the roll happens pre-acquisition from the player's view (the block rolls, then you carry the item home).
  - Level design: linear. Tension: PvE (run from the tsunami).
  - Progression: **get stronger** rather than faster.
- **Dig and Clean** (?)
  - Fantasy: dig up treasure.
  - Unique mechanic: **cleaning**, which he thinks carried the game.
  - Progression: get stronger through better shovels, spray bottles and metal detectors.
  - Level design: simple and not really linear, with paid islands.
  - RNG: spawn table, post-acquisition.
  - Collection: **treasure** instead of pets.
  - Tension: little to none (no chase).
- **Surf and Rescue** (?)
  - **His prediction: it will "blow up".**
  - Fantasy: **save animals**. He says the fantasy both signals the mechanic and **targets a different audience**, and predicts it will be mostly **female**, where the comparison game is male-dominated.
  - Mechanically like the others. Surfing is a slight twist. Linear level design.
  - **Adds clear PvE tension** (sharks and stingrays chase you), which Dig and Clean lacks.
  - Progression: get faster. Collection: pets.
- **Original ideas are rare.** Every game is derivative; innovate where it matters. Games without "barely made it" chase moments, like Dig and Clean, have weaker tension.

**His exact recipe for a new game today**
1. Understand the genre you are entering.
2. **Pick a reference game.**
3. **Change at least 20% of it**, mainly the **fantasy and the unique mechanic**. That is "all you need" for meaningful money and about **5–10K CCU** (elsewhere he says 1–5K, maybe 10K).
4. More meaningful changes mean more differentiation and market share. Changes must be "studied and researched", not random.
5. For **100K CCU**, **stack several innovations** (the Ride a Pet example, about 40%).

**His own example: Raise an Anomaly vs. Steal an Egg**
- Fantasy changed from "steal thing" to "**raise thing**".
- Audience: he expects Steal an Egg to be mostly male, while Raise an Anomaly drew a good share of girls who had never played Steal an Egg.
- Unique mechanic: kept the egg restock and added **feeding**, a common mechanic, not a new one.
- Everything else is mechanically the same: core loop, RNG, level design, tension.
- He doesn't expect it to reach Steal an Egg's size or 100K CCU.
- He says two more games are on the way.

**What this framework leaves out** (he says so): progression and how fast players progress in the **first five minutes**, retention mechanics, expanding the collection fantasy, mutations, and more.

**What not to do**
- Don't chase a fully original idea.
- Don't make random changes; they must hit the blocks that matter.

**Sales and promo:** None explicit.

---

### Video E — "I Made 3 Viral Roblox Games in a Row (Here's What I Wish I Knew Sooner)" (2026-10-14) — _JyiKfNNqls [your #5]

**Core thesis:** A post-mortem of **Raise an Anomaly** (captioned "Raisin Domly/Reason Anomaly"), which went viral and then died within about a month. Five lessons:
1. Onboarding details matter: first 90 seconds with no friction, plus contextual tutorials.
2. Don't wing progression.
3. Launch with full monetization, especially whale products.
4. Collect player feedback and test before launch.
5. You own the outcome, including team management.

He also announces he is leaving simulators.

**Track record and honesty**
- His three viral games, as he lists them: **Hack a Business, Build a Base and Steal, Raise an Anomaly.**
- Raise an Anomaly went viral the month before. Big YouTubers **Caylus** and **Foltyn** played it.
- **He corrects his own earlier claim.** A previous title said **$44K/month**. That figure came from a Monday screenshot after a strong weekend, extrapolated forward; he expected about $40K.
- The game is now **"pretty much dead" at 235 CCU.** Its **total lifetime USD, after DevEx, is about $10–12K short of the $44K title.**
- All-time peak: **about 20K CCU during admin abuse.**
- **Leaving simulators:** they only survive about a month, so he "can't sustain a family" on them. He says AI has saturated the sim market. You can still "make a bag", but don't expect years of income unless you have the next Steal an Egg.
- He only reveals full details once a game is dead, because otherwise people copy his live games.

**Lesson 1 — Details matter, especially in onboarding**
- **Track every onboarding step.** Raise an Anomaly's funnel: join → steal the egg → enter safe zone → return to plot → equip egg → place egg → hatch egg.
- **Biggest drop-off: "steal the egg".** He blames a **misleading title**: the packaging promised raising an anomaly, but the loop opened with stealing. He wishes they had built the loop around raising and calls the steal-an-egg route "a cop-out".
- **The first 90 seconds must be frictionless.**
  - **Auto-equip:** making players equip the egg from the hotbar caused drop-off. Top egg games auto-equip when you cross into the safe zone.
  - **Pre-stock the inventory:** the old flow was steal egg → safe zone → hatch → **go to the food shop** → feed → treadmill, which was too much friction. Now **food (three hamburgers) is already in the inventory**, as many big games do.
  - **Contextual tutorial:** don't teach where food comes from **until the player needs to know**, i.e. when they run out. That might be five minutes into the session.
  - **Engineered "wow" moment:** the first feeding makes the anomaly grow **about 5x** more than a normal feed, to teach that this is the core loop and that feeding makes it big.
- **Introduce the core loop and "set them free" immediately.** At first they tried to teach food, treadmills, plot upgrades and trails all at once. Teach only:
  1. how to get the thing,
  2. how to earn money from it,
  3. how to progress to get more things.
- **Don't switch context too fast.** After teaching where anomalies come from, let the player go steal another egg before showing shop after shop.
- **Contextual tutorials are mini-tutorials fired by backend triggers**, often 5–10 minutes into a session. Examples:
  - Player first reaches **1K cash** → teach where to buy trails.
  - Player tries to place an anomaly on a **full plot** for the first time → teach plot upgrades.
  - He says to use these "more often than not".
- **No arrow spam.** Let a player *feel* one upgrade (for example the treadmill) before teaching the next.
- He sees devs overload new players constantly when he reviews games.

**Lesson 2 — Don't wing progression** (what his server asks about most)
- **D1 at launch while on "home rec"** (probably homepage recommendation traffic): **6%, 8%, 7%**, which he calls "atrocious".
- **After the progression overhaul, D1 rose to a peak of about 16%.**
- The cause was a **progression wall around minute 5–10** (he says around minute 10) of the first session:
  - the next zone was too hard,
  - treadmills were too expensive,
  - players didn't know how to upgrade their plot, so they got stuck.
- **Mistake he admits:** he tested only on his own progressed account (treadmills already unlocked). Test on a **fresh alt account.**
- **His playtest log:** note timestamped milestones on a fresh account, for example:
  - minute 1: first treadmill
  - minute 5: zone 3
  - minute 6: first trail
- **Progression funnels**, set up by his programmer **Scripted Eli**. He had never done this before, having only tracked first-time user experience. Track every milestone (first treadmill, second treadmill, and so on):
  - Only **about 60%** bought the first treadmill. That meant it was confusing, badly timed or too expensive, so **they made it cheaper**.
  - Treadmills 2–8 were also too expensive in the early game.
  - Only **26%** upgraded their plot. The first upgrade was too expensive and unclear.
  - "Track everything."
- **Paid tester logs**
  - He hires **2–3 testers** and pays each **about 1,000–2,000 Robux** to grind for **about 3 hours** in a fixed format.
  - They record cost and time for each unlock, plus where they feel stuck. Examples:
    - Treadmill 1 cost 1K and was unlocked at 45 seconds.
    - Zone 1 needs 1K speed and was reached at 50 seconds.
    - Zone 2 needs 10K speed and was reached at 5:40.
    - "The SCP hits me even with the required speed" (they nerfed it several times).
- **Balancing with AI**
  - He gives ChatGPT the reference game's progression (Steal an Egg), screenshots and the tester logs, and brainstorms the balance.
  - They fixed the early game first, then smoothed mid and late game. It is continuous work.
  - He admits a spreadsheet or math expert might do it better.
- **Regret:** they should have done this **before launch.** They spent about a week on homepage recommendations with terrible D1, and he thinks the peak would have been much higher.

**Lesson 3 — Launch with good monetization from the start** (credited to "NewFissy" (?) in his server)
- They had Steal-an-Egg-style dev products: speed upgrades and speed multipliers bought on the treadmill.
- **Mistake: limiteds and whale products launched about two weeks late.**
- **Limited "locust" character:** **1,000 units in stock at 1,000 Robux each**, with real scarcity (no restocks). It became the **#2 best-seller**. They also added an "admin treadmill" for whales.
- **Caveats he admits:**
  - The game died anyway, and most games like it die.
  - Some products may have **"fried the economy"**, so don't make things too OP.
  - **Regret: selling cash packs**, which he thinks hurt the economy.
  - **Regret: handing out good items too often during admin abuse.**
- **Audience-aware products:** demographics showed **about 50% female players** at peak. He added a cuter **"snake corgi"** limited because the main creature was scary. It sold decently, but less than the locust.
- **Scarcity on overpowered consumables:** he made the most OP food rarer and more expensive for balance. It became the **best-selling food.**
- **His monetization strategy:**
  - **Spam consumables**, such as **instant hatch**.
  - Sell **cheap entry products that stack** so players cross the "player-to-payer" psychological threshold. He compares this to an e-commerce loss leader.
  - Example: speed multiplier **tier 1 at 5 Robux sold about 61,000 times**, tier 2 costs 9 Robux, and it scales up to about **tier 12**.
  - He points to an earlier video for more on monetization, including Hack a Business's best-selling products.
- **ARPDAU** (units not stated; probably Robux as the Creator Hub shows it):
  - About **0.9–1.0** before whale sinks.
  - About **2.0** after adding them.
  - It fell as the game died, then **returned to about 2.0 after mobile shop UX fixes.**
  - He calls 2.0 "not bad for a sim like this".

**Lesson 4 — Player feedback is everything**
- An **in-game feedback prompt**: a **mailbox** players walk up to and leave feedback. He calls it obvious in hindsight.
- The Creator Hub feedback page has an **AI "full report" summary**. For this game it flagged lag, inventory management and game balance.
- **Have a dedicated tester group *before* launch.** They launched and then patched daily while the algorithm was already sending players, which "bit us".
- **Keep a dedicated, published test place.** Bugs appear on live Roblox that don't show in Studio.
- **Treat testers well and they follow you from game to game.**
- A "sweaty" tester found a **game-breaking economy exploit** by spamming one item: about a quadrillion cash and an instant leaderboard climb.

**Lesson 5 — You are responsible for the outcome (team and management)**
- **About 8 different modelers** came through this one game.
- **Loose briefs failed.** He asked for a loose "plushy style" with full creative freedom and got **three different art styles.**
- **$800 wasted** on models from two modelers who turned out to be using AI, with bad rigging and broken animations. Those models were never used.
- **Fix:** use AI to make **clear reference images from the start** and give an **art style guide on day one.** If a talented person isn't delivering, usually you weren't clear enough.
- **"Hire fast, fire faster."**
  - An entire map was scrapped, wasting **$300**.
  - A modeler promised **25 models** by a deadline and delivered **4**, more than once. It was a trend game that needed to launch **by the end of the week**. He let him go, paying for the work done, and admits he overloaded him.
- **Don't settle for mediocrity.**
  - He fired a young map builder who made excuses (claimed he had a test to study for, but could be heard playing Roblox in his progress video) and who was negative toward teammates.
  - **"One bad seed" can poison team culture.**
  - The replacement builder ("Fault to Deep" (?)) made an excellent map in about **2 days**.

**Next step he announces:** an **FPS game about 6 months in development**, releasing "this Saturday", possibly playtested in the **Tizzy Town** Discord server. This became Boats Go Boom (Video F). His motto: use "slop" to stack cash, then fund higher-quality passion projects.

**What not to do (summary)**
- Don't write misleading titles that don't match the core loop.
- Don't force manual equips or shop trips in the first 90 seconds.
- Don't front-load every system.
- Don't test progression on a progressed account.
- Don't launch without progression funnels.
- Don't launch without whale products.
- Don't sell cash packs.
- Don't over-give during admin abuse.
- Don't launch before testers have played.
- Don't give artists loose briefs.
- Don't tolerate missed deadlines or bad attitudes.

---

### Video F — "I Made 4 Viral Roblox Games in a Row (The Harsh Truth)" (2026-11-28) — mNIV-kOU20w [your #6]

**Core thesis:** **Boats Go Boom**, his biggest project, flopped because it tried to please three different player types. **"A game for everyone is a game for no one."** Next time he will apply the **Rule of One**: one ideal player, one novel core mechanic, one core emotion. Every design decision gets filtered through one player type taken from one reference game.

**The facts he gives**
- **About 6 months** of development, starting in May. They went through **5–6 versions**.
- **About $20K** invested.
- **Peak: 6K CCU.** Current CCU is very low ("cooked").
- He calls it one of his first real passion projects. Recorded about a month after his child was born.
- **The team** (names as captioned): "Cast" (?), "Eli" (Scripted Eli), "Fault to Deep" (?) (builder), "Raise" (?) (UI), "Commissar" (?) (animator), a lead modeler, and **Peter**, who did optimization and roughly **tripled or quadrupled the frame rate**.
- **He takes the blame:** "I failed as a game designer," not the team.
- His tweet: it's more important to understand **why a game failed** than why one succeeded.
- **What went right:**
  - **"Great PTR"** (play-through rate from the packaging).
  - **Bounce rate cut from 20% to 10%.**
  - D1 started well.
  - Bot matches during onboarding helped D1.
- **What went wrong:** **D7 was "cooked"** and D1 fell over time.

**Mistake 1 — Took far too long to ship**
- He references the MVP idea: ship a minimum viable product and get feedback quickly.
- **Echo-chamber feedback:** his community and friends praised the game and had fun playing with him, but real live players churned hard.
- **Feature bloat** diluted the core gameplay:
  - steal boats, build boats, boat motors,
  - a "floating BedWars" feel,
  - FPS systems, melee weapons with abilities,
  - a grappling hook,
  - weather events.
- The result: a little fun for everyone, insanely fun for no one.
- "You can't see the label from inside the pickle jar": the team couldn't see the bloat while working on it daily.

**Audience mismatch (the "deeper" diagnosis)**
- **He set the wrong genre (FPS)** at launch. The algorithm sends players who engage deeply, whatever genre you pick.
- The **"People Also Joined"** analytics for his players showed vehicle-warfare, physics and **ragdoll sandbox** games, and **no FPS games**.
- **Field research in game chat:** he asked players whether they play FPS games. One kid didn't know what FPS meant. Another said not really; they joined because blowing up boats is fun.
- **The three player archetypes he found:**
  1. **FPS sweat** (the intended audience)
     - Wants competition and **mechanical mastery**: movement, aim and **chaining inputs**. Rivals clips show wall jumps, rocket and bomb jumps, katana deflections.
     - Why they churned: **movement was too limited** (you stand on a boat and shoot), and the grappling hook wasn't enough. They didn't care about building. The game was too easy.
     - Behavior: they would stomp the server, leave, and post feedback like "too easy, add ranked".
  2. **Creative builder** (about **20–30%** of players)
     - Loves creative expression, like Build a Boat for Treasure players who spend hours on a good-looking boat.
     - Why they churned: someone shoots the motor and their creation **explodes instantly**, so creativity isn't rewarded. They want casual testing against the environment or niche vehicle-vs-vehicle play, not competition.
  3. **Physics destruction kid** (the **majority**)
     - The "8-year-old iPad kid" who just wants to make a boat go boom. The **packaging attracted them**: the name literally promises it.
     - Why they churned: **once the novelty wore off, nothing was left.** They also got farmed by the FPS sweats.
     - **Bot matches** (an early form of skill-based matchmaking) **helped D1 but not D7**, because the novelty still wore off.
- **Lesson:** packaging decides who arrives, so it must match the player you designed for.

**Mistake 3 — Muddy win condition**
- A tester didn't understand how to win until **15 minutes in**.
- Total score came from both boat kills and player kills, which was too complex.
- **The win condition must be readable immediately, without a long tutorial.**
- The destruction kids never wanted a win condition at all. "We loved our own game too much."

**Mistake 4 — Too complex for mobile**
- A recurring feedback line was that the game is too hard on mobile.
- On mobile a player had to: build, repair, shoot, aim, reload, use abilities, manage motor HP, get back on the boat, teleport the boat, access weapons, and make loadouts.
- He calls it a **UX nightmare** with **too much cognitive load**.
- **About 80% of players were on mobile**, mostly sandbox kids.

**Mistake 5 — Never defined the ideal player persona**
- **The Rule of One** (from e-commerce copywriting): a marketing piece has one big idea, one core emotion and one story. Translated to games:
  - **one ideal player,**
  - **one novel core mechanic,**
  - **one core emotion** that keeps them playing.
- Player archetypes (Bartle-style): competitor, achiever, explorer, social, and others. Some overlap is fine, but trying to satisfy everyone equally makes a game nobody loves.
  - In Boats Go Boom, feature requests came from different archetypes (melee abilities, grappling hook, more building), and they built them all.
- **His working method for next time:**
  1. Everyone has a reference game. **Pick ONE reference game** and **ONE player type within it**.
  2. Understand **why that player engages deeply.**
     - Example: **Doomspire Brickbattle** looks casual (shoot the tower, blow it up), yet a movement-tech video about it has **nearly half a million views**. It is full of sweaty players doing rocket and bomb jumps.
     - He credits it with about **1B visits** and calls its design "goated".
  3. **Bullseye model:**
     - core player at the center;
     - then motivations like status, socialization, collection and progression;
     - then a broader addressable audience;
     - then casual accessibility.
     Win the bullseye first.
  4. **Filter every design decision through that core player.** With this filter they would never have added building, and probably wouldn't have made a boat game at all, because boats limit the movement FPS players care about.
  5. Find **what other games the core player plays and why**, to see how to position yours.
     - Example: **Grapple Sniper Arena** (?) took what FPS players love (movement and mastery) and **amplified it** with map-wide grappling: one simple, novel core mechanic that boosts the reason they play.
  6. **Simulate the player with AI:** ask ChatGPT to research the audience deeply, then role-play the core player and ask whether a feature should be added. Use this to settle team debates about features.
  7. **Goal:** make a game **one player type absolutely loves**. That core fanbase matters more than broad mild appeal.
- **"Keep it stupid simple."** This is his warning to passion-project devs who keep adding features instead of launching.

**What not to do**
- Don't spend 6 months building without real-player feedback.
- Don't trust only your community's and friends' praise.
- Don't add features from every archetype that asks.
- Don't set a genre or packaging that pulls a different audience from the one you designed for.
- Don't use a win condition that needs a long explanation.
- Don't put more than a handful of actions on a mobile screen.
- Don't mix competitive PvP with creative building when the builders' work gets destroyed.

---

## PART 2 — Cross-video synthesis

### A. His design-and-launch procedure, step by step (combined from all six videos)

1. **Pick the market and map it.**
   - Choose a genre or niche.
   - List its top games and break each into his blocks: fantasy (primary verb), unique mechanic, core loop, RNG placement (spawn table vs. roll; before vs. after acquisition), level design, tension, progression, collection (Video D).
2. **Validate demand before building** (Video B).
   - **Off-platform:** Steam wishlists and sales, gameplay-video views on CrazyGames, TikTok and YouTube.
   - **On-platform:** search the fantasy on Roblox or a game database and sort by visits. Look for fantasies with demand but stale incumbents (the firefighter game at about 1K CCU since 2018), or fantasies covered only by roleplay games.
   - Steam hits with no Roblox version are, in his view, the easiest money. Be first.
3. **Confirm a gap.** The idea must be fresh, or nobody can be dominating that fantasy. Polished-but-generic games fail (Video B).
4. **Pick ONE reference game and ONE core player type in it.**
   - Learn why that player engages deeply (Doomspire Brickbattle movement tech) and what else they play (Video F).
   - In Video D's terms: pick a reference game and change about 20% of it.
5. **Define the Rule of One:** one player, one novel core mechanic, one core emotion (Video F).
   - Run the fantasy through the **bedtime test** (a 7-year-old falling asleep) so the idea is clickable (Video C).
   - The fantasy can also open a new audience. Examples: female players for Raise an Anomaly and Surf and Rescue (Video D).
6. **Change about 20% in the areas that matter**, mainly fantasy and unique mechanic (Videos B and D).
   - Stack more researched changes (tension type, level design, RNG placement) for a higher ceiling. Ride a Pet is the 40% example.
   - **Don't bolt on features from other archetypes** (Video F).
7. **Make every system readable.**
   - Borrow mechanics and UX already proven in top games, and copy their function rather than their look: HUD buttons, base lock doors, buy-1/buy-max, proven map layouts (Videos B and C).
   - Combine two proven ideas for a fresh one (Grow a Garden 2 layout plus BedWars sky islands).
8. **Design for mobile first** (about 80% of players).
   - Count taps and keep cognitive load low (Videos B, C, F).
   - Also test on **console**; those players play long and often (Video C).
9. **Build in socialization and clippability.**
   - The game should be about 10x more fun with friends.
   - Add interaction to the core loop, leaderboards, visible flexing, and moments a creator would clip (Video C).
   - **Caveat from Video F:** social or PvP features must suit the core player. Don't let PvP destroy builders' work.
10. **Juice the core loop:** a sound or visual response for every action (Video A).
11. **Onboarding (first 90 seconds)** (Videos A, C, E, F):
    - an opening cutscene or world-building that gives an emotional reason to care;
    - show, don't tell;
    - one mechanic at a time and **minimal or no UI**;
    - **no product prompts during onboarding**;
    - auto-equip items and pre-stock the inventory;
    - an exaggerated first "wow" moment;
    - teach only get thing → earn from thing → progress;
    - then "set them free";
    - win condition readable at once.
12. **Contextual tutorials later**, fired by backend triggers (a cash threshold, a full plot, running out of food) 5–10 minutes into the session (Video E).
13. **Progression balancing before launch** (Video E):
    - play on a **fresh alt** with a timestamped milestone log;
    - add **progression funnels** for every milestone;
    - pay 2–3 testers 1–2K Robux each for about 3-hour logs;
    - feed everything plus the reference game's progression to an AI to balance;
    - make sure there is **no wall in the first 5–10 minutes**.
14. **Monetization complete on day one** (Videos A and E):
    - a cheap starter pack;
    - stacking entry products (5 → 9 Robux …);
    - repeat-buy consumables (instant hatch, a 2x offline earnings prompt for 19 Robux);
    - three pack tiers (Starter / Pro / OP);
    - expensive whale passes and **truly scarce limiteds** (1,000 units at 1,000 Robux);
    - items for your audience demographics.
    - **Avoid:** cash packs, overpowered items that wreck the economy, and over-giving during admin abuse.
15. **Pre-launch QA and team** (Videos E and F):
    - a dedicated tester group of real target players, not only friends or fans (that's an echo chamber);
    - a published test place, because Studio doesn't show every live bug;
    - an art-style guide and AI-made reference images for contractors;
    - hire fast, fire faster.
16. **Ship fast.**
    - Trend games need to launch in days or a week (Video E).
    - Don't spend 6 months adding features before real players see the game (Video F).
    - Keep it stupid simple.
17. **Packaging and settings that match the loop** (Videos A, E, F):
    - Title and thumbnail drive QPTR.
    - Packaging must promise the actual core loop. "Raise" vs. "steal" caused Raise an Anomaly's funnel drop.
    - Packaging also selects your audience: "Boats Go Boom" attracted destruction kids.
    - Set the correct genre.
18. **Day one and live ops** (all videos):
    - **Watch:** the new-user first-session retention curve (7-day windows), funnels split by device, People Also Joined, the in-game feedback mailbox, the Creator Hub AI feedback summary, live player observation, and chat questions to players.
    - **Iterate daily** with the hypothesis loop: research (qualitative + quantitative + competitor) → hypothesis → ship → check → keep or revert.
    - Run **admin abuse events** and content updates for D7 and CCU peaks. His peaks of 60K and 20K both happened during admin abuse.
    - Watch every creator video about your game and lean into the moments they clip.
19. **Post-mortem every game, especially failures.** Understanding why a game failed matters more than understanding why one succeeded (Video F).

### B. Every number he gives

| Metric / figure | Value | Context | Video |
|---|---|---|---|
| New-user first-session retention @ 30 s | **95%** | Build a Base and Steal; "pretty good" | C (Jul 28) |
| New-user first-session retention @ 1 min | **87%** | same | C |
| New-user first-session retention @ 5 min | **65%** | same | C |
| Poor first-session retention (bad benchmark) | **20–30%** | games from Discord members; blamed on onboarding | C |
| D1, bad (on homepage recommendations at launch) | **6–8%** (6%, 8%, 7%) | Raise an Anomaly before the progression fix; "atrocious" | E (Oct 14) |
| D1 after progression overhaul | **peak ~16%** | Raise an Anomaly | E |
| D7 | no number | "a little cooked" (Hack a Business, A); "cooked" (Boats Go Boom, F); admits D7 is his weak spot | A, F |
| Average playtime, payer conversion, ARPPU | no numeric targets | qualitative fixes only | A |
| QPTR / "PTR" | no number | fixed via title and thumbnail; Boats Go Boom had "great PTR" | A, F |
| Bounce rate | **20% → 10%** | Boats Go Boom improvement; cutscenes are said to help bounce rate | F, C |
| ARPDAU | **~0.9–1.0 → ~2.0** | after whale sinks; back to ~2.0 after mobile shop UX fixes; "not bad for a sim" (units probably Robux) | E |
| First progression purchase rate (bad) | **~60%** bought first treadmill | fixed by making it cheaper | E |
| First plot upgrade rate (bad) | **26%** | first upgrade too expensive and unclear | E |
| Progression wall timing to avoid | **minutes 5–10** of the first session | Raise an Anomaly | E |
| Onboarding window | **first 90 seconds**: frictionless and emotionally investing | | C, E |
| Show the threat or goal | within the **first 5 seconds** | Escape Tsunami | C |
| Contextual tutorials | fire **~5–10 min** into the session | | E |
| Win condition (bad) | understood only after **15 min** | Boats Go Boom tester | F |
| Retention drop to investigate | steep drop at **~2:30** | Hack a Business example; use 7-day windows | A |
| Tester pay | **1,000–2,000 Robux** per tester for **~3 hrs**, **2–3 testers** | progression logs | E |
| Tutorial iterations | **7–9** | Build a Base and Steal | C |
| Starter / entry product prices | **5 Robux** (tier 1, **~61,000 sales**), then **9 Robux**, up to **~tier 12** | speed multiplier, Raise an Anomaly | E |
| Consumable offer | **2x offline earnings for 19 Robux** | Hack a Business; "drastically" raised payer conversion | A |
| Pack tiers | **3** (Starter / Pro / OP) | Hack a Business | A |
| Whale limited | **1,000 units @ 1,000 Robux**; #2 best-seller | Raise an Anomaly locust | E |
| Female share | **~50%** at peak | Raise an Anomaly | E |
| Mobile share | **~80%** of Roblox players; **~80%** of Boats Go Boom players | | B, F |
| Change vs. reference game → expected CCU | **≥20% → ~1–5K, maybe 5–10K CCU** | sims/tycoons | D |
| Change for 100K-class | **~40%**, several stacked innovations | Ride a Pet (?) | D |
| All five viral traits executed well | **≥10K CCU "guaranteed"** | | C |
| Build a Base and Steal | **33M visits, 60K peak CCU** (admin abuse), #81 Most Popular, #10 Up-and-Coming; would be **100–150K CCU** if mobile building were smoother (his estimate) | | C |
| Hack a Business | **~1K CCU peak** (expected 2K), **$6K USD/month** within **~2 weeks** of launch | | A |
| Raise an Anomaly | **~20K CCU peak** (admin abuse); claimed **$44K/mo**, actual lifetime **~$10–12K below** that; **235 CCU** about a month later | | E |
| Boats Go Boom | **6 months**, **~$20K**, **6K CCU peak**, then flop; 5–6 versions; frame rate **3–4x** after optimization | | F |
| Secure the Airport (not his) | **50–100 CCU → 38K CCU** after his June 14 tweet | | B |
| My Gaming Cafe (not his) | spotted at **~1K**, peaked **~15–20K CCU** | | B |
| Demand signal examples | **200K Steam wishlists** (unreleased airport game); **6.2M views** on a 4-year-old CrazyGames gameplay video; **10M Steam sales** → Roblox clones at **55K and 42K CCU** | | B |
| Firefighter gap | one game, **~1K CCU** steady since **2018**, **~225M visits** | | B |
| FPS revenue estimate | **3.8K CCU → $30–50K USD/month** depending on monetization | Bonk and Block (?) | B |
| Proven-mechanic reach (his figures) | Grow a Garden **35B visits**, Steal a Brainrot **70B**, BedWars **11.3B**, Doomspire **~1B**; Gage's games up to **~700M** | | B, F |
| Community proof | Build a Plane F-22 tutorial **143K likes**; Build a Boat (or Build a Plane) steady **8–9K CCU** for **1.5–2 years** | | C |
| Restock timer | **every 5 min** (Grow a Garden → Steal an Egg) | | D |
| Friction example | **~10 min** spent tapping buy-one on a single stat | Build or Get Robbed | B |
| Wasted spend | **$800** (unusable AI-made models), **$300** (scrapped map); **~8 modelers** churned | | E |
| Team speed | new builder delivered a full map in **~2 days**; a modeler promised 25 models and delivered 4 | | E |

### C. Principles that recur

1. **Derivative with a twist beats original.** Take what is proven, then change about 20% in the blocks that matter (B, D; refined in F to one reference game and one player type).
2. **Fantasy first.** A clear, clickable fantasy, expressed as a primary verb and passing the bedtime test, drives clicks and can unlock a new audience (C, D, F).
3. **Readability through proven mechanics.** Players already trained by Grow a Garden or Steal a Brainrot onboard themselves. Copy function, not style (B, C).
4. **Mobile is the battlefield.** Friction is "death by a thousand cuts". Two of his four games were limited by mobile complexity: Build a Base and Steal's voxel building and Boats Go Boom's control overload (B, C, F).
5. **Onboarding means emotional investment, not instructions.** Threat or wow in the first seconds, one mechanic at a time, contextual tutorials later, no early product spam (A, C, E).
6. **Measure everything with fine-grained funnels** (onboarding and progression), split by device. Pair them with qualitative data: watching players live, the feedback mailbox, chat interviews (A, C, E, F).
7. **Iterate with hypotheses.** One change at a time, checked against data and reverted if it fails (A, E).
8. **Social and clippable equals free virality** (C). It must fit the core player (F).
9. **Tension and FOMO:** chases, time pressure, restocks, scarcity (D, E).
10. **Monetize from day one with a ladder:** cheap stacked entry products → consumables → tiered packs → scarce whale items, while protecting the economy (A, E).
11. **Speed.** Trend games are a race (B, E). Long dev cycles without real-player feedback kill games (F).
12. **The producer owns the outcome.** Clear briefs, style guides, firing fast, protecting team culture (E, F).
13. **Admin abuse and live events drive peaks and D7** (A, C, E).

### D. What changed or contradicted over time

- **From "guaranteed" to "most games like this die."**
  - Jun–Sep: firefighter "almost guarantee" (B); five traits "guaranteed" ≥10K CCU (C); change 20% and "print" "every single time" (D).
  - Oct: his 20%-change game, Raise an Anomaly, was dead within about a month, and he is **leaving simulators** because they don't last and AI floods the market (E).
  - Nov: his innovative FPS passion project flopped at a 6K peak (F).
  - So the formula seems to produce **short-lived spikes, not lasting income**, by his own account.
- **Innovation dose.**
  - B and D: innovate meaningfully, and stack innovations for bigger hits. Bonk and Block wins by being fresh; the generic FPS loses.
  - F: Boats Go Boom stacked many innovations (boat building, motors, FPS, melee abilities, grapple, weather) and died of **feature bloat**.
  - The reconciliation in F: innovations must serve **one player type**. Amplify their core motivation (Grapple Sniper Arena) instead of adding systems for other archetypes.
- **Socialization vs. audience fit.**
  - C says make interaction part of the core loop and use PvP for session variety.
  - F shows PvP destroying creative builders' work and sweats farming casual kids.
  - So social and PvP design has to match the persona.
- **Feedback sources.**
  - B and E praise live playtesting, the little-cousin test, community testers who follow you, and testers recruited from his server.
  - F warns that community and friends' praise was an **echo chamber**.
  - The implied refinement: test with **real target-audience strangers** and trust behavior data over praise.
- **Ship speed.**
  - E (Oct): wishes they had tested more *before* launch rather than patching live.
  - F (Nov): the bigger mistake was taking 6 months; ship an MVP sooner.
  - Taken together: test early with real players, but don't keep building in private.
- **When to monetize.**
  - C: no packs or "2x money" offers during onboarding.
  - A: always have a cheap starter pack.
  - E: launch with full monetization, whales included.
  - These fit together: have the whole catalog live at launch, but keep it out of the first-90-second flow.
  - E also adds that some whale products and the cash packs may have hurt the economy, a caution not present earlier.
- **Packaging.**
  - A treats QPTR as purely title and thumbnail.
  - E and F add that packaging must **match the core loop** ("raise" vs. "steal" caused a funnel drop) and **chooses your audience** ("Boats Go Boom" drew destruction kids). Packaging is a design decision, not only marketing.
- **"Viral" keeps being redefined.** The "4 viral games in a row" title counts a 6K-peak flop. A Jul 28 video called Build a Base and Steal a top-100 game.
- **Small inconsistencies.**
  - D says a 20% change gets "5 to 10K" and also "1 to 5K, maybe 10K".
  - In C the captions mix up Build a Boat for Treasure and Build a Plane / Build a Base and Steal (for example, "I watch every creator video in our game" is captioned as Build a Boat).

### E. Launch tactics actually mentioned in these six (thin)

These six videos don't describe a paid-ads or day-one player plan. What they do mention:
- Being first to Roblox with an off-platform hit concept.
- Trend timing (launch by end of week).
- Getting picked up by **homepage recommendations**, which needs good D1 to keep.
- **Admin abuse events** for peaks.
- **Big YouTubers** (Caylus, Foltyn) playing the game.
- Strong packaging and QPTR.
- Setting the correct genre so the algorithm targets the right players.
- Playtests in his Discord.
- Daily updates after launch.

Look to the other videos for ad and sponsor mechanics.

---

## PART 3 — Credibility notes

**What you can check yourself**
- Public Roblox data: game names, visit counts, creation dates, current CCU, and peak-CCU history on third-party trackers. That covers Build a Base and Steal's 33M visits and 60K peak, Raise an Anomaly's ~20K peak and later decline, Boats Go Boom's 6K peak, Secure the Airport going from ~100 to 38K, and My Gaming Cafe's ~15–20K peak.
- His June 14 tweet predicting Secure the Airport (on his Twitter/X).
- Popular-game visit counts (Grow a Garden, Steal a Brainrot, BedWars, Doomspire). Treat his exact billions as approximate.
- Creator videos about the games (Caylus, Foltyn) and TikTok build tutorials (143K likes).

**What is self-reported (dashboard screenshots we can't see in captions)**
- Revenue: $6K/month, $44K/month, and the real lifetime figure.
- D1 values, the retention curve (95/87/65%), funnel percentages (60%, 26%), ARPDAU, product sales (61K), bounce rate, the ~50% female share, and dev costs ($20K, $800, $300).
- Steam wishlist counts aren't public unless a developer announces them, so the 200K figure is unverified. "10M sales" for Mecha Chameleon (?) is also unverified.
- His e-commerce background (CRO for 8–9-figure brands) is unverifiable from these videos.

**Signs of honesty**
- He corrected his own inflated "$44K/month" title.
- He made two post-mortems: Raise an Anomaly died in about a month, Boats Go Boom flopped.
- He admits his weak areas (D7, balancing) and that he has been doing this for about a year.
- He says he is "sometimes wrong" at predicting.

**Reasons for caution**
- **Survivorship bias.** The predictions he shows are the ones that hit. The Surf and Rescue (?) prediction was unresolved when he made it.
- **"Guaranteed" wording** (≥10K CCU, "every single time") is contradicted by his own later results.
- **Extrapolated revenue in titles**: one weekend projected into a monthly figure.
- **His role.** He is a producer/investor, not a coder, and much execution credit goes to partners (David, Gage, Scripted Eli, Peter). Results depend heavily on the partner developer.
- **Revenue and CCU estimates for other games** (e.g. Bonk and Block at $30–50K/month) are guesses.
- His advice changed direction within 5 months: sims → leave sims → an FPS passion project → simplicity and Rule of One. Treat any single video as a snapshot.

**Sales pitches and how they color the advice**
- These six videos contain **no explicit course pitch**. The funnel is his **Discord**: "Tizzy Town" server, "ask me in the Discord", "people in my Discord show me their graphs". Blaze is a "coach inside our community", which implies a coaching/community product with coaches.
- Discord members' bad metrics are used as cautionary examples, which positions him as the expert they come to for reviews.
- He promotes partners' Twitter accounts (David, Gage, Scripted Eli, Peter, Pob). This is mostly goodwill and recruiting.
- The "guaranteed / print money" framing and "I don't know how much more sauce I can give you" are channel hype that sells the community. The more sober later videos (E, F) are probably the more reliable guide.
- **Bottom line:** the tactical advice is concrete, standard and sensible industry practice. The tactical items are: funnels, fresh-alt playtests, contextual tutorials, mobile-first, proven mechanics, monetization ladders, hypothesis-driven updates, clear art briefs and Rule of One. The outcome promises are not reliable.
