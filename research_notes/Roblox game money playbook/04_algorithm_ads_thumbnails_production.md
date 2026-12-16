# 04 — Algorithm, Discovery, Sponsored Ads, Thumbnails & Production/Hiring (Tizzy RBLX)

Source: six auto-captioned videos from the YouTube channel "Tizzy RBLX" (@TizzyRBLX12), published May–June 2026. I read every transcript in full: about 18,200 words across six files. Everything below is my paraphrase. Quoted fragments are only a few words long. Where the captions seem to have misheard a name, I give my best reading and mark it **(?)**.

Note on timing: these notes were written in December 2026, and the videos are 6–7 months old. Roblox was still rolling out several systems he describes (Kids/Select accounts, the fast-track publishing option, the new home-recommendation metrics). Check the current Roblox Creator Docs before relying on any mechanic.

### Name and term readings used throughout
| Caption says | Best reading |
|---|---|
| "Farmer Die / Farmer Dyz / Farmer Dairy / Farm That I / Farmer Dai / Farmer D / Farmer Digger" | His earlier survival game, probably **"Farm or Die" (?)**. He refers to the same game every time. |
| "Baker Die" | Probably **"Bake or Die" (?)**, a survival game near 30K CCU |
| "Dead Meals Cook or Die" | Probably a "...Cook or Die" survival game (?) |
| "Steel of Brain Rot / Steal a Brain Rot" | **Steal a Brainrot** |
| "Grove Garden 2 / Grow Garden 2" | **Grow a Garden 2 (?)** |
| "Hack a Business / Hacker Business" | His current game in these videos. It was originally titled "Sell Your Data". |
| "Creator Xchange / creatorchange.io" | **Creator Exchange (creatorexchange.io) (?)**, a Roblox game-analytics and search site |
| "row thumbs" | **RoThumbs (?)**, an AI tool for Roblox thumbnails |
| "qptr.io" | qptr.io, a thumbnail preview tool his friend "Michael" built |
| "home wrecks / home wreck" | **home recs** (home recommendations) |
| "e-combat background" | **e-com** (e-commerce) background |
| "condo games" | Roblox "condo" games (sexual or predatory content) |
| "Sandy" (principal product manager) / "Benam" (VP of engineering) | Roblox staff in official Roblox Learn videos. Exact names are uncertain **(?)**. |
| "One Cool" | A top developer he spoke with who runs a four-person team **(?)** |
| "Derp" | A community member who tipped him off about the detail-page metric **(?)** |
| "X999 modded clones" | Low-effort "x999"/modded variants of popular games **(?)** |
| "bacon" / "acorn hair" | The default "Bacon Hair" avatar and the popular acorn-hairstyle avatar |

---

# PART 1 — Per-video notes

## 1. "The Roblox Algorithm Explained Like You're 5 Years Old" (2026-05-16, inWzxY26NXo)

**Core thesis:** Ads only buy the first batch of data. Roblox then ranks your game on its engagement stats, first against its whole genre and then against games that share its players. Running more ads won't get you into the home algorithm. Shipping updates that improve your weakest stat will.

### Traffic: the prerequisite
- You can't reach the algorithm without traffic. He names three sources:
  - **Roblox sponsored ads.** This is the most common route.
  - **Short-form video** (TikTok clips and YouTube Shorts showing what the game lets you do). This is the free option if you have no ad budget.
  - **Free UGC.** He says he knows nothing about this method and might research it later.
- A new game starts at zero visits. The usual path is to run ads to collect initial data.

### How he says the algorithm works (stages)
He says this comes from official Roblox documentation and screenshots. He insists Roblox is "radically transparent" because it profits when creators produce hits like Steal a Brainrot or Grow a Garden.
1. **Initial data from ad traffic.** Roblox reads soft signals from your first players: average play time, D1 and D7 retention, monetization (ARPPU, average revenue per paying user) and conversion rate. In his understanding, this is mostly the only time ad-traffic data feeds the algorithm. He hedges: "not always true".
2. **Classification.** Roblox works out the game's genre and what kind of players it attracts.
3. **Ranking against the genre as a whole.** Early on, your stats may all look green. Farm or Die (?) looked like this two days after launch, before it had any D7 data.
4. **Ranking against "experiences with similar players".** Once Roblox knows which other games your players also play, it benchmarks you against that direct competition. This is when your stats tend to drop.
- **Speed:** the faster you feed data at stage 3, the faster you reach the algorithm. His explanation for games that explode in 2–3 days: big studios can spend about **$10K in a day** to flood the system with data. He suspects they first optimise every stat in **beta mode** using ad traffic, then switch beta mode off.

### Beta mode
- A newer Roblox feature. While a game is in beta mode, Roblox's docs say it will **not appear in home recommendations**.
- He suggests using it to polish your stats on ad traffic before you let the algorithm judge you. He was doing this with his current game at the time.

### Ad traffic vs. home-recommendation traffic
- Ad players are **"cold traffic"**. Roblox ads optimise for the **cheapest** possible player, not the best-qualified one. That is why players can cost fractions of a cent, and why many look like bots standing in the lobby. Don't panic about weak early stats.
- Home-rec players are your target audience. They engage more, spend more, and have higher D1, D7 and play time.
- Roblox looks at which of the ad players actually engage, and uses those signals to rank you.

### Read the right benchmark (his callout of other YouTubers)
- In analytics, the benchmark selector can compare you to your **genre** or to **experiences with similar players**. YouTubers who show "mostly green" stats are usually showing the genre comparison. Against similar-player games, Farm or Die (?) looked much worse.
- Where to look: **Analytics → Acquisition → Home Recommendations**, then scroll down to the benchmarks. Don't rely on the Overview page.
- Metrics he lists on that tab:
  - QPTR (qualified play-through rate)
  - deep play-through rate (?)
  - 7-day playtime per user
  - 7-day play days per user
  - **intentional co-play**
- He thinks Farm or Die (?) was only still alive because its co-op design gave it intentional co-play far above benchmark. Its other stats, including monetization, were below benchmark.

### The farmers-market analogy
- Each genre on the home page is like a farmers market. The best stalls sit nearest the entrance and get the most eyeballs.
- He uses an example figure of 10,000 survival-genre players a day. Roblox shows them the best-stat games first. His examples, by approximate CCU:

  | Position | Game | Approx. CCU |
  |---|---|---|
  | 1st | 99 Nights in the Forest | — |
  | 2nd | Bake or Die (?) | ~30K |
  | 3rd | 100 Days at Sea | ~4K |

  The simulation genre (Steal a Brainrot, Grow a Garden, Kick a Lucky Block) has its own market.
- The market includes adjacent games with similar loops and mechanics, not just exact genre matches. His examples: a "survive 99 days from robots" game (?) with RPG elements, "Cook or Die" (?), his own game, Bake or Die (?), and Alien Ranch.
- **Sponsored ads are a separate market.** Running ads puts you in the ads market, not the home-recommendation market.
- It is mostly **winner-takes-all**. Farm or Die (?) peaked at **2K CCU** and then lost its players to competitors with better stats.

### His improvement loop
1. Run ads.
2. Look at your stats on the Home Recommendations benchmarks.
3. Roblox starts showing the game in the algorithm.
4. Find your **worst stat**. D1 is his example, since retention is the common weakness.
5. Ship a **meaningful update** aimed at that stat.
6. **Only now** run ads again. The point is to give Roblox fresh "initial data" so it can see the improvement and move you closer to the front.
7. Repeat for play time, D7 and so on.
- If you are already getting lots of algorithm traffic, you don't need to keep starting and stopping ads. Roblox keeps using the new organic data.
- **Rolling 7-day window:** Roblox uses the last 7 days of data. After a big update, don't expect stats or traffic to jump the next day.

### Do NOT
- Don't treat "just run more ads" as the fix for a dying game. He calls it mostly some of the worst advice going. Ads without stat-improving updates do nothing for your algorithm placement. He cites devs who spend around **$1,000 a month** on ads and still can't reach the algorithm.
- Don't judge your game by the Overview page or by the genre benchmark.
- Don't panic over bot-like ad players or poor early stats.
- Don't expect overnight results after an update (the 7-day window).

### Numbers in this video
$10K per day (his guess at big-studio spend); 2 days (age of Farm or Die (?) when its stats were all green); 2K CCU peak; Bake or Die (?) ~30K CCU; 100 Days at Sea ~4K CCU; 10,000 players (illustration); 7-day rolling window; $1K per month (wasted ad spend example); "fractions of cents" per ad player.

---

## 2. "BIG UPDATE! New Roblox Algorithm Changes June 2026" (2026-06-20, pu2o80prNV8)

**Core thesis:** Roblox replaced QPTR with two metrics, **Play-Through Rate** and **First-Play Bounce Rate**, and began tracking **D28**. This shifts the weight further toward engagement and quality and makes clickbait and clone games much less effective. Treat your game as a funnel, find the biggest leak, and ship updates or A/B tests aimed at that one stat.

### The new metrics (Analytics → Acquisition → Home Recs)
- **QPTR is deprecated.** It has been split into two metrics.
- **Play-Through Rate (PTR)** is the share of home impressions that turn into play sessions. In effect it is the old QPTR without the "qualified" part, so it behaves like a plain click-through measure.
- **First-Play Bounce Rate** is the share of players who leave within the **first 60 seconds**. There is also a bounce band for **61–180 seconds**.
  - It is a **negative** stat: lower is better. He says it is the only metric where Roblox's docs say higher values *reduce* home-recommendation exposure.
  - He says lots of people on Twitter get this backwards.
  - His own game's rate is about **20%**, which he calls too high. He suspects his title is slightly misleading.
- **Play days per user** isn't new, but **D28** is now measured alongside D1 and D7.
- **Play time per user** is average time on each play day and relates to retention.
- Roblox now explicitly ranks these engagement signals as what matters most for distribution. PTR and bounce rate are described as highly important.
- He sums it up as **engagement mostly outweighing monetization**, and says that is how Roblox's docs put it.
- Otherwise, in his reading, nothing has changed. Ranking takes the same amount of time as before.
- Roblox's stated aim, from a Roblox Learn video by a principal product manager "Sandy" (?), is to surface higher-quality games.

### The experience detail page (often ignored)
- The funnel runs: impression (thumbnail on the home page) → click → **experience detail page** → play or leave.
- Check **User detail page CTR** under Acquisition. It is the number of users who played from the detail page divided by the number who viewed it. He credits "Derp" (?) for pointing this out.
- Many devs leave this page almost empty. His fix:
  - Put your **best-performing thumbnails** (from ads or from home recs) in the page's image slots.
  - Make the images show **different aspects** of the gameplay rather than repeating one thumbnail. In his game, one image shows stealing data, another shows hacking, another shows the tycoon elements.

### What the change kills
- **Clickbait is dead.** He shows games titled like "mysterious game" that were really Steal a Brainrot clones, all at 0 CCU. He says they exploited how QPTR worked, and bounce rate now catches them.
- **Templates and clones**, including the "X999 modded clones" (?), are doomed. He also says they were never a good way to learn game design.
- If you build on an existing game, add a **meaningful twist to the core loop**. Hack a Business is openly inspired by **Oil Empire**, and he says playing both shows the twist.

### Funnel model (from Sandy's video, as he relays it)
The funnel runs from every player on Roblox down to your long-term players. Each stage leaks players, and his guess at what drives each stage is:

| Stage | What leaks here | What he thinks drives it |
|---|---|---|
| Home-rec impression → click (**PTR**) | People who see the game but don't click | **Packaging**: thumbnail and title. If the title is already good, just test new thumbnails. |
| Click → stays past 60 s (**bounce**) | People who leave almost immediately | A **mismatch** between what the title and thumbnail promise and what the first 60 seconds show. He notes some top devs now use intro cutscenes; Grow a Garden 2 (?) has a ~15-second one. |
| Returns next day (**D1**) | Confused or unconvinced new players | **Tutorial and onboarding** (first-time user experience) |
| Returns in days 2–7 (**D7**) | Players who run out of things to do | **Weekly events** ("admin abuse" events) and **enough content**, especially mechanics with deeper progression rather than more models |
| Returns in days 8–28 (**D28**) | Longer-term drop-off | He admits this is still a "question mark" for him. His guess is deeper progression mechanics. |

- **Hack a Business** takes about **2.5 hours** to complete. That is why he is shipping a large content update, including an **index** system and new ways to interact with existing models.

### How to win
- Find the **biggest bottleneck** in the funnel by checking each metric against the benchmark.
- Form a hypothesis about the cause and ship an update aimed at **one specific stat**.
- Break each metric down by **device type** and **traffic source**:
  - Funnels let you filter by device. His overall tutorial completion was **77%**.
  - Console completion had been around **30%**, which is how he found a console bug. It was dragging down the average.
- Use **Experiments** (Roblox's A/B testing). He says a Roblox VP of engineering, "Benam" (?), recommends it.
  - You can release an update to only a percentage of users and measure its effect on a chosen stat.
  - You can A/B test updates as well as thumbnails.
  - He admits he hadn't run one yet.
- He repeats his usual advice: read the data, analyse competitors and optimise step by step.

### Do NOT
- Don't misread bounce rate as a good thing.
- Don't make clickbait titles or thumbnails that the first minute doesn't deliver.
- Don't make template, clone or modded-clone games without a real twist on the core loop.
- Don't neglect the detail page.
- Don't add content for its own sake ("spamming more models"). Add things players can interact with in new ways.

### Numbers in this video
60 s (bounce window); 61–180 s (second bounce band); about 20% (his bounce rate); D1, D7 and the new D28; 15 s cutscene in Grow a Garden 2 (?); 77% tutorial completion; about 30% console completion before the bug fix; 2.5 hours to finish Hack a Business.

---

## 3. "Roblox's 500 Highly Engaged Players Update Explained Like You're 5" (2026-06-01, Rkgbcv6omPg)

**Core thesis:** Since **May 19, 2026**, a newly launched game is shown only to users aged **16+** until **500 "highly engaged players"** have visited it. Those are real accounts with recent spending on Roblox. The quickest way to clear that bar is to reach the home algorithm with modest ad spend, because home-rec traffic produces qualified players much faster than ad traffic. His game cleared it in **11 days for about $180**.

### What the update is and why
- Roblox is splitting into **Roblox Kids** and **Roblox Select** accounts. Previously every game was visible to all ages.
- His theory about the cause:
  - Bad actors pumped predatory "condo" games full of **bots** to push them into the algorithm.
  - Roblox faced lawsuits in the US and bans in some countries.
  - The gate is meant to stop bot-boosted games from reaching kids.
- He frames the update as good for child safety and tells frustrated developers to calm down.

### What the gate does
- His analogy is a nightclub bouncer. A game launched after May 19 can't be recommended to users **under 16** until it shows **real, highly engaged** players. Until then it is available only to the 16+ audience.
- **Common question: my game is for younger kids.** He says it doesn't matter. Roblox's FAQ says it is exploring a **fast-track option**:
  - a **pre-launch review**
  - a **higher upfront fee** than standard publishing
  - the fee is **recoupable** if the game meets community standards, like the existing refundable publishing fees
  - details promised before the global Kids/Select rollout

### Definition of a "highly engaged player" (from Roblox's docs, as he reads them)
- A **real-time multimodal moderation system** checks player engagement using **account age, play history and platform spend**. He calls it Roblox vibe-checking that your players aren't bots.
- A highly engaged player is a user who has made at least a **minimum purchase anywhere on Roblox in the last 60 days**. They **don't need to spend in your game**.
- Roblox keeps the exact thresholds (account age, play history, spend amount) private so bad actors can't reverse-engineer them.

### Ads and the 16+ gate
- Run ads with **Roblox's recommended targeting**. You don't need to target 16+ manually, because all ads are served to 16+ automatically.

### His data (Hack a Business, by context)
- Ads started **May 20, 2026** at **$16/day**. He passed 500 on about May 31, so the video is dated June 1.
  - That is **11 days** and roughly **$180** of ad spend. He says "around $100… $180"; 16 × 11 = $176.
- Traffic by then:
  - about **45K** visits from ads
  - only **950** plays from home recs
  - one chart day showed **25K** sponsored-ad plays and **0** home-rec plays
- How the count moved:
  - Days 1–4: very slow, only **10–20** of 500, with no home-rec traffic.
  - Once home-rec impressions started: roughly **50 → 80**.
  - Later: roughly **250**.
  - Then it went quickly as home-rec impressions grew.
- **Twitter anecdote 1:**
  - With mostly ad traffic, a dev needed **210K visits over 2 weeks** to reach **190**.
  - With more home recs and fewer ads, they reached **350** from **90K** new visits in **5 days**.
- **Twitter anecdote 2:** Another dev reached 500 within days of hitting the algorithm. They suggested home recs reach players who already play similar games, while ads reach broader traffic.
- His explanation: Roblox has a **bot problem**, and many ad plays are not engaged players.

### Myths he dispels
- **Can you reach the algorithm before clearing 500?** Yes. He did.
- **Do you need to target 16+ in ads?** No, it happens automatically.
- **Must the players spend in your game?** No. Spend anywhere on Roblox in the last 60 days counts.
- **Should you spend a fortune on ads?** Not necessarily. The best path to 500 is to reach the algorithm, using about $16/day.

### Cost framing
- Before the gate, he spent about **$100–120** to reach the algorithm. Farm or Die (?) took about **$200** when he first launched ads.
- So the 500 gate is at most slightly more expensive.
- If you can't afford about $180, **take commissions** (freelance Roblox work) to fund ads.

### Do NOT
- Don't believe Twitter rumours without checking the docs. He calls Roblox Twitter a misinformation echo chamber.
- Don't try to game the gate with bots. Bot traffic is exactly what it screens out.
- Don't over-spend on ads hoping to force the count up.

### Numbers in this video
May 19 (gate start); 16+; 500 highly engaged players; 60-day purchase lookback; May 20 (ads start); $16/day; 11 days; about $180; about 45K ad visits; 950 home-rec plays; 25K sponsored plays on one day; 10–20, 50–80 and about 250 (count progression); 210K visits over 2 weeks to reach 190; 90K visits over 5 days to reach 350; $100–120 and about $200 (earlier spend to reach the algorithm).

---

## 4. "Roblox Sponsored Ads Explained Like You're 5 Years Old" (2026-05-23, owMnhg3fn_M)

**Core thesis:** Ad performance starts with the **core fantasy**, set before you even build the game. A clear, kid-readable title plus a strong thumbnail more than doubled one game's ad CTR, from **1.54% to 3.27%**. The ad setup itself is simple: about $16/day on Roblox's recommended settings with 10–20 creatives, check the stats after 3 days, ship updates constantly, and stop when home-rec impressions exceed ad impressions.

### Step 0: Core fantasy (before ads, ideally before building)
- He defines core fantasy from a Google result. It is the basic emotional experience a game promises: the role you play, the actions you take and how it makes you feel. It is the main reason players are drawn to a title.
- **The lunch-table test:** imagine a fifth-grader describing the game to a friend.
  - "You hack big companies like McDonald's, Apple or Netflix and steal their info" sounds exciting.
  - "You collect data and sell it" doesn't.
- **Case study:**
  - A developer brought him a polished game called **"Sell Your Data"** with a **1.54% CTR**.
  - Diagnosis: weak core fantasy, and the word "data" is too abstract for kids.
  - He renamed it **"Hack a Business"**, and CTR rose to **3.27%**.

### Title rules and workflow
1. **Write at a third-grade reading level.** He checked words by Googling their reading level:
   - "data" came back as 4th–5th grade, so too hard
   - "corporation" came back as 4th–6th grade, so too hard
   - "business" came back as 3rd–4th grade, so OK
2. **Start with the title.** He calls this a hot take: title first, then thumbnail.
3. **Keyword research on Creator Exchange (?).** Search a keyword and check whether **several** games using it have high visit counts. One big game isn't enough evidence.
   - "data": nothing big. The best was a roleplay game (?).
   - "cyber" (thinking "Cybercrime Simulator"): visits of 2.6M, 440K, 2.6M, 8.6M and 4.1M. He found these meh.
   - He also considered cybersecurity, fraud and selling fake IDs, because the criminal fantasy is strong.
   - "hack": visits of 11.1M, 5M, 20M, 1.5M, 6M and 12.8M. That validated the fantasy for him. His own game shows up in the results.
4. **Title templates:**
   - verb + noun (Steal a Brainrot, Grow a Garden, Kick a Lucky Block)
   - **Be a [noun]** (Be a Nurse, Be a Firefighter, Be a Lucky Block)
   - **Escape the [noun]** (Escape the Tsunami, Escape the Zoo)
5. **What the best titles have:**
   - a strong, clear fantasy
   - a clear **emotional state**, so players know how the game will feel
   - an **implied challenge** (99 Nights in the Forest implies surviving 99 nights; Escape the Zoo implies escaping)
6. **Title and thumbnail work together.** Players see the image first, because the brain reads images first. The title then tells them what the image means, and the title is what carries the core fantasy.
- **Lucky Block examples:**
  - "Kick a Lucky Block" worked because kids love kicking things, which he links to the old recess game of kicking the can.
  - "Be a Lucky Block" was a new angle: being the block rather than opening or collecting it.

### Thumbnail process (brief)
- He combined two proven concepts in one AI prompt:
  - the computer-screen layout from **"Be a YouTuber"**'s thumbnail
  - the green Matrix-style ones-and-zeros look of hacker-genre thumbnails
- The resulting prompt asked for a company logo on the left and hacker visuals on the right.
- He promised a fuller thumbnail video, which became video 5.

### Ad setup (his exact recipe)
- Prepare **at least 10 thumbnails**, or **20** "if you really want to win". The more creative variety, the better.
- **Campaign settings:**
  - Select the game.
  - Audience: **All players (recommended)**. He picks whatever Roblox recommends.
  - Budget: **16 ad credits per day**, which equals about $16. Choose a **daily budget, not lifetime**. The screen showed a 25-credit balance.
  - Select **all** your creatives. Change nothing else.
- **Targeting:** he previously used advanced targeting with ages **18–24** to deal with the 16+ gate. He now says it isn't needed, because all-ages ads go to 16+ anyway.
- **Pay with Robux converted to ad credits** rather than USD. He says this saves a lot of money but gives no figures.
- **Minimum:** $16/day for **at least 3 days**. He prefers **a week**. If you can afford it, keep spending. If you can't, do commissions.

### Operating loop after launch
1. Stats take **about 3 days** to show up.
   - He complains that Roblox's data pipeline is slow: Shopify updates hourly, Roblox roughly every 3 days.
   - At recording he had spent **45 ad credits** and had **60** of the 500 highly engaged players. He told viewers not to panic.
2. Expect bad stats unless you're a top dev. **Start shipping updates the same day** the stats arrive.
3. Watch closely:
   - Play with live players.
   - Read feedback.
   - Check your funnel tracking.
4. Keep running ads and keep shipping updates.
5. **Has it reached the algorithm?**
   - If not, keep running ads.
   - If yes, stop **only once home-recommendation impressions exceed sponsored-ad impressions**. Check this under Acquisition → Impressions, last 7 days.
   - His example: sponsored impressions were close to **200,000** in 7 days, so he would turn ads off when home recs alone deliver about 200K.
   - He calls this rule "what I've been taught" and invites disagreement.
6. In his experience it usually takes **at least a week** of ads before the first home-rec impressions appear.
   - With good research, a good thumbnail, good QPTR and good stats, home impressions climb quickly and you can stop ads sooner.
- On the 16+ gate: the update was only **4 days** old, and he says nobody has enough data yet to judge it.

### Do NOT
- Don't overcomplicate ads. Don't touch advanced targeting or change Roblox's recommended defaults.
- Don't use a lifetime budget. Use a daily one.
- Don't pay in USD if you can use Robux.
- Don't use vague or advanced vocabulary in titles.
- Don't run only one or two creatives.
- Don't panic over slow data, including the 500-player counter.
- Don't stop ads just because you got some algorithm traffic. Wait until home recs outweigh ads.

### Things he does NOT give
No bid amounts, CPC, CPM or cost-per-play figures. The only ad metric he quantifies is CTR (1.54% → 3.27%), and the only budget number is $16/day.

### Numbers in this video
1.54% → 3.27% CTR; reading levels (data 4th–5th, corporation 4th–6th, business 3rd–4th; target 3rd); "cyber" visits 2.6M, 440K, 2.6M, 8.6M and 4.1M; "hack" visits 11.1M, 5M, 20M, 1.5M, 6M and 12.8M; 10 years in marketing (his claim); at least 10 thumbnails, ideally 20; $16/day or 16 ad credits; 25-credit balance on screen; at least 3 days, ideally 7; 18–24 (old targeting); Shopify hourly vs Roblox about every 3 days; 45 credits spent for 60 of 500 players; 3 days for stats to populate; about 200K sponsored impressions over 7 days (stop threshold example); at least a week before first home-rec impressions; 4 days since the gate launched.

---

## 5. "How I Make High Quality Roblox Thumbnails with AI" (2026-06-24, az7em1IoBhA)

**Core thesis:** Study top games' thumbnails, pull out the repeatable principles, and above all make the thumbnail show what the player will *feel*. Generate it with a Canva mockup plus an AI image tool, iterate many times, and check how it reads on mobile using qptr.io. Test 2–3 new thumbnails a week, because PTR always decays as impressions grow.

### Step 1: Study top thumbnails and find patterns
| Game | Principles he points out |
|---|---|
| Grow a Garden 2 (?) | Two characters. The scene shows the fantasy (growing a garden with huge fruit). Clear emotions: a Bacon character grins menacingly while stealing grapes from a sleeping player. **Teases the unique mechanic** in text ("steal at night"). A sequel has to say what's new; Grow a Garden 1 didn't need that text. |
| His Farm or Die (?) | Its top thumbnail also teased the unique mechanic in text ("cure the survivors"). |
| "Hide from the Villain" (?) | Clear emotion (a scary, deranged villain). **Implied challenge**. Here the *thumbnail* gives context to the *title*. Readable faces. |
| "Black Market Missile Empire" (?) | The scene shows a **power fantasy**: missiles launching from a player plot at other countries. Every player already understands the "plot/base" idea from Grow a Garden and Steal a Brainrot. |
| "Paint and Seek" (?) | Two characters, an outplaying fantasy, a readable face, and a crying acorn-hair character in the background. |
| "Car Flipper" | Simple and readable. **Teases the core loop** (buy → sell). |
| "Clean the Library" | One character doing a clear action. Uses the **proven red character from Rivals**. He admits he doesn't know why this game blew up. |

### Tool: qptr.io (free; made by his friend Michael)
- The most common mistake he sees is a thumbnail that looks fine on desktop, with text that can't be read on **mobile**.
- qptr.io lets you enter your game, upload a thumbnail and see it in a simulated Roblox home page on **mobile, desktop and console**. It also simulates **search** and **charts**, and works for **icons**.
- He says it isn't a paid sponsorship. He uses it all the time.

### Thumbnail concepts to test (test whole new concepts, not small tweaks)
- **Before/after** (noob vs pro). This suits tycoons.
- **First person.** It works for PvP games and also for any "Be a ___" game where the player takes on a role (nurse, firefighter, engineer).
- **Two-character scene.** His example is "One Tap" (?): readable faces, a very simple background, and strong colour contrast (yellow popping against the background).
- **One character plus a clear action.** His example (? "Rabbit"/unclear) shows a thief with a money bag and a gem in the background.

### Decay and testing cadence
- **PTR/QPTR almost always falls** as impressions grow, so keep your creative fresh.
- Hack a Business started at about **2.1 QPTR** (presumably 2.1%) before QPTR was deprecated. He notes qptr.io still uses the QPTR label.
- When he sees PTR falling, he tests a new thumbnail. He tests **at least 2–3 thumbnails per week**, and thinks most devs test too few.

### The most important rule
The thumbnail must show **what the player can expect to feel** while playing:
- **Noob vs pro tycoon base:** a sense of power and progression.
- **PvP sniper shot:** intensity and dominating others through skill.
- **Countdown timer:** anticipation.
- **A troll-faced player sniping an unsuspecting noob:** the fantasy of outplaying someone.

### Bonus rules
- Keep the background simple.
- Use one or two characters, sometimes three, rarely more. His exception: "Survive Zombie Arena" (?) uses three characters but still reads clearly thanks to bright colours, readable emotion and visible action (headshots, a laser gun).
- Use high colour contrast.
- Make facial expressions easy to read.
- **Bacon or noob characters usually perform best**, and acorn hair works well too. He presents this as common knowledge.

### His best thumbnail and how he came up with it
- His best thumbnail for Hack a Business had about **60 million impressions**. It shows the McDonald's arches being hacked, a stressed character and a smug hacker.
- **Concept research on Creator Exchange (?):**
  1. Filter to all games and sort by **visits**.
  2. Search the core verb ("hack"). Look at thumbnails, not icons.
  3. The top result was a "Grow a Hacker Business" (?) style game with about **62M visits**.
  4. Note the recurring visual themes: the **Anonymous mask** and **green hacker visuals**.
- His reasoning: the fantasy is hacking a *business*, and the **McDonald's golden arches** are the world's most recognisable business symbol.
- He thinks this thumbnail is a bit busy. He is testing a version with clearer emotion and larger text, and admits it "might flop".

### His AI workflow (newest Hack a Business thumbnail)
1. **Pick a concept.** He chose **before/after**.
2. **Build a rough mockup in Canva** from screenshots of his in-game assets.
3. **Give the mockup to an AI image generator.** He usually uses **RoThumbs (?)** but says many free tools work.
   - His prompt described a split thumbnail with McDonald's on a hill in the background and its logo clearly visible.
   - Servers and antennas sit in the foreground, with **purple files** flowing between McDonald's and the servers. The right side mirrors the left.
4. The first result was poor. He started a new chat and asked it to look like a real Roblox thumbnail, with **"Level 1"** on the left and **"Level 999"** on the right.
   - He borrowed the Level 1 / Level 999 idea from another game's thumbnail.
5. Still unhappy, he started **another new chat** with only the file icon as a reference image and a fuller prompt:
   - Left side: McDonald's on a hill, purple files flowing down to a few servers and antennas.
   - Right side: identical but with the **Apple Store**. He specified the tech company, "not the fruit".
   - The right side has many more, and more advanced, servers and antennas.
6. Refinements:
   - Colours: a clear blue sky and green grass for contrast, so the purple files stand out on the green.
   - Make the hill **shorter** to cut the brown, which was noisy on mobile.
   - Make the buildings and logos **much larger**. In the qptr.io mobile preview, the McDonald's arches were too small to read, though the Apple logo is still a little small.
   - Keep the text **off the buildings**, against the blue sky. The AI kept ignoring this, so he restarted with an edited prompt.
   - **Remove the clouds**, which added visual noise in the qptr.io preview.
   - **Add a Bacon character**. He then tried removing him, then re-adding him. The character faced the wrong way, so he started one more chat with a reference image.
7. **Check every version in qptr.io** on mobile, desktop and console.
- **Process rules:**
  - Start from a concept, then iterate repeatedly.
  - **Start a new chat** when the AI keeps getting something wrong.
  - Expect to spend **10–15 minutes per thumbnail**.
  - He has many finished thumbnails he hasn't tested yet.

### Do NOT
- Don't design only for desktop, especially small text.
- Don't make busy, noisy backgrounds (clouds, lots of brown).
- Don't let text cover the main subject.
- Don't test too few thumbnails, or only small variations. Test whole new concepts.
- Don't assume a thumbnail keeps performing. PTR decays.

### Numbers in this video
About 2.1 starting QPTR for Hack a Business; 2–3 thumbnails per week; 1–2 characters, sometimes 3; 60M impressions on his best thumbnail; about 62M visits for the top "hack" game; Level 1 / Level 999; 10–15 minutes per thumbnail.

---

## 6. "How to pump out high quality Roblox games FAST" (2026-05-26, 7tYPvXYlif8)

**Core thesis:** Ideas are cheap and execution is everything, and the biggest bottleneck is reliable talent. Build a reputation so good developers trust you, hire small "T-shaped" teams in your time zone, sign contracts with a clear statement of work, and build only the MVP core loop: art, builds and UI first, then programming. Use AI prototyping to iterate without slowing the programmer down. Launch as soon as the game is playable.

### Context and credentials he claims
- Top devs ship a new game **about every week**. Much of this video's process came from a conversation with a top developer, and the rest from money he lost on bad hires.
- He describes himself as a **producer/designer who can't code**. He says he used to run an e-commerce marketing agency, which taught him scoping, deadlines and project management. He says he is "not yet" a top Roblox dev.
- He says Roblox talent is often **young (around 14), unprofessional, prone to ghosting, late and lazy** because many have never run a business.

### Hiring sources
- **Twitter/X is the best place to hire.** You need to "LARP" a bit (play the part): post what you're working on, sound competent and build in public.
  - His bio says he is "sharing my learnings".
  - He got heavily criticised early on and tells viewers not to care.
- **YouTube is under-used** for hiring. He has hired very strong programmers through it.
- **Mutual connections.**
- **Reputation matters most.**
  - A top dev told him they won't hire anyone with fewer than **30 mutual connections on Discord**.
  - The two ways to build a reputation are to make a hit game or to post publicly on YouTube and Twitter. He recommends both.
  - Farm or Die (?) had about **3.5M visits** and was **still making money** at the time. He says that was enough credibility to hire with.
  - His YouTube channel has been very useful for hiring, because candidates can see he's serious.
- **Money alone doesn't work.**
  - Crypto and investor types have offered around **$30K** to make games. He warns that cash without reputation gets you burned.
  - His own first game cost **$4,000**, was poor and never launched. He thinks he overpaid.
- He says devs dismiss a young unknown who offers to hire "on percent" (revenue share) as unserious.

### Who to hire
- **T-shaped developers:** deep in one skill, with broad working ability in others.
  - A programmer who can also do UI, building or animation.
  - A builder who can also model and animate.
- Farm or Die (?) had a **two-person team**:
  - the programmer also did animations and UI
  - the builder also did modelling
- "One Cool" (?) went from a big team to a **four-person team**. Top devs run lean teams, and a big team isn't something to brag about.
- Hire people in the **same time zone** so handoffs happen within hours (scripter needs a model, modeller delivers the same day) and so teammates keep each other motivated by seeing progress.

### Hiring post and offer
- Post a short "looking to hire builder/modeller…" message.
  - With his following, one post got about **2.8K impressions**, and he hired someone **within the hour**.
- Make a **reasonable, market-rate offer**. Learn the going rates by asking mutual connections.
  - **He gives no actual rates.**
  - He doesn't mention Roblox's **Talent Hub** at all.

### Contracts and payment
- **Always sign a contract.** Walk away from anyone who won't.
- Contract payment terms:
  - **Paid on completion** is his preference. Devs only accept it if you have a trusted reputation, because scammers have spoiled trust in the space.
  - **50% upfront** is acceptable as a negotiated middle ground.
  - **100% upfront** is a disaster in his experience; the dev took about **2 weeks** to deliver.
- The contract should include a **Statement of Work (SOW)** listing every deliverable: every model, build, UI frame and system.
- **No scope creep.** You'll get new ideas mid-project. Hold them back, because adding work outside the agreement breeds resentment ("not what we agreed, not paid for this"). If you need new work, write a new contract.

### Pipeline: idea to launch
1. **Market research** to find the idea. He points to his other videos.
2. **Game design document (GDD):** what the game is, what players do, how they level up, the economy and the progression.
   - The GDD doubles as the project scope.
   - He feeds it to an AI and asks what the programmer specifically needs to build. That output becomes the programmer's SOW.
3. **Optional but recommended: an AI prototype before hiring.**
   - Find an idea and, within **a couple of hours**, use **Claude** to get it working in Roblox Studio with basic parts and free models.
   - This tests whether the core loop is fun.
4. **Trello board:**
   - one column per role (programmer, builder, UI, and so on)
   - break the GDD into specific cards (each system), with explicit details on each card
5. **How to communicate:**
   - Record **Loom** videos.
   - Attach reference pictures.
   - Link **reference games** that already have the system you want.
   - Or get on a call.
   - If the team builds the wrong thing, he says it's your communication that failed.
6. **Phase 1:** **models, builds and UI** for the core loop are finished **before** the programmer starts.
   - He learned this the hard way by hiring a scripter and a builder at the same time.
   - Programmers are more motivated when they arrive in a finished world rather than an empty place full of placeholder parts and free models.
7. **Phase 2:** the programmer brings the **core loop** to life.
   - **MVP** means the bare-bones game working: the core loop plus some progression.
   - This is not a full live-ops scope.
8. **Playtest it heavily.** Ideally get outside playtesters before going live, which he will cover later.
9. **Ready to launch?**
   - **Yes:** launch, start spending on ads and read the feedback. Beta mode is optional. He tells devs not to overthink and says live players give you data fastest.
   - **No:** download a **backup copy** of the place and tweak it yourself with AI until it feels right.
     - This skips slow back-and-forth with the programmer and respects the agreed scope.
     - After about **2–3 iteration cycles**, give the programmer a precise list of changes so the code is done properly and scales.
     - Then ask again whether it's ready, and repeat.

### Do NOT
- Don't pay 100% upfront.
- Don't work without a contract.
- Don't keep adding unpaid scope.
- Don't think money alone (investor cash) buys good talent.
- Don't build a big team.
- Don't put a programmer into an empty place.
- Don't hire across distant time zones.
- Don't overthink or over-polish before launch.
- Don't treat ideas or market research as the hard part.

### Numbers in this video
About 1 game per week (top devs); about 14 (typical age of developers); $4K (his first game, never launched); $30K (investor budgets); 30 mutual Discord connections (a top dev's hiring rule); 3.5M visits (Farm or Die (?)); a 2-person team (Farm or Die (?)); a 4-person team ("One Cool" (?)); 2.8K impressions and a hire within the hour; 50% upfront; about 2 weeks of delay after paying in full; a couple of hours for an AI prototype; 2–3 AI tweak cycles before going back to the programmer.

---

# PART 2 — Cross-video synthesis

## 2.1 Launch-and-discovery procedure (pre-launch to scaling)

1. **Choose a core fantasy before building anything.** (Ads video; thumbnail video)
   - Pass the lunch-table test: a kid can explain it in one exciting sentence.
   - Spell out the role, the actions and the feeling.
2. **Validate the keyword and fantasy on Creator Exchange (?).** (Ads video; thumbnail video)
   - Several games using the keyword should have millions of visits.
   - Look at how top games in that space portray the fantasy visually (props, symbols, colours).
3. **Write the title.** (Ads video)
   - Use third-grade vocabulary (check each word's reading level).
   - Use a verb+noun, "Be a ___" or "Escape the ___" template.
   - Make the emotion clear and imply a challenge.
4. **If borrowing a proven game, change the core loop meaningfully.** (June video)
   - No templates, clones, modded clones or "mysterious game" clickbait.
   - Bounce rate now punishes them.
5. **Scope and build an MVP.** (Production video)
   - Write the GDD, then have AI pull out the programmer's SOW.
   - Optionally build a Claude prototype in Studio first to check the core loop is fun.
   - Hire T-shaped devs in the same time zone through Twitter, YouTube and mutuals. Sign contracts, prefer pay-on-completion, and avoid scope creep.
   - Build art, builds and UI first, then programming.
   - MVP means the core loop plus some progression.
6. **Before launch, build the first 60 seconds and onboarding to match the packaging.** (June video)
   - Low bounce rate needs no gap between what the thumbnail promises and the opening. Consider a short intro cutscene.
   - D1 depends on the tutorial and first-time experience. Set up funnel tracking, such as tutorial-completion steps.
7. **Make packaging in bulk.** (Ads video; thumbnail video)
   - Make **10–20 thumbnails** across different concepts: before/after, first person, two-character scene, one character plus action.
   - Each should show what the player will feel. Use simple backgrounds, 1–2 readable characters, high contrast, and Bacon/noob/acorn characters. Tease the unique mechanic or core loop in short text.
   - Check every one on **qptr.io** for mobile, desktop and console.
   - Fill the **experience detail page** with your strongest thumbnails, each showing different gameplay.
8. **Optional: launch in beta mode** to improve stats on ad traffic without being judged by home recs. (Algorithm video; production video calls it optional)
   - See the contradiction in 2.4 #3: beta mode may slow the 500-player gate.
9. **Start sponsored ads.** (Ads video; 500 HEP video)
   - Pay with **Robux converted to ad credits**.
   - **16 credits (about $16) per day** on a **daily** budget.
   - **All players (recommended)** audience, all creatives selected, no advanced targeting. Ads reach 16+ users automatically.
   - Run at least **3 days**, ideally **7**.
10. **Wait about 3 days for stats.** (Ads video; algorithm video)
    - Ignore bot-like ad players; ads buy the cheapest players, not the best ones.
    - Read **Acquisition → Home Recommendations** benchmarks against **"experiences with similar players"**, not the genre or the Overview page.
11. **Find the biggest funnel leak and ship an update aimed at it the same day.** (June video; ads video)
    - Detail-page CTR → detail-page images
    - PTR → thumbnail and title
    - Bounce rate → mismatch between promise and opening
    - D1 → onboarding
    - D7 → content and weekly events
    - D28 → deeper progression
    - Break each metric down by **device** and **traffic source**.
    - Consider **Experiments** (A/B tests) for updates as well as thumbnails.
12. **Keep running ads and shipping updates until home-rec impressions appear.** (Ads video: about a week or more; 500 HEP video: they began after about 3–4 days)
    - The **500 highly engaged players** gate usually clears quickly once home recs begin. His took 11 days and about $180.
    - You can reach the algorithm before clearing 500.
13. **Stop ads once home-rec impressions exceed sponsored-ad impressions** over the last 7 days. (Ads video)
14. **Keep optimising.** (Thumbnail video; algorithm video)
    - Test **2–3 new thumbnails a week**, because PTR decays as impressions grow.
    - After each **meaningful** update, consider a fresh ad burst so Roblox gets new initial data. Never use ad bursts in place of updates.
    - Remember the **rolling 7-day window**: don't judge an update the next day.
15. **Scale.** (Production video; 500 HEP video)
    - Reinvest. Do commissions if you're short on ad money.
    - Build in public on Twitter and YouTube to make hiring easier.
    - Keep the team lean and ship the next MVP quickly. Top devs ship about weekly.

## 2.2 Every number, with its source

| # | Number | What it refers to | Source video (date) |
|---|---|---|---|
| 1 | Fractions of a cent | Cost per ad-acquired player (cheapest, unqualified) | Algorithm (05-16) |
| 2 | ~$10,000 in a day | His guess at what big studios spend to flood a new game with data | Algorithm (05-16) |
| 3 | 2 days | Farm or Die (?) age when stats were all green and D7 didn't exist yet | Algorithm (05-16) |
| 4 | 2K CCU | Farm or Die (?) peak before dying | Algorithm (05-16) |
| 5 | ~30K CCU | Bake or Die (?) | Algorithm (05-16) |
| 6 | ~4K CCU | 100 Days at Sea | Algorithm (05-16) |
| 7 | 10,000 players | Illustrative daily survival-genre audience in the farmers-market analogy | Algorithm (05-16) |
| 8 | 7-day rolling window | Data window Roblox uses for algorithm decisions | Algorithm (05-16) |
| 9 | $1,000/month | Ad spend by devs who still don't reach the algorithm (no stat-improving updates) | Algorithm (05-16) |
| 10 | 1.54% → 3.27% | Ad CTR before and after the "Sell Your Data" → "Hack a Business" rename plus new thumbnails | Ads (05-23) |
| 11 | 3rd grade | Target reading level for titles | Ads (05-23) |
| 12 | 4th–5th / 4th–6th / 3rd–4th | Reading levels of "data", "corporation" and "business" | Ads (05-23) |
| 13 | 2.6M, 440K, 2.6M, 8.6M, 4.1M | Visit counts of games using the keyword "cyber" | Ads (05-23) |
| 14 | 11.1M, 5M, 20M, 1.5M, 6M, 12.8M | Visit counts of games using the keyword "hack" | Ads (05-23) |
| 15 | 10 years | His claimed marketing experience | Ads (05-23) |
| 16 | ≥10, ideally 20 | Thumbnails to launch with ads | Ads (05-23) |
| 17 | $16/day = 16 ad credits/day | Minimum daily ad budget (daily, not lifetime) | Ads (05-23); 500 HEP (06-01) |
| 18 | 25 credits | Ad-credit balance on screen | Ads (05-23) |
| 19 | ≥3 days, ideally 7 | Minimum and preferred ad run before judging | Ads (05-23) |
| 20 | 18–24 | Age band he previously used in advanced targeting (no longer needed) | Ads (05-23) |
| 21 | Hourly vs ~3 days | Shopify vs Roblox data refresh (his complaint) | Ads (05-23) |
| 22 | 45 credits → 60 of 500 | His spend and highly-engaged-player count around day 3 | Ads (05-23) |
| 23 | 3 days | Time for stats to populate after starting ads | Ads (05-23) |
| 24 | ~200,000 | Sponsored-ad impressions over 7 days in his example. Stop ads when home recs alone match it. | Ads (05-23) |
| 25 | ≥1 week | Typical ad time before the first home-rec impressions | Ads (05-23) |
| 26 | 4 days | Age of the 16+ gate at recording | Ads (05-23) |
| 27 | May 19 (2026) | Date new games became 16+-only until they pass the gate | 500 HEP (06-01); Ads (05-23) |
| 28 | 500 | Highly engaged players needed to unlock under-16 audiences | 500 HEP (06-01) |
| 29 | 60 days | Lookback for "minimum purchase anywhere on Roblox" | 500 HEP (06-01) |
| 30 | 16+ | Audience before the gate clears; all ads automatically served to 16+ | 500 HEP (06-01) |
| 31 | May 20 → ~May 31 (11 days) | His ad run to clear 500 | 500 HEP (06-01) |
| 32 | ~$180 (≈$16 × 11) | Total ad spend to clear 500 | 500 HEP (06-01) |
| 33 | ~45K vs 950 | Visits from ads vs plays from home recs by the time he cleared 500 | 500 HEP (06-01) |
| 34 | 25K / 0 | Sponsored-ad plays vs home-rec plays on an early chart day | 500 HEP (06-01) |
| 35 | 10–20 → 50–80 → ~250 → 500 | Count progression: slow on ads alone, fast once home recs began | 500 HEP (06-01) |
| 36 | 210K visits / 2 weeks → 190 | Twitter dev, mostly ad traffic | 500 HEP (06-01) |
| 37 | 90K visits / 5 days → 350 | Same dev, after home recs started | 500 HEP (06-01) |
| 38 | $100–120; ~$200 | His typical spend to reach the algorithm before the gate; Farm or Die (?) at launch | 500 HEP (06-01) |
| 39 | ~1 game/week | Top devs' release pace | Production (05-26) |
| 40 | ~14 years old | Typical age of Roblox freelancers | Production (05-26) |
| 41 | $4,000 | His first game, never launched (overpaid) | Production (05-26) |
| 42 | $30K | Investor budgets offered | Production (05-26) |
| 43 | 30 | Mutual Discord connections a top dev requires before hiring | Production (05-26) |
| 44 | 3.5M visits | Farm or Die (?) lifetime, still earning on 05-26 | Production (05-26) |
| 45 | 2-person / 4-person | Farm or Die (?) team / "One Cool" (?) team | Production (05-26) |
| 46 | 2.8K impressions; under 1 hour | Reach of his hiring post; time to hire | Production (05-26) |
| 47 | 50% upfront / 100% upfront → ~2 weeks late | Payment terms he has tried | Production (05-26) |
| 48 | A couple of hours | Time to build a playable prototype with Claude | Production (05-26) |
| 49 | 2–3 cycles | AI tweak iterations before handing changes to the programmer | Production (05-26) |
| 50 | 60 s; 61–180 s | First-play bounce windows | June update (06-20) |
| 51 | ~20% | His bounce rate (too high) | June update (06-20) |
| 52 | D1 / D7 / D28 | Play-day retention points; D28 is newly tracked | June update (06-20) |
| 53 | ~15 s | Grow a Garden 2 (?) intro cutscene | June update (06-20) |
| 54 | 77%; ~30% | Overall tutorial completion; console completion before the bug fix | June update (06-20) |
| 55 | ~2.5 hours | Time to complete Hack a Business (D7 problem) | June update (06-20) |
| 56 | ~2.1 | Hack a Business starting QPTR (likely %) | Thumbnails (06-24) |
| 57 | 2–3 per week | Thumbnail test cadence | Thumbnails (06-24) |
| 58 | 1–2 (sometimes 3) | Characters per thumbnail | Thumbnails (06-24) |
| 59 | 60 million | Impressions on his best Hack a Business thumbnail | Thumbnails (06-24) |
| 60 | ~62 million | Visits of the top "hack" keyword game (Grow a Hacker Business (?)) | Thumbnails (06-24) |
| 61 | Level 1 / Level 999 | Before/after text concept | Thumbnails (06-24) |
| 62 | 10–15 minutes | Time he spends per AI thumbnail | Thumbnails (06-24) |

**Numbers he never gives:** ad bids, CPC, CPM, cost per visit, ad conversion rates, PTR or bounce targets, D1/D7/D28 benchmark targets, developer pay rates, revenue-share percentages, revenue figures for any game, or Talent Hub details.

## 2.3 Tools, websites and platform features mentioned

| Tool / feature | What he uses it for | Video(s) |
|---|---|---|
| **Roblox Analytics → Acquisition → Home Recommendations** | Engagement metrics and **benchmarks** (genre vs **"experiences with similar players"**): QPTR (now PTR), first-play bounce rate, deep play-through (?), 7-day playtime and play days, intentional co-play, play days including D28 | Algorithm; June |
| **Acquisition → Impressions by source** | Compare sponsored-ad vs home-rec impressions to decide when to stop ads | Ads; 500 HEP |
| **User detail page CTR** (Acquisition) | Measures how well the detail page converts viewers into players | June |
| **Funnels** (e.g., tutorial completion) | Find the drop-off. Filter by **device** and **traffic source**. | June; Ads |
| **Experiments** (A/B tests) | Release an update to a share of users and measure its effect on a stat | June |
| **Beta mode** | Keeps a game out of home recs while you optimise on ad traffic | Algorithm; Production |
| **Sponsored ads manager** | Campaigns: All players (recommended), daily budget, multiple creatives | Ads; 500 HEP |
| **Robux → ad credits** | Funding ads more cheaply than paying in USD (his claim) | Ads |
| **Experience detail page images** | Extra conversion step: post top thumbnails showing varied gameplay | June |
| **Roblox Creator Docs / FAQ; Roblox Learn videos** | Source of his claims (algorithm docs, 500-player FAQ, Sandy (?) and Benam (?) videos) | All |
| **Roblox Kids / Roblox Select accounts; fast-track publishing** | The age-split system behind the 500 gate; a planned paid, refundable pre-launch review | 500 HEP |
| **Creator Exchange (creatorexchange.io) (?)** | Keyword research. Sort by visits, search a verb, check several games' visits, study their thumbnails. | Ads; Thumbnails |
| **Google search** | Checking a word's reading level; looking up definitions (core fantasy, T-shaped employee) | Ads; Production |
| **qptr.io** (free; by his friend Michael) | Preview thumbnails and icons in a simulated Roblox home, search and charts view on mobile, desktop and console | Thumbnails |
| **Canva** | Rough thumbnail mockup from in-game asset screenshots | Thumbnails |
| **RoThumbs (?)** (and "tons of free" AI image tools) | Generating and iterating thumbnails through chat prompts | Thumbnails; Ads |
| **Claude** (AI) | Building a playable prototype in Studio with parts and free models before hiring. Also used (as "AI") to pull a programmer SOW from the GDD and to tweak backup copies. | Production |
| **Roblox Studio** | Prototyping and the backup-copy workflow | Production |
| **Trello** | Task board with a column per role and a card per system | Production |
| **Loom** | Video briefs for developers | Production |
| **Twitter/X** | Hiring posts, building reputation, community data (and misinformation) | Production; 500 HEP; June |
| **YouTube** | Hiring channel and reputation; Shorts as free traffic | Production; Algorithm |
| **TikTok** | Free short-form traffic to a game | Algorithm |
| **Discord** | Mutual-connection vetting; **his own server** (pitched) | Production; Ads |
| **"Free UGC" method** | A traffic source he names but admits he knows nothing about | Algorithm |
| Shopify | Comparison only (hourly data refresh vs Roblox's slow pipeline) | Ads |

## 2.4 Contradictions, tensions and changes over time

1. **QPTR → PTR plus bounce rate.**
   - The May videos (algorithm, ads) describe QPTR.
   - On 06-20 he reports QPTR deprecated and split into PTR and first-play bounce rate.
   - On 06-24 he still talks about "QPTR", partly because qptr.io keeps that label.
   - Treat any QPTR advice as advice about **PTR plus bounce rate** together.
2. **What ads are for.**
   - Algorithm video (05-16): ads mostly feed initial data, and "just run more ads" is bad advice.
   - Ads video (05-23): keep running ads until home-rec impressions overtake ad impressions.
   - These fit together if ads always run **alongside stat-improving updates**, but the two videos stress different things.
   - He promised a "caveat" about Roblox using ad data but never clearly spelled it out. The closest he gets is running ads again after a meaningful update.
3. **Beta mode.**
   - Recommended in the algorithm video.
   - Called optional, with questions deferred, in the production video.
   - Not mentioned in the ads or 500 HEP videos.
   - My inference, which he doesn't address: beta mode blocks home recs, and the 500 HEP video says home recs clear the 500 gate much faster. Staying in beta mode could therefore make the gate slower and more expensive.
4. **When home recs start.** The ads video says it usually takes at least a week of ads. The 500 HEP chart shows home-rec impressions starting after about 3–4 days.
5. **Early 500-player count.**
   - On 05-23 he reported **60** of 500 after 45 credits, about 3 days in.
   - On 06-01 he said the first 3–4 days produced only **10–20**.
   - The numbers don't match. It could be dashboard lag, or simply memory.
6. **Monetization's weight.** The algorithm video lists ARPPU and conversion among the signals. The June video says engagement now mostly outweighs monetization.
7. **Which gives context to which.** The ads video says the title explains the thumbnail. The thumbnail video shows a case where the thumbnail explains the title. Really they work in both directions.
8. **Farm or Die (?) over time.**
   - Barely surviving on co-play (05-16).
   - About 3.5M visits and still making money (05-26).
   - "Destroyed" by the new algorithm because of poor retention (06-20).
   - "RIP" (06-24).
   - The one completed case study in these videos ends in decline.
9. **Clones vs borrowing.**
   - He warns against templates and clones.
   - Yet Hack a Business is openly inspired by Oil Empire, and its thumbnails remix "Be a YouTuber", hacker-genre imagery and a Level 1/Level 999 concept.
   - His line: borrow proven *concepts*, but change the *core loop* meaningfully.
10. **"18+" vs "16+".** In the ads video he once says 18+ when he means the 16+ gate.
11. **Data lag.** "3 days for stats" (ads video), the "7-day rolling window" (algorithm video) and "Roblox's pipeline updates about every 3 days" are separate claims. Together they mean you need about a week before judging any change.
12. **Who owns Hack a Business.**
    - In the ads video it is a game "a guy" brought him, which he retitled.
    - Later he calls it "our game" and reports its stats as his.
    - It is probably a partnership, but this is never explained.
13. **Spending.** The 500 HEP video says the gate barely raises costs ($180 vs $100–200 before). The algorithm video says big studios win by spending $10K a day. The cheap route works but is slower.

---

# PART 3 — Credibility notes

### Checkable against official Roblox sources (he says he's reading docs; verify the current versions)
- Beta mode excludes a game from home recommendations.
- Analytics benchmarks against "experiences with similar players" and against the genre.
- QPTR deprecated and replaced by PTR and first-play bounce rate. Bounce rate is the one metric where higher values reduce exposure. The 60-second and 61–180-second bands.
- D28 play-days tracking.
- The definition of User detail page CTR.
- The 500 highly-engaged-player gate:
  - new experiences limited to 16+ from May 19, 2026
  - the definition (minimum purchase anywhere on Roblox in the last 60 days; account age, play history and spend reviewed by a real-time multimodal moderation system)
  - the planned fast-track pre-launch review with a higher, recoupable fee
  - It was described as "exploring" in June 2026 and may have shipped or changed by December 2026.
- The Experiments (A/B testing) feature.
- That ads under all-ages targeting are served to 16+ users.
- Robux-to-ad-credit conversion.
- The statements attributed to "Sandy" (?) and "Benam" (?) in Roblox Learn videos.

### Self-reported, single-case and unverifiable
- **1.54% → 3.27% CTR.**
  - One campaign, with title and thumbnails changed together.
  - No spend size, impression count or time window given.
  - It's impossible to tell what caused the improvement.
- **$180 and 11 days to clear 500.** One game, one ad budget, with an unclear contribution from organic traffic.
- **The other numbers:**
  - 45K ad visits and 950 home-rec plays
  - 60M thumbnail impressions
  - 77% tutorial completion and the console bug
  - 20% bounce rate and 2.1 QPTR
  - Farm or Die (?) at 2K CCU and 3.5M visits
  - the hire within the hour
- His backstory (10 years in marketing, an e-commerce agency) can't be verified from these videos.
- **His track record, as he states it:** not a top dev and can't code. His one older game peaked at 2K CCU and then declined. Hack a Business was newly launched when these videos were made. His advice comes from a mid-tier operator, much of it relayed from unnamed top devs and "what I've been taught".

### Anecdotal
- Twitter screenshots: 210K visits → 190, 90K visits → 350, and "500 within days of hitting the algorithm".
- The "One Cool" (?) four-person team and the top dev's 30-mutual-connections rule.

### Speculative or his own theory (he often hedges with "from my understanding")
- The staged model: initial ad data, then genre ranking, then similar-player ranking. The farmers-market ordering is a simplification.
- That ad-traffic data is used mainly at the start.
- Big studios spend about $10K a day and pre-optimise in beta mode.
- That bot-boosted condo games are the root cause of the 500 gate. Roblox's stated reason is safety; the bot detail is his inference.
- **What drives each stage:** D7 from weekly events and content volume, D28 from deeper progression (he admits it's a "question mark"), and cutscenes lowering bounce.
- Bacon, noob and acorn characters "usually perform best".
- Robux being cheaper than USD for ads. No numbers given.
- The **stop rule** (stop ads when home recs exceed ad impressions) and the $16/day minimum are rules he was taught, not things he tested.
- **Third-grade reading level via Google's "reading level of word X".** A crude heuristic.
- Creator Exchange visit counts as proof a fantasy works. The counts show the fantasy existed, not that his version will work.

### Sales pitches and how they colour the advice
- **His Discord server:**
  - Pitched several times in the ads video.
  - He says deeper funnel analysis is there and that new strategies go to Discord first.
  - That gives him a reason to keep the YouTube versions simple and leave depth for the community.
- **Twitter follow** (500 HEP video) and **building in public** (production video). Personal branding is part of both his advice and his business model; he admits it is "LARPing".
- **qptr.io:** he says it isn't a paid sponsorship, but it was made by **his friend** Michael. That is a mild relationship bias, though the tool is free.
- **RoThumbs (?):** his usual AI tool. He gives no disclosure either way and says free alternatives exist.
- **Creator Exchange (?):** used throughout with no disclosure.
- **No paid course or affiliate link** is pitched in these six videos.
- **Engagement-bait framing:** lines like "this might piss people off" and "let's have an argument in the comments" help his reach, so expect deliberately confident claims.
- **"Do commissions to fund ads":** consistent with his cheap-entry framing ($16/day), which makes the playbook seem accessible to his young audience. Larger competitors (the $10K-a-day studios) play a different game.

### Bottom line on reliability
- The **platform-mechanics claims** are the most reliable parts, because they can be checked against Roblox docs and analytics UI:
  - the new metrics
  - the 500 gate definition
  - beta mode, Experiments and the benchmarks
- The **operating heuristics** are cheap, sensible and low-risk to try, but are backed by about one game each:
  - $16/day for 3–7 days with 10–20 creatives
  - stop when home recs exceed ads
  - test 2–3 thumbnails a week
  - one update per weak stat
- The **causal theories** are educated guesses:
  - what drives D7 and D28
  - why the gate exists
  - how ranking stages work
