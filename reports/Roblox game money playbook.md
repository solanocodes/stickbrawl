# Roblox Game Money Playbook: what to do, starting today, to earn real money from a game you build in Roblox Studio

*Written 2026-12-16 for a first-time developer who will build in Roblox Studio with Claude writing the Luau. Built from five research notes in `research_notes/Roblox game money playbook/`: files 01–04 digest all 24 videos of the YouTube channel Tizzy RBLX, and file 05 collects official Roblox facts as of December 2026.*

**How to read the citations.** [02-E] means notes file 02, video E. Appendix A lists every video's title and date. [05 §5.2] means file 05, section 5.2; the Roblox doc and DevForum links are in the tables below and in that file. "He" or "his" means the YouTuber. "Official" means Roblox docs, the DevForum or investor letters as collected in file 05. **Where the two conflict, the official fact wins, and the conflict is marked "Correction."** Numbers marked [derived] are arithmetic on figures in the notes, not something anyone stated.

**Who the YouTuber is.** By his own account he is a producer and investor who does not code. He partners with developers for a share of their games, and he started on Roblox in about September 2025 [02 intro, 03-2, 03-4]. His two biggest earners were co-owned with experienced developers. The third, which he designed and staffed himself, was dead within about a month. Treat his tactics as useful field notes and his income figures as best-case snapshots.

**Time estimates** in the phase headings are my planning estimates, not figures from the sources, unless a citation is attached.

**Contents**
1. One-screen summary, followed by a table of **Corrections** to the YouTuber's advice
2. Phase-by-phase playbook:
   - Phase 0: Setup
   - Phase 1: Idea
   - Phase 2: Design
   - Phase 3: Build
   - Phase 4: Packaging
   - Phase 5: Launch
   - Phase 6: Metrics loop
   - Phase 7: Monetization
   - Phase 8: Live ops
   - Phase 9: Scaling
3. Compliance and originality checklist
4. Key numbers
5. First 30 days
6. Open questions

Appendix A is the source key; Appendix B is a glossary.

---

## 1. One-screen summary

### The whole plan in 10 steps

1. **Set up your accounts this week (Phase 0).** Verify your email, turn on 2FA and complete an age check. If you are 18+, verify your government ID. Set up DevEx (or Roblox Wallet, if you are a U.S. adult). Connect Claude to Studio through Studio's built-in MCP server or the Assistant. Choose now how you will unlock under-16 players: a 1,000-Robux refundable fee, or Roblox Plus held for two consecutive months.
2. **Collect 10–20 candidate ideas in 3–5 days (Phase 1).** Look for rising Roblox games with high CCU for their visit count, and for off-platform proof such as itch.io, web-game portals, Steam, TikTok challenges and "where can I play this?" comments.
3. **Pick one idea that passes the rule (Phase 1).** The rule is a proven loop, one meaningful twist and one target player, in a genre you can build with AI. Good fits are a simple tycoon or incremental, a "Be a ___" job fantasy, a quiz or minigame, or an obby. Reject anything that depends on someone else's assets, names or code.
4. **Write a one-page design (Phase 2).** Give it a one-verb fantasy and a core loop of get the thing, earn from it, upgrade to get more. Onboarding should deliver the title's promise in about 30 seconds and finish within 90. Avoid any progression wall at minutes 5–10, show other players' progress, design mobile-first, and set avatars to R15 only.
5. **Build a minimum playable version in about 2 weeks with Claude (Phase 3).** It needs saving, the core loop, onboarding with analytics funnel steps, a shop, a leaderboard and an in-game feedback box. Test on a fresh account, on a phone, and with 2–3 paid testers.
6. **Package it (Phase 4).** Use a proven title formula in words a third-grader knows. Make 10 original thumbnails and check them at phone size. Keep at least 2 thumbnails active so Roblox's thumbnail personalization can pick winners, and fill the details page.
7. **Launch publicly with small ads (Phase 5).** His recipe is about $16 a day for 7–11 days. Ads bring real players to learn from and help Roblox start considering your game, but **they do not raise your ranking**. Track the Highly Engaged Player count that unlocks under-16 players. **It is 100 now, not 500.**
8. **Run a weekly metrics loop (Phase 6).** Find the biggest leak among play-through rate, first-play bounce, play days and playtime. Ship one targeted change, measure it over the right window, then keep or revert it. Patch bugs daily, separately.
9. **Monetize from day one, but never in the first 90 seconds (Phase 7).** Offer cheap stacking consumables, "2x" and skip consumables, three-tier packs, a limited whale item with a real cap, paid private servers and a Roblox Plus prompt. Stay R15-only to earn the U.S. 18+ rate. Skip paid random items unless you implement odds disclosure and regional alternatives.
10. **Keep it alive or move on (Phases 8–9).** Ship a weekly Saturday update or event. After about a month, if the core signals will not move, start game #2 with your own reusable systems in a new, researched market.

### What to realistically expect

| What you will hear | What it actually is |
|---|---|
| "$131,230/mo" and "$119,300/mo" (*Build a Base and Steal*) [03-4, 03-5] | His Robux from a single **72-hour window × $0.0035 × 10**, taken near the peak (38K CCU peak). The game was co-owned with a developer whose games reached about 700M visits, plus freelancers and ads. The figure is before partner splits, contractors, ad spend and tax. |
| "$44,052/mo" (*Raise an Anomaly*) [03-6, 02-E] | Same method. About a month later the game was "pretty much dead" at 235 CCU. He later said its **whole lifetime** income came in about $10–12K **short of** that single "month". |
| "$6K/mo, then $28,910/mo" (*Hack a Business*) [02-A, 03-1, 03-2] | Same method. Co-owned with a developer who updated daily. |
| "$500–800/mo, passive" (his first game, probably *Farm or Die*) [01-A] | Self-reported; he showed one DevEx payout of about $670. In another video he says it **cost $12K and returned about $3K** [03-4]. By June he described it as dead [04-2, 04-5]. |
| Flops he disclosed [03-4, 02-F] | A $4,000 Upwork game, a $600 template game and an AI-built trend game all flopped. *Boats Go Boom* took 6 months and about $20K, peaked at 6K CCU, then fell off. |
| Third-party estimates for others' games [01-B] | An AI-built quiz game was estimated at about $750–800/mo and a carpet-cleaning sim at about $4K/mo. These come from a revenue-estimate site that he says can be off by about 2x. |

**How his "$X/mo" figures are computed [derived, 03].** He multiplies Robux earned in the last 72 hours by $0.0035, then by 10. Four problems follow:
- One 72-hour window, often a weekend, is stretched into a month.
- The DevEx rate is out of date. It has been $0.0038 since 2025-09-05, and $0.0054 on qualifying U.S. 18+ purchases [05 §1].
- It is the game's gross after Roblox's 30% fee, not his take-home.
- He shows dashboard screenshots, not payouts.

**What is typical.** Roblox publishes no median creator income; file 05 found none. The official data says:
- The top 1,000 creators averaged $1.3M each in 2025.
- About 40% of the weekly top-100 Recommended For You (RFY) games were created in the previous three months, so new games do break in.
- In Q3 2026, daily users (138M, −9%), bookings (−12%) and monthly unique payers (30M, −16%) were all down year over year [05 §5.3, §9].

His own record is a mix of short spikes and flops. He left simulators because they last about a month [02-E]. **Plan for game #1 to earn little or nothing and to teach you the loop.** Set milestones you control:
1. Ship.
2. Unlock under-16 players with 100 Highly Engaged Player plays.
3. Make your first sale.
4. Reach 30,000 Earned Robux, the DevEx minimum, worth about $114 at the standard rate [05 §1.1].

### Rough starting budget

| Item | Cost | Needed? | Source |
|---|---|---|---|
| Roblox Studio, publishing for players 16+, analytics | $0 | Yes | [05 §7.2] |
| Unlocking under-16 players | **1,000 Robux, refundable**, per game; *or* Roblox Plus ($4.99/mo) held for 2 consecutive months | To reach Kids and Select accounts | [05 §7.2, §2.1] |
| Sponsored ads | **About $112–$180**: his $16/day for 7–11 days | Strongly recommended | [04-3, 04-4]. The official minimum is unconfirmed; an API example shows $5 [05 §4.1] |
| Paid testers | 2–3 testers × 1,000–2,000 Robux = **2,000–6,000 Robux** | Recommended | [02-E] |
| AI assistant | Your Claude plan or API usage. Studio's Assistant accepts your own Anthropic key. | Yes | [05 §8]; the price isn't in the notes |
| Thumbnail tools | Free tiers (Canva, AI image tools; he says qptr.io is free) | Yes | [04-5] |
| Contractors (optional) | No market rates in the notes. His data points: a $300 map that was scrapped, $800 of unusable models, and $1,500/mo per full-time hire, which he says was overpaying. | No | [02-E, 03-4] |
| **Lean total** | **About $125–$200 cash, plus about 3,000–7,000 Robux (the fee is refundable), plus your AI plan** [derived] | | |

The notes don't include Roblox's retail Robux prices. U.S. Wallet users can buy Robux at $0.0038 each, up to 30,000 a month [05 §1.3].

---

## Corrections: where the YouTuber's advice is outdated or wrong (read before any phase)

Read this table before you follow any tactic from the videos. Most of his videos date from May to September 2026, and Roblox changed several systems during and after them.

| # | His claim | Official fact (December 2026) | What it means for you | Source |
|---|---|---|---|---|
| 1 | DevEx pays $0.0035 per Robux. All his dollar figures use it. [03, 01-B] | **$0.0038** per Earned Robux since 2025-09-05. **$0.0054** on qualifying purchases by age-checked U.S. 18+ players in eligible R15-only games, live since 2026-06-08. $0.0035 applies only to Robux earned before 2025-09-05. | His USD figures are about 8.5% low on the rate alone. The ×10 extrapolation from 72 hours distorts them far more. | [05 §1.1–1.2]; [DevForum](https://devforum.roblox.com/t/increasing-devex-creators-will-now-earn-85-more/3920159), [18+ rate doc](https://create.roblox.com/docs/production/monetization/18-plus-devex-rate) |
| 2 | A new game can't reach under-16 players until **500 Highly Engaged Players** have visited it. [04-3] | This is the **evaluation bar for Roblox Kids (ages 5–8) and Select (ages 9–15) eligibility**, not a recommendation threshold. It fell from 500 to 250 on 2026-08-19, then to **100 unique Highly Engaged Player plays in 60 days**, with the rollout starting 2026-11-19 and the docs now saying 100. You also need ID or facial verification, 2FA, the full content questionnaire, and either the 1,000-Robux refundable fee or two months of Plus or Premium. The "fast track" he mentioned now exists as **Expedited Review**: 50,000 Robux, refundable, and it skips the player bar. | Check your game's **Manage Audience** page for the live bar. Finish the other all-ages requirements before launch. | [05 §5.4, §7.2]; [Kids and Select doc](https://create.roblox.com/docs/production/publishing/kids-and-select) |
| 3 | Ad players supply the "initial data" Roblox ranks you on, so run ads again after an update so Roblox sees the improvement. [04-1] | Roblox's FAQ says running ads **does not affect how your game ranks** in Recommended For You. Players acquired through ads are **excluded** from ranking signals, even if they later return through Home. Ads can speed up *retrieval*, the stage that decides which games are considered for a player. Home impressions may dip after an ad run; Roblox says this is **not a penalty**. | Use ads to get real players to watch and learn from, to get your game considered, and to clear the Highly Engaged Player bar. Never use them to "fix" your stats. | [05 §4.1, §5.1]; [Discovery FAQ](https://create.roblox.com/docs/discovery-faq) |
| 4 | QPTR (qualified play-through rate) is the packaging metric. [02-A, 04-1, 04-5] | QPTR was **removed** from recommendation ranking in June 2026 and replaced by **play-through rate (PTR)** and **first-play bounce rate**. QPTR still drives thumbnail personalization, and Roblox may switch that to PTR as well. He reported the change himself in [04-2]. | Judge your packaging on PTR and bounce rate together. | [05 §5.2, §6.2]; [DevForum 2026-06-15](https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575) |
| 5 | The algorithm uses a rolling 7-day window and cares about D1, D7, session length, ARPPU and conversion. [04-1] | The window is now **28 days**, split into Day 1, Days 2–7 and Days 8–28. The signals that matter most are PTR, bounce, **play days per user** and **playtime per user**. The older Acquisition doc wording about D1 and ARPPU benchmarks predates 2026. | Judge each update over at least a week, and give players content for weeks 2–4. | [05 §5.2]; [Discovery doc](https://create.roblox.com/docs/discovery) |
| 6 | Each genre is its own "market"; setting the wrong genre sent *Boats Go Boom* the wrong players. [04-1, 02-F] | **Genre is not an explicit ranking factor.** Benchmarks against your genre or similar games are a dashboard yardstick only and **do not affect the algorithm**. Signals are per-user averages, so small games are not disadvantaged. | Don't try to game the genre field. Fix your packaging and your core loop instead. | [05 §5.1] |
| 7 | Letting players AFK during events "pumps playtime." [03-5] | Playtime per user counts toward ranking only up to **60 minutes per user, per game, per day**. | AFK time past 60 minutes a day does nothing for ranking. Bringing players back on more days (play days) matters as much. | [05 §5.2] |
| 8 | An ad campaign takes up to 25 thumbnails. [03-2] | **Up to 10** thumbnails (16:9) per campaign. | Make 10 per campaign. | [05 §4.1]; [Ads Manager doc](https://create.roblox.com/docs/production/promotion/ads-manager) |
| 9 | Paying for ads with Robux "saves a lot." [04-4] | Converting Robux to ad credits is **permanent**. One second-hand source puts it at about 263 Robux per $1 credit, which is roughly what those Robux would pay out through DevEx. Robux earned at the higher U.S. 18+ rate are converted first. Paying by card is in USD and needs you to be 18+. | Robux is not obviously cheaper. Its real advantage is that you don't need a card. Check the conversion preview before you buy. | [05 §4.1] |
| 10 | $16/day is the minimum ad budget. [04-4] | No minimum is confirmed in the docs. An API example error shows $5. | $16/day is his habit, not a rule. | [05 §4.1] |
| 11 | Use Experiments to A/B test thumbnails. [04-2] | **Experiments** run in-game (config) and matchmaking tests for 14–60 days, and Roblox warns that games under about **1,000 daily active users** may not get useful data. Thumbnails are tested by **thumbnail personalization**, which needs 2+ active thumbnails. **Icon A/B testing is not an official feature.** | Test thumbnails through personalization and ad-creative stats. Save Experiments for later. | [05 §6.3–6.4]; [Experiments doc](https://create.roblox.com/docs/production/experiments) |
| 12 | Launch in "beta mode" to polish stats on ad traffic before Home recommendations judge you. [04-1, 04-6] | No feature by that name appears in the official notes. What exists is an **"Exclude from Recommendations"** opt-out and pre-release access for early testers and playtesters. Roblox says there is **no penalty for a weak start**, and ad players don't count toward ranking anyway. | Launch publicly. Hiding from recommendations gains you little and slows the under-16 unlock, which his own data shows clears faster with Home traffic. | [05 §5.1, §7.2]; [04-3] |
| 13 | Experience social links are visible to users 13+. [03, credibility notes] | You may post **up to 3** links on the details page or your profile. You must be age-verified 16+, and since 2026-06-30 the links are **visible only to age-verified users 16+**. Links and handles are **never allowed inside the game**. | Your Discord reaches only verified 16+ players. | [05 §7.4]; [Social links doc](https://create.roblox.com/docs/production/promotion/social-media-links) |
| 14 | "Get Premium players for Premium Payouts." Older advice; he doesn't cover it. | Premium Payouts **ended 2025-07-24** and were replaced by **Creator Rewards**. Premium closed to new sign-ups on 2026-04-30 and was replaced by **Roblox Plus**. | Aim for regular spenders who open your game among their first three games of the day, and for new players referred through your share link (Phase 7). | [05 §3]; [Creator Rewards doc](https://create.roblox.com/docs/creator-rewards) |
| 15 | All ads go to 16+ automatically, so don't target. [04-3, 04-4] | Ads Manager now has a **"Qualify for Kids and Select"** objective. It targets age-checked Highly Engaged Players, allows no targeting, expects a higher cost per play, and **stops automatically** when you reach the bar. | Consider it for the specific job of clearing the bar. | [05 §4.1] |
| 16 | About 80% of Roblox players are on mobile. [02-B, 02-F] | No official figure for this appears in the notes. It comes from his own games. | Design mobile-first anyway, but check your own device split in analytics. | — |

---
## 2. Phase-by-phase playbook

Ten phases, in order. Each gives concrete actions, checklists, tools and time estimates, with sources.

## Phase 0: Accounts and setup (Days 1–2; about 2–4 hours of your time, plus waiting)

Several of these steps involve waiting periods (account age, ID review, Tipalti invites), so start them today.

### 0.1 Account checklist

- [ ] **Account in good standing and at least 2 days old** before you publish, even for players 16+ [05 §7.2].
- [ ] **Verified email.** DevEx requires it, and Ads Manager requires a verified email (age 13+) [05 §1.1, §4.1].
- [ ] **Two-factor authentication on.** Required for all-ages publishing, rewarded and immersive ads, and Wallet payouts [05 §7.2, §4.2, §1.3].
- [ ] **Age check** (facial age estimation or ID). Required for any chat, Team Create collaboration, publishing to 16+, and posting social links [05 §7.2–7.4].
- [ ] **If you are 18+: government ID verification.** Required for all-ages publishing, the Creator Rewards new-player bonus, and rewarded and immersive ads [05 §7.2, §3, §4.2].
- [ ] **Use your legal name** consistently. DevEx can reject a request over a name mismatch [05 §1.1].
- [ ] Decide **personal account or group** ownership. Wallet does not support groups, LLCs or corporations yet, so a U.S. adult who wants Wallet payouts should publish from a personal account for now [05 §1.3].

### 0.2 Getting paid

| Route | Who | Key rules | Source |
|---|---|---|---|
| **DevEx** | Anyone 13+ | Verified email; a DevEx Portal account (run by Tipalti); a W-9 (U.S.) or W-8 (non-U.S.); **minimum 30,000 Earned Robux** per request; **one request per calendar month**. The first payout takes about 10 business days, later ones about 5. First-timers must finish Tipalti setup **within one week** of the invite or the request is declined and refunded. | [05 §1.1]; [DevEx doc](https://create.roblox.com/docs/production/monetization/developer-exchange) |
| **Roblox Wallet** | U.S. residents 18+, sole proprietors only | Opt-in, rolling out in waves since **2026-12-03**. Needs SSN and ID checks and partner approval. Pays **USD every business day** after holds of up to 30 days. Needs 2FA. Missing tax info means **24% backup withholding**. DevEx ends in the U.S. in **mid-2027**. | [05 §1.3]; [Wallet doc](https://create.roblox.com/docs/production/monetization/wallet) |

**Holds to expect:** about 5 days on passes and developer products; 60 days on Creator Rewards and Plus sign-up bonuses; immersive-ad earnings are paid on the 25th of the following month [05 §1.4].

**What counts as Earned Robux:** sales in your game, Plus incentives, ad revenue and Creator Rewards. Pass sales in template games with no legitimate visits **do not count** [05 §1.1].

### 0.3 Publishing prerequisites (decide now)

| Audience | What you need | Who can play |
|---|---|---|
| **16+ (the default path)** | Account at least 2 days old; age check; answer the age-restricted content question. **No fee.** | Age-checked users 16+ and Trusted Friends only |
| **All ages (Kids 5–8 and Select 9–15)** | Everything above, plus verification (facial age estimation if you are under 18, **government ID if 18+**), **2FA**, the **full content questionnaire** (rated Minimal, Mild or Moderate), **either a 1,000-Robux refundable fee per game or Plus/Premium held for 2 consecutive months**, and **passing the Highly Engaged Player evaluation**: 100 unique plays in 60 days per the docs. Check your own Manage Audience page for the live bar. | Everyone your content rating allows |
| Expedited Review (not for a first game) | 50,000 Robux, refundable after 90 days in good standing; skips the player bar | Everyone your content rating allows |

Sources: [05 §5.4, §7.2]. **Why this matters:** accounts that haven't age-checked and self-declare 9+ are placed in Select, so a game that hasn't passed the evaluation misses them entirely. About 64% of daily users had age-checked by Q3 2026. Of those, 34% were under 13, 37% were 13–17 and 29% were 18+ [05 §5.4].

**Choose your route to the fee.** The 1,000-Robux fee is refundable and takes effect at once. The Plus route needs **two consecutive months**, so if you prefer it, subscribe today [05 §7.2]. The docs disagree on when the fee is refunded: 90 days after eligibility in one place; after keeping 25 Highly Engaged Players for 60 days in another [05 §7.2].

**Content questionnaire.** An unrated game is restricted for all players. Answering it wrongly invites moderation. Resubmitting it after a change briefly removes your ad eligibility while it is reviewed [05 §7.2].

**Release limits:** up to 5 never-released games per day, and up to 10 similar-age early testers [05 §7.2].

### 0.4 Studio and AI setup

- [ ] Install Roblox Studio and create a new place.
- [ ] **Connect Claude.** Studio has a **built-in MCP server**: an external AI client such as Claude can read and edit the place, run scripts, generate models and playtest. Alternatively, use Studio's **Assistant** with your own Anthropic API key (Assistant > Manage API Keys) [05 §8]; [Studio MCP doc](https://create.roblox.com/docs/studio/mcp).
- [ ] Learn how version history works. Script Sync and Rojo are documented if you want your scripts as files on disk [05 §8].
- [ ] **Team Create.** Working alone needs no age check. Collaborating does, and the owner must age-check first. By default, **18+ can collaborate with 16+**, 16–17 with 13+, and 13–15 with 9–17. Any other pairing needs Trusted Friends or parental permission [05 §7.3].

### 0.5 Analytics access

The full set of key metrics unlocks only once a game has **more than 10 daily active users and 10 play hours for 7 consecutive days** [05 §6.1]. Expect gaps in week one. He reports dashboard data lags about 24 hours, and up to about 3 days right after launch [03-2].

### 0.6 Research and production tools to bookmark

| Tool | What he uses it for | Status |
|---|---|---|
| **RoTrends** | Top-moving games, CCU charts (90-day view), update history, genre pages | Named clearly; third-party [01-A, 01-B] |
| **RoTerminal (?)** | Search volume, top themes, rising game types | **Unverified**: name uncertain, and he says he doesn't know who made it or how accurate it is [01-F] |
| **Creator Exchange (creatorexchange.io?)** | Search a keyword, sort by visits, look at competitor thumbnails | Name uncertain (?) [04-4, 04-5] |
| **Roblox search autocomplete** | See what players actually type | Official surface [01-F] |
| **itch.io, CrazyGames, Coolmath, Addicting Games, Newgrounds, Steam, app stores, TikTok, YouTube** | Off-platform proof of demand | Public sites [01-C, 01-F, 02-B] |
| **Google Sheets** | A "games to watch" journal and a changelog | [01-D] |
| **Canva + an AI image tool (he uses RoThumbs (?))** | Thumbnails | [04-5] |
| **qptr.io** | Preview thumbnails and icons on mobile, desktop and console, and in search and charts | Free, made by his friend (mild bias) [04-5] |
| **Trello, Loom** | Task boards and video briefs, if you hire | [04-6] |

### 0.7 If you are under 18

- You can't pay for ads by card (that is 18+); use ad credits converted from Robux, available at 13+ [05 §4.1].
- Wallet is not available. Its roadmap lists 13+ with parental consent for 2027 [05 §1.3].
- DevEx is open to you from age 13 [05 §1.1].
- All-ages publishing uses facial age estimation instead of ID [05 §7.2].
- Team Create pairings follow the age bands in 0.4.

---

## Phase 1: Find and validate an idea (Days 2–7; about 10–15 hours)

### 1.1 The rule: reuse a proven loop, make an original game

His titles say "steal ideas." What his December advice actually says is to **understand why a reference game works, then add a meaningful twist. Don't copy it** [01-F]. His view also moved over time: in May he described reskinning a game's loop; by June he was warning against templates and copied thumbnails; in December he said outright not to copy [01 §2.3]. This playbook uses the December version:

- **A proven loop:** a core loop or fantasy that has already worked, on Roblox or off it [01-C, 01-E, 02-B].
- **One meaningful twist:** change about 20% of the reference, mainly the **fantasy** (the primary verb) and the **one unique mechanic** [02-D]. Examples:
  - ice fishing or cage fishing instead of generic fishing [01-E];
  - "Don't Steal the ___" instead of "Don't Wake the ___" [01-E];
  - *raise* a creature instead of *steal* one [02-D];
  - a checkpoint game in an airport fantasy that only had roleplay games (*Secure the Airport*) [02-B];
  - a bigger claim, like "Clean the Giant Carpet" [01-F].
- **One target player:** his **Rule of One** is one ideal player, one novel core mechanic and one core emotion. He adopted it after *Boats Go Boom* tried to please three player types and pleased none [02-F].
- **Your own expression:** your own title, art, UI, code and thumbnails. Reusing genres and mechanics is normal. Copying assets, names, place files or thumbnails risks takedowns and lower discovery (Section 3).

### 1.2 Research methods

| # | Method | How | What a good signal looks like | Source |
|---|---|---|---|---|
| 1 | Rising Roblox games | RoTrends **Top moving**, sorted by visits or momentum; open the 90-day CCU chart and the game's creation date | High CCU for its visit count; created recently; rising but not yet peaked; a neglectful developer (no updates, bug complaints on the Community page) | [01-A, 01-D] |
| 2 | Genre gaps | RoTrends genre pages | Many players relative to the number of games. He flags quiz as easy and low-competition; action RPG as underserved but too big to build with AI | [01-B] |
| 3 | Search demand | RoTerminal (?) "Most searched"; Roblox search autocomplete | A **non-branded** keyword (he prefers 500K+ searches); autocomplete variants show sub-genres nobody serves, e.g. "in this town" plus horror | [01-F] (tool accuracy unknown) |
| 4 | Theme-to-genre gaps | RoTerminal (?) "Top themes" | A theme missing a genre, e.g. pirates with no PvP game | [01-F] |
| 5 | Rising game types | RoTerminal (?) "Top game types," filtered to Rising | Few games but rising, e.g. PvE shooter with 771 games (RoTrends count) | [01-F] |
| 6 | Off-platform proof | itch.io (filter by genre, "New & Popular"; catches Steam games at the prototype stage); CrazyGames, Coolmath, Addicting Games, Newgrounds; Steam; Xbox Game Pass; app stores; Minecraft minigames; Garry's Mod modes; TikTok challenges; movie fantasies | Plays, votes, ratings, downloads, wishlists; creator videos (even years old); **"where can I play this?"** comments | [01-C, 01-F, 02-B] |
| 7 | Mechanic transplant | Put a proven mechanic on a new progression spine or into a new genre | "+1" games and flinging physics turned into new formats | [01-F] |
| 8 | Keyword check | Search your verb on Creator Exchange (?) or Roblox | **Several** games using the keyword with millions of visits. One big game isn't enough evidence | [04-4] |

Two items from the checklist of the top developer he paid (only two were revealed) [01-C, 01-E]:
1. Has the idea been done outside Roblox, and did it work?
2. Is it clickable, relatable, or backed by an existing passionate fan base?

### 1.3 Diagnose the market phase

- **Blue ocean** (nobody there yet): risky, because you may invent a fantasy nobody wants [01-E].
- **Red ocean** (clones everywhere, identical titles and thumbnails): enter only with a real mutation. Clones of *Don't Wake the Brainrots* sat at 2–31 CCU, while *Don't Steal the Bobo*, which changed the title format and thumbnail, held about 9.5K [01-E].
- **Purple ocean** (high demand, poor execution, no innovation for a long time): **the target** [01-E]. His example: a firefighter game from 2018 that has sat near 1K CCU for years [02-B].
- **Underserved audiences** count too: kids who can't buy a PC or Steam game, or adult first responders who roleplay their jobs [01-C, 01-E].

### 1.4 Play your top 2–3 reference games properly

- Play each for **about 2 hours, not 10 minutes**, then revisit the next day [01-A, 01-D].
- Score the first 60–120 seconds: is the goal clear, is progress clear, is there something you're curious to see? Also score the core loop, progression in the first 5 minutes and in the mid-game, reasons to return on day 1 and day 7, monetization, bugs and complaints, social flex, and how soon new-looking unlocks appear [01-A, 01-D].
- Break each game into his "house" blocks [02-D]:
  1. Fantasy (the verb).
  2. Unique mechanic.
  3. Core loop ("leave base, get thing").
  4. RNG placement: where random items come from, and whether the roll happens before or after you get the item home.
  5. Level design: linear, open exploration, or pressure-valve.
  6. Tension: PvE, PvPvE, or a timer.
  7. Progression: "get faster" or "get stronger."
  8. Collection: pets or treasure.

### 1.5 Choose an AI-buildable genre for game #1

| Genre | Why it suits AI | Risk | Source |
|---|---|---|---|
| **Tycoon or incremental with plots** | Readable, proven systems: plots, upgrade boards, offline earnings. His *Hack a Business* is one. | He says AI has flooded simulators and that sims last about a month | [02-E, 03-1] |
| **Job or role fantasy ("Be a ___", checkpoint-style)** | One clear verb. Open fantasies he names: airport, firefighter. | Has to *feel* good; needs juice and mobile polish | [02-B, 04-4] |
| **Quiz or questionnaire** | Lowest build time; a crude AI-built one was estimated at about $750–800/mo | Novelty-driven; estimate is third-party and rough | [01-B] |
| **Obby** | He calls it the easiest to build | He gives no demand data on obbies | [01-A] |
| **TikTok-challenge minigame** | Very low build time | Trends can die before you ship | [01-C, 01-F] |
| **Avoid for game #1** | — | Action RPG and FPS/movement-skill shooters (too big); voxel building on mobile; chat or hangout games (chat needs age checks, and hangouts with private spaces can't run rewarded ads); modded-game trends; clones of front-page hits | [01-A, 01-B, 02-C, 02-F, 05 §7.3, §4.2] |

His three-point check for an AI-built game [01-B]:
1. Low build time.
2. Good demand for the amount of competition.
3. **Someone already has a crude, fully AI-built game working in that genre**, which proves the bar is low.

### 1.6 Score your shortlist

*This rubric is my synthesis of his criteria; it is not his exact checklist.* Score each idea 0–2 on each line. Keep ideas scoring **12+ out of 16** that pass every gate.

| Criterion | 0 | 2 | Source |
|---|---|---|---|
| Demand proof | Gut feel | Hard numbers on and off Roblox | [01-C, 02-B] |
| Gap | A strong incumbent ships updates | Demand exists but execution is poor or stale | [01-E, 02-B] |
| Clickable fantasy | Needs explaining | Passes the **bedtime test** (a 7-year-old imagining it while falling asleep) and the **lunch-table test** (a 5th-grader can pitch it in one sentence) | [02-C, 04-4] |
| Readable mechanics | Novel systems players must learn | Every system already appears in a popular Roblox game | [02-B] |
| Mobile simplicity | Many buttons or fiddly building | A few taps per action | [02-B, 02-F] |
| Social and clippable | Single-player | More fun with friends; visible flex; moments a YouTuber would clip | [02-C, 03-4] |
| AI-buildable | Needs big art or physics systems | Playable MVP within 3 weeks with Claude | [01-B, 04-6] |
| Durability | A fast-fading trend | Room for weekly content and events | [01-A, 01-F, 02-E] |

**Gates (all must pass):**
- [ ] You can build it **without anyone else's assets, names, code, place files or thumbnails** [05 §7.5].
- [ ] No trademarked brand, game or film names in the title or fantasy [01 §3.3].
- [ ] Content fits a **Minimal, Mild or Moderate** rating if you want under-16 players [05 §7.2].
- [ ] You can name **one** target player and the reference game they love [02-F].

**Write a one-sentence pitch:** "*[Title]*: you [verb] [thing] to [goal]. It's for players who love [reference game] because of [reason], and our twist is [X]."

**Start a "games to watch" sheet and keep it going** [01-D]:
- Columns: link, first observation, notes after 1 week, notes after 2–4 weeks, and whether your prediction was right and why.
- Add 2–3 rising games a week.
- His point: this trains your judgment, but **it doesn't replace shipping**.

---

## Phase 2: Design (Days 6–8; 1–2 days)

### 2.1 Core fantasy

- Express it as a **primary verb**: steal, raise, dig, kick, ride, save, hack, clean [02-D].
- Test it with the **bedtime test** [02-C] and the **lunch-table test**, using words a third-grader knows [04-4].
  - His one-case example: renaming "Sell Your Data" to "Hack a Business," together with new thumbnails, lifted ad click-through from **1.54% to 3.27%**.
- The fantasy also picks your audience. "Raise" drew many girls who never played the "steal" game; *Raise an Anomaly* was about 50% female at its peak [02-D, 02-E].

### 2.2 Core loop

- **Shape:** leave your base, get the thing, bring it back, earn from it, upgrade, repeat [02-D].
- **Teach only three things at first:** how to get the thing, how to earn from it, and how to progress to get more [02-E].
- **Juice:** every action gets a sound and a visual response, e.g. a hit sound plus a small camera shake on each pickaxe swing [02-A].
- **Tension (pick one):** a PvE chase, PvPvE, or a timer. A restock every few minutes creates urgency; *Grow a Garden*'s 5-minute stock refresh was moved into the world by *Steal an Egg* [02-D].
- **Depth over complexity:** simple to learn, with variety from PvP, building or randomness ("simple scales, fancy fails") [02-C, 03-4].
- **Win condition readable at once.** A *Boats Go Boom* tester didn't understand how to win until 15 minutes in [02-F].

### 2.3 The first 90 seconds

| Time | What happens | Source |
|---|---|---|
| 0–5 s | The goal or the threat is visible; *Escape Tsunami for Brainrots* shows the wave at once | [02-C] |
| 0–15 s (optional) | A short cutscene that gives a reason to care (*Grow a Garden 2*'s is about 15 s). A cutscene cut *Hack a Business*'s bounce rate from about 22% to 15–16% | [04-2, 03-4] |
| By about 30 s | The player has done **the action the title promises** | [03-3] |
| 30–90 s | One mechanic at a time; **no HUD clutter**; auto-equip items; inventory already stocked; one engineered "wow" moment (the first feeding grows the creature about 5x) | [02-C, 02-E] |
| About 90 s | Core loop understood, then let the player loose | [02-E] |
| Minutes 5–10 | **Contextual mini-tutorials**, triggered by events: first time reaching 1K cash shows the trail shop; first time the plot is full shows plot upgrades; running out of food shows the food shop | [02-E] |
| The whole time | **Show, don't tell**; no text walls (he says kids don't read them); **no purchase prompts** | [02-A, 02-C, 03-3] |

Why this matters officially: **first-play bounce** is measured in two bands, under 60 seconds and 61–180 seconds, and it is one of the "most important" ranking signals [05 §5.2].

### 2.4 Progression

- Give visible wins in the first 5 minutes. **Avoid any wall at minutes 5–10.** *Raise an Anomaly*'s D1 was 6–8% until a progression overhaul lifted it to about 16% [02-E].
- Make **new-looking unlocks** arrive early. He criticized a game for showing the same monitor model three times [01-D].
- Choose a spine: **get faster** or **get stronger**, plus a **collection index** (pets, treasure) [02-D, 03-5].
- Plan content for **Days 2–7 and 8–28**, because ranking now looks 28 days out [05 §5.2].
  - *Hack a Business* could be finished in about 2.5 hours, which hurt D7 [04-2].
  - *Build a Base and Steal*'s economy let players reach endgame in about 3 hours at launch [03-3].
- Write a **target milestone timeline** to test against later, e.g. minute 1 first upgrade, minute 5 second zone, minute 15 first rare. These are your own targets, not his numbers.
- Protect the economy: no auto-collect, no auto-roll, nothing that inflates currency for free. If you sell "2x" anything, tune long-term progression to absorb it [03-1, 03-3].

### 2.5 Social and viral hooks

- Make it **much more fun with friends**, ideally with interaction inside the core loop [02-C].
- **Make progress visible.**
  - Other players' plots and bases should be on show; walls hiding them limited one game he studied [01-D].
  - Add leaderboards and rare cosmetics [02-C, 03-1].
- **Co-play counts officially.** "Intentional co-play days per user" (friends joining you, invites, private servers) is an "important" ranking signal [05 §5.2]. *Build a Base and Steal* made private servers free to drive word of mouth [03-3]. Phase 7 covers paid private servers, which Plus subscribers get free and you still earn from [05 §2.1].
- **Build clippable moments**, like knocking a thief into the void with a ragdoll fling. Picture a YouTuber playing your game while you design it [03-4, 02-C].
- **Share links matter for money.** Creator Rewards credits you for new players who arrive through your Share Link [05 §3].
- **Don't rely on text chat.** It requires an age check, and players mostly chat only within similar age groups [05 §7.3].
- **Fit social features to your one player.** PvP that destroyed builders' creations drove those players away [02-F].

### 2.6 Mobile-first controls

- His games ran about 80% mobile, and he says that holds across Roblox (not an official figure). *Build a Base and Steal* was 30% console [02-B, 02-F, 03-4]. Check your own split after launch.
- **Count the taps** for each core action, and keep only a handful of actions on screen [02-F].
- Upgrade boards should have **buy 1 and buy max**. Without them, a player spent about 10 minutes tapping one button [02-B].
- Borrow proven layouts, like *Grow a Garden*'s side buttons on the HUD. Copy the function, not the art [02-B].
- Test on a phone, a tablet and a console. Hand it to a young relative and watch without explaining [02-B, 02-C].

### 2.7 R15 only, decided now

Set **Avatar Settings to "R15 Only"** and never add R6 morphs. The U.S. 18+ rate requires every player character to stay in an eligible rig for 100% of active playtime; a single R6 spawn makes the game ineligible [05 §1.2].

### 2.8 What to cut

- [ ] Features for a **second player type** (Rule of One) [02-F].
- [ ] Any mechanic that is clunky on mobile, especially freeform building [02-C, 02-F].
- [ ] Win conditions that need a tutorial [02-F].
- [ ] Text tutorials and "arrow spam" [02-E, 03-3].
- [ ] Anything that relies on chat [05 §7.3].
- [ ] Systems a popular Roblox game hasn't already taught players [02-B].
- [ ] Paid random items, unless you will build odds disclosure and regional alternatives (Section 3).
- [ ] Polish beyond the MVP. *Boats Go Boom* spent 6 months on features; ship first [02-F].

### 2.9 One-page design document (Claude's spec)

Write these headings and hand the page to Claude as the spec. He turned his design doc into the programmer's statement of work with AI [04-6].
1. Pitch sentence and title.
2. Target player and reference game.
3. Core fantasy, unique mechanic and core emotion.
4. Core loop, step by step.
5. The first 90 seconds, beat by beat.
6. Progression milestones by minute.
7. Economy: currencies, sources, sinks, prices (config table).
8. Social features.
9. Products (Phase 7 list).
10. Analytics funnel steps.
11. Out of scope.

---

## Phase 3: Build with AI (Days 8–18; about 2 weeks)

### 3.1 Scope

**MVP = core loop + some progression + onboarding + saving + shop.** That's his definition of minimum viable, minus live-ops scope [04-6].
- He says a playable prototype can be built with Claude "within a couple of hours" using basic parts [04-6].
- He believes a crude AI quiz game took hours to a day [01-B].
- The counter-example is *Boats Go Boom*: 6 months of private building, then a flop [02-F].

**Rule:** no more than about 4 weeks of private building before real players see the game.

### 3.2 Working with Claude

1. **Day 1: a gray-box prototype of the loop** with simple parts and no art. Have 2–3 people play it. Is the loop fun for 5 minutes? If not, change the design, not the polish [04-6].
2. **Agree the architecture first.** Ask Claude for:
   - a folder plan (server modules, shared config and remotes, UI, client scripts);
   - a single **config module** holding every price, rate and cost, so you can rebalance in one place;
   - product prices **read from MarketplaceService** rather than hard-coded. Plus discounts and regional pricing change what each player pays, and price optimization needs dynamic prices [05 §2.1–2.2].
3. **Build one system at a time.** Playtest after each, and save a version.
4. **Keep the server in charge.** Ask Claude to review every RemoteEvent for exploits: the server decides currency, validates every purchase and rate-limits actions. One tester found an exploit worth about a quadrillion cash [02-E]. *Build a Base and Steal* hotfixed anti-cheat the same day exploits appeared [03-5].
5. **Balance with AI.** Give Claude the reference game's progression, your milestone targets and your tester logs, and ask for a cost and reward curve. He did this with ChatGPT and admits a math expert might do better [02-E].
6. **Use the backup-copy trick for tweaks.** Iterate on a copy of the place with AI, then fold the final changes back cleanly [04-6].

Example prompts, as patterns rather than scripts:
- "Here is my one-page design. Propose the module structure and the RemoteEvents, and list what must run on the server."
- "Write the player-data module: load on join, autosave, save on leave and on server shutdown, with retries."
- "Add onboarding funnel steps at each of these 7 tutorial beats, plus progression funnel steps at these milestones."
- "Review this code for ways a client could give itself currency or items."

### 3.3 Systems to build

| # | System | Why | When | What to ask Claude for |
|---|---|---|---|---|
| 1 | **Player data save/load** | Lost progress loses players | MVP | DataStoreService with retries, autosave, save on leave and shutdown |
| 2 | **Core loop (server-side)** | The game itself | MVP | Server-validated actions; juice (sound, VFX, camera shake) on the client [02-A] |
| 3 | **Economy config module** | Balance in one place | MVP | All numbers in one table |
| 4 | **Upgrades and progression** (buy 1 and buy max) | The progression spine | MVP | [02-B] |
| 5 | **Onboarding sequence + funnel events** | Find exactly where new players quit | MVP | One step per micro-action (open shop, buy, close shop is three steps, not one) [02-C]; Analytics → Funnels [02-A]. AnalyticsService has onboarding and funnel-step event functions; check the current names in Creator Docs |
| 6 | **Progression funnel events** | Find walls; only about 60% bought the first treadmill and 26% upgraded their plot in his game | MVP | One event per milestone [02-E] |
| 7 | **Contextual tutorial triggers** | Teach systems when needed | MVP | Event-driven hints at cash thresholds, a full plot, running out of an item [02-E] |
| 8 | **Shop: developer products and passes** | Revenue | MVP | Purchase prompts; a receipt handler that grants exactly once; prices fetched dynamically [05 §2.1] |
| 9 | **Purchase pathways** | More doors to the same products | HUD button and "+" at MVP; the rest in week 1 | HUD shop button; "+" next to the currency display; an insufficient-funds fallback; in-world product stands at busy spots [03-1] |
| 10 | **Leaderboards** | Social flex | MVP | In-server stats plus a global board |
| 11 | **Visible plots or bases** | Flex and FOMO | MVP, if it's a plot game | [01-D] |
| 12 | **In-game feedback mailbox** | Hear players directly | MVP | A part players walk up to that opens a short form [02-E] |
| 13 | **Settings** | Eligibility and reach | MVP | R15 Only; content questionnaire; custom thumbnail [05 §1.2, §5.1, §7.2] |
| 14 | **Invites and private servers** | Co-play signal | Launch | Invite prompt; free or paid private servers [05 §2.1, §5.2] |
| 15 | **Roblox Plus prompt** | 250 Robux a month for each new subscriber's first 3 paid months | Launch | `PromptRobloxSubscriptionPurchase` [05 §2.1] |
| 16 | **Event and admin system** | Live ops (admin abuse events) | Week 2 | Timed server-wide events; admin-only commands [03-5] |
| 17 | **PolicyService checks** | Compliance | Only if you sell paid random items | `GetPolicyInfoForPlayerAsync` → `ArePaidRandomItemsRestricted` [05 §7.1] |
| 18 | **Rewarded video placement** | Ad revenue | Once eligible (2,000+ monthly visitors) | Opt-in button; the reward is a developer product [05 §4.2] |
| 19 | **Age-check prompt** (optional) | More purchases qualify for the U.S. 18+ rate | Later | `Player:PromptAgeCheck()`, at most once per 15 minutes; not on console or VR [05 §1.2] |
| 20 | **Experiment hooks** | A/B tests | Once you reach about 1,000 daily users | Read config values from Experiments [05 §6.4] |

### 3.4 Assets

- Use your own assets, Creator Store assets within their terms, or Studio's generators. `/generate_mesh` makes meshes from text or an image; `/generate_procedural_model` is limited to 50 per rolling 24 hours [05 §8].
- **Never** import another game's models, UI, audio or code, leaked or "uncopylocked" files without a clear license, or bought templates [01 §3.3].
  - His $600 template game got its first 100 CCU, then flopped [03-4].
  - Template-game pass sales with no legitimate visits don't count as Earned Robux [05 §1.1].
- If you hire artists later, give them a style guide and AI-made reference images **on day one**. Loose briefs got him three different art styles and $800 of unusable models [02-E].

### 3.5 Testing checklist (Days 15–18)

- [ ] **Play on a fresh alt account** with a timestamped log: "0:45 first upgrade, 5:40 zone 2…". He tested only on his own progressed account and missed a wall [02-E].
- [ ] **Play on a phone, a tablet and a console.** Studio's device emulator is fine for quick checks; real devices are needed before launch [02-B, 02-C].
- [ ] **Keep a separate published test place.** Some bugs appear only on live servers [02-E, 03-2].
- [ ] **Invite early testers** (up to 10 similar-age friends) through Manage access > Playtest [05 §7.2].
- [ ] **Pay 2–3 testers 1,000–2,000 Robux** each for about 3 hours. Ask them to log the cost and time of each unlock and where they felt stuck [02-E]. He suggests the "QA Central" Discord for finding testers [03-2]. Agree in writing beforehand how and when you'll pay them; the notes don't cover payment methods, so check Roblox's rules.
- [ ] **Watch a young player** without teaching them [02-B].
- [ ] **Try to break the economy** by spamming every button and purchase [02-E].
- [ ] **Use strangers over fans.** His community's praise was an echo chamber [02-F].
- [ ] **Check saves survive** rejoining, a server shutdown and a fast reconnect.
- [ ] **Run the onboarding funnel once** and confirm every step appears in analytics.

---
## Phase 4: Packaging (Days 16–18; 1–2 days)

### 4.1 Title formulas

| Formula | Examples from the notes | Source |
|---|---|---|
| **Verb + noun** | Steal a Brainrot, Grow a Garden, Kick a Lucky Block, Hack a Business | [04-4] |
| **Be a [role]** | Be a Sniper, Be a Firefighter, Be a Nurse | [04-4, 01-F] |
| **Escape the [threat]** | Escape the Tsunami, Escape the Zoo | [04-4] |
| **Don't [verb] the [thing]** | A variant format beat its parent: *Don't Steal the Bobo* held about 9.5K CCU while *Don't Wake the ___* clones died | [01-E] |
| **Bigger claim** | "Clean the **Giant** Carpet" in a crowded fantasy | [01-F] |

**Title rules:**
- [ ] Use words a third-grader knows. He checked "data" (grade 4–5) and "business" (grade 3–4) [04-4].
- [ ] Make it carry a clear emotion and an implied challenge; "99 Nights" implies surviving [04-4].
- [ ] **Promise what the first 30 seconds deliver.** "Raise" in the title with a loop that starts by "stealing" caused his biggest funnel drop [02-E].
- [ ] Make it **unique**: not identical to existing titles, and not a template's "My ___ Tycoon" [01-E]. Roblox gives non-unique metadata reduced exposure [05 §5.2].
- [ ] Never use giveaway language ("free Robux!"); Roblox reduces exposure for it [05 §5.2].
- [ ] Use no brand, film or other game names [01 §3.3].
- [ ] Remember that the title chooses your audience. "Boats Go Boom" attracted kids who wanted explosions, not the FPS players it was designed for [02-F].

### 4.2 Thumbnail rules

- [ ] **Show what the player will feel:** power (noob base vs. pro base), anticipation (a countdown), outplaying someone (a sniper shot on an unsuspecting noob) [04-5].
- [ ] Use **one or two characters** (rarely three), **readable faces**, a **simple background** and **high contrast** [04-5].
- [ ] Default-looking avatars (Bacon Hair, noob, acorn hair) "usually perform best," in his view [04-5].
- [ ] Tease the unique mechanic in 2–4 words of text kept **off** the main subject [04-5].
- [ ] It must be **readable at phone size**. He calls desktop-only design the most common mistake [04-5].
- [ ] Use **original imagery that accurately shows the game** [01-E, 05 §5.2]. His fully original thumbnail beat one "heavily inspired" by another game's [01-E].
- [ ] **No real brand logos.** His thumbnails used the McDonald's arches, and a newer one added the Apple Store. That is a trademark risk; don't copy it [04-5, 01 §3.3].
- [ ] **A custom thumbnail is required** before Roblox will show your game in Home recommendations at all [05 §5.1].

Concepts to test, as whole new ideas rather than small tweaks [04-5]:
1. Before/after (a "Level 1" vs. "Level 999" split).
2. First person (suits PvP and "Be a ___").
3. A two-character scene.
4. One character doing one clear action.

### 4.3 Workflow (10–15 minutes per thumbnail, per him)

1. **Research.** Search your verb (on Creator Exchange (?) or Roblox), sort by visits, and note the visual themes that keep recurring (props, colors, symbols) [04-5].
2. **Pick a concept** from 4.2.
3. **Make a rough Canva mockup** from screenshots of your own game.
4. **Generate with an AI image tool** (he uses RoThumbs (?); he says many free ones work). Iterate, and **start a new chat** when the AI keeps ignoring an instruction [04-5].
5. **Preview on qptr.io** on mobile, desktop and console, and in Home, search and charts. Simplify anything noisy, enlarge anything small [04-5].
6. **Make 10.** That fills one Ads Manager campaign [05 §4.1]; he suggests 10–20 [04-4].

### 4.4 Icon and details page

- **Icon:** the same readability rules, simpler still. Roblox has **no official icon A/B test**, so choose by preview and revisit later [05 §6.3].
- **Details page:** up to 10 images or videos. Use your best thumbnails, each showing a **different** part of the game, and watch the detail-page conversion stat in Acquisition [04-2, 05 §6.3].
- **Social links:** up to 3 (Discord allowed), on the details page only [05 §7.4].
- **Genre:** set it accurately. It is **not an explicit ranking factor** [05 §5.1].

### 4.5 How to A/B test packaging

| Tool | What it tests | Requirements and limits | Source |
|---|---|---|---|
| **Thumbnail personalization** (Home) | Thumbnails, automatically. It keeps shifting traffic toward whichever thumbnail performs best for each player group while still showing the others a little. | Needs **2+ active thumbnails**. Averaged **+8.5% QPTR** in Roblox's tests, up to +50% for some games. Roblox advises keeping several active rather than picking one winner. | [05 §6.3]; [Thumbnails doc](https://create.roblox.com/docs/production/publishing/thumbnails) |
| **Ads Manager creatives** | Click-through by creative | Up to 10 per campaign | [05 §4.1], [04-4] |
| **Rotation** | Fresh concepts as PTR decays | He tests **2–3 new thumbnails a week** because PTR almost always falls as impressions grow | [04-5] |
| **Experiments** | In-game changes (onboarding, prices, features) and matchmaking, **not thumbnails** | 14–60 days; up to 2 variants plus a control; harm decisions need 10,000 enrolled players; **struggles under about 1,000 daily users** | [05 §6.4] |

**Correction:** he says Experiments can test thumbnails [04-2]. In the official notes it covers in-game and matchmaking tests only. Use thumbnail personalization and ads for packaging, and save Experiments for when you reach about 1,000 daily users.

---

## Phase 5: Launch (from about Day 18)

### 5.1 Pre-launch checklist

- [ ] Content questionnaire submitted, rated Minimal, Mild or Moderate if you want under-16 players [05 §7.2].
- [ ] All-ages requirements done: verification, 2FA, and the 1,000-Robux fee or two months of Plus. Highly Engaged Player progress is visible on **Manage Audience** [05 §5.4].
- [ ] Avatars set to R15 Only. After launch, check the **U.S. 18+ eligibility checker** on the Creator Dashboard [05 §1.2].
- [ ] Thumbnails (at least 2 active), icon, details page and social links.
- [ ] All products created; prices load dynamically; every purchase grants correctly in the live test place.
- [ ] Funnel steps fire in a live session.
- [ ] Test place kept separate from the live game.
- [ ] **Timing:** Home traffic peaks every **Saturday**, and in summer and holidays [05 §5.1]. Launching on or just before a Saturday gets you peak traffic immediately; launching mid-week gives you a few days to fix bugs before the peak. Once you've done fresh-account and paid-tester testing, either works. The 30-day calendar launches on a Saturday to catch holiday traffic. He ships weekly updates on Saturdays [03-5].

### 5.2 Public launch or "beta"?

- What officially exists: early testers and playtesters (Manage access > Playtest), and an **"Exclude from Recommendations"** setting [05 §5.1, §7.2].
- What he describes: a "beta mode" that keeps you out of Home recommendations while you polish your stats on ad traffic [04-1]. File 05 doesn't confirm a feature by that name.
- **Recommendation: go public.** Ad players don't count toward ranking, there is no penalty for a weak start, and his data shows Home traffic clears the Highly Engaged Player bar much faster than ads alone [05 §5.1, 04-3].

### 5.3 Sponsored ads

**What ads do and don't do (official):**
- They bring real players whose behavior you can watch.
- They can speed up *retrieval*, getting your game considered for Home.
- They can help clear the Highly Engaged Player bar.
- They **don't affect ranking**: ad-acquired players are excluded from ranking signals [05 §4.1, §5.1].
- He reached the same conclusion: "just run more ads" doesn't save a game whose stats are weak [04-1].

| Setting | Recommendation | Source |
|---|---|---|
| Objective | **Plays** for learning and retrieval. Consider **"Qualify for Kids and Select"** specifically to clear the bar: it targets age-checked Highly Engaged Players, allows no targeting, costs more per play, and stops at the threshold. "Earnings" has limited availability. | [05 §4.1] |
| Budget | **Daily**, not lifetime. He uses **$16/day**; the official minimum is unconfirmed. Set a hard total cap (e.g., his $180). | [04-4, 04-3, 05 §4.1] |
| Audience | **All Players**, Roblox's recommended setting. Recent and Lapsed audiences need 10,000 and 20,000 players respectively, so they aren't available to a new game. | [04-4, 05 §4.1] |
| Creatives | All 10 of your thumbnails | [05 §4.1] |
| Bidding | Automatic only. Roblox discounts ads for engaging games. | [05 §4.1] |
| Payment | Card (USD, **18+ only**) or ad credits converted from Robux (13+, **irreversible**) | [05 §4.1] |
| Run length | At least **3 days**, ideally **7**. He cleared 500 Highly Engaged Players in **11 days for about $180**. The bar is now 100, but the notes have no data on what reaching 100 costs. | [04-4, 04-3] |

**Reading ad results:**
- Ads Manager shows Spent, Impressions, Clicks, Plays, **cost per play** and Earnings.
- Plays and earnings can lag up to **48 hours**.
- Refunds for invalid traffic arrive **16 days** after the campaign ends [05 §4.1].
- Expect weak early stats. He notes ad players are the cheapest available players, and some look like bots [04-1].

**When to stop (decision rules):**
1. **Pause at once** if a funnel step is broken or bounce is extreme. Fix the game first; spending more won't help [04-1, 05 §5.1].
2. The "Qualify for Kids and Select" campaign **stops itself** at the threshold [05 §4.1].
3. Stop the "Plays" campaign when **any** of these is true:
   - your budget cap is reached;
   - the bar is cleared and Home recommendation impressions are flowing;
   - his rule of thumb is met: Home recommendation impressions exceed sponsored impressions over 7 days (Acquisition → Impressions) [04-4].
4. **Expect Home impressions to dip** after an ad run. Roblox says this is not a penalty [05 §4.1].
5. After a meaningful update, a short new burst is fine **to get fresh players to watch**, not to change your rank.

### 5.4 The audience gate, as it actually works now

| Question | Answer (official unless marked) |
|---|---|
| What is gated? | Whether **Roblox Kids (5–8)** and **Roblox Select (9–15)** accounts can play your game. Until you pass, only age-checked 16+ users and Trusted Friends can [05 §5.4]. |
| What's the bar? | **100 unique plays from Highly Engaged Players in the last 60 days**, per the docs (2026-12-15). It started at 500, dropped to 250 on 2026-08-19, and the cut to 100 began rolling out 2026-11-19. **Check Manage Audience for your game's live bar.** [05 §5.4] |
| Who counts? | Age-checked users who meet unpublished requirements for account age, playtime in your game and platform spend. The spend requirement is a minimum purchase **anywhere on Roblox** in the last 60 days, so free-to-play games qualify. Counts update hourly [05 §5.4]. |
| Is it a ranking threshold? | **No.** You can get Home recommendations before passing it; he did [04-3, 05 §5.4]. |
| What else is required? | Verification, 2FA, the full questionnaire, and the 1,000-Robux fee or two months of Plus [05 §7.2]. |
| Is there a shortcut? | Expedited Review: 50,000 Robux, refundable, skips the bar [05 §7.2]. |
| Can I lose it? | The maintenance bar fell from 100 to 25 Highly Engaged Players on 2026-07-16 [05 §5.4]. |
| What did it cost him? | 11 days and about $180 of ads to reach 500. Progress was slow on ads alone and fast once Home traffic began [04-3]. |

### 5.5 What to watch in the first 72 hours

**Day 0–1**
- [ ] Play in live servers with real players. Watch where they hesitate [02-A].
- [ ] Read the feedback mailbox and Creator Hub → Audience Feedback [02-E].
- [ ] Watch for exploits and bugs, and **hotfix the same day** [03-5].
- [ ] Confirm ads are delivering (impressions and clicks are real-time) [05 §4.1].
- [ ] Confirm every funnel step is recording.
- [ ] Check for a **reduced-exposure banner** on the Creator Dashboard. It updates daily and flags issues such as non-unique metadata [05 §5.2].

**Days 2–3**
- [ ] **Onboarding funnel:** find the single biggest drop-off step [02-C, 02-E].
- [ ] **New-user first-session retention curve** (Engagement). Look for cliffs; he found one at 2:30 and reproduced it by playing to that point with a timer running [02-A].
- [ ] Split the funnel by **device**. His console completion was about 30% against 77% overall, which revealed a console-only bug [04-2].
- [ ] Track the Highly Engaged Player count on Manage Audience.
- [ ] Remember that dashboard data can lag 1–3 days [03-2, 04-4].

### 5.6 What to watch in the first 7 days

- [ ] **D1 by traffic source.** His *Build a Base and Steal* D1 was search 31%, friends 27%, Home recommendations 20% [03-3].
- [ ] **PTR and bounce** (under 60 s and 61–180 s), once Home impressions begin [05 §5.2].
- [ ] **Sales by product:** what sells, and what never sells [03-1].
- [ ] **Payer conversion** (share of daily users who pay) and **average revenue per daily user** [05 §6.2].
- [ ] **Experiences that share your players**, as a list of competitors to study [03-5].
- [ ] Whether your full analytics have unlocked (more than 10 daily users and 10 play hours for 7 days in a row) [05 §6.1].
- [ ] **Pick your first weekly update target** (Phase 6).

---

## Phase 6: The metrics loop (weekly, from about Day 22)

### 6.1 The signals that rank you now (official, since June 2026)

| Priority | Signal | Measured over | Source |
|---|---|---|---|
| **Most important** | **Play-through rate (PTR):** the share of players who play after seeing your game in Recommended For You | First sessions | [05 §5.2] |
| **Most important** | **First-play bounce rate** (lower is better) | Under 60 s; 61–180 s | [05 §5.2] |
| **Most important** | **Play days per user** | Day 1, Days 2–7, Days 8–28 | [05 §5.2] |
| **Most important** | **Playtime per user**, **capped at 60 minutes per user, per game, per day** | Day 1, Days 2–7, Days 8–28 | [05 §5.2] |
| Important | Intentional co-play days (friends via joins, invites, private servers) | Same windows | [05 §5.2] |
| Important | Qualified play sessions (filters out accidental clicks) | Same windows | [05 §5.2] |
| Important | Spend days per user | Same windows | [05 §5.2] |
| Important | Robux spent per user | Same windows | [05 §5.2] |

**How the measurement works** [05 §5.1–5.2]:
- **Who counts:** only the first sessions of players who **found you organically in Recommended For You**. The Days 2–7 and Days 8–28 windows follow those same players.
- **Timing:** new games get first-session signals right away, and the model predicts later behavior before it is observed.
- **Averages, not totals:** signals are per-player averages, so small games aren't disadvantaged.
- **No penalty for a weak start:** an old game can grow again.
- **Retention vs. monetization:** games strong in either one still get impressions; strong in both may get broader distribution. Roblox's advice: fix core gameplay first if retention is low.
- **Outside forces:** traffic also moves with Roblox's own algorithm changes, seasonality (Saturdays, summer, holidays) and competitors improving faster than you.

### 6.2 Diagnose each leak

| Symptom | Where to look | Likely cause | Fixes from the notes | Source |
|---|---|---|---|---|
| Low PTR | Acquisition → Home Recommendations | Weak or generic packaging, or a crowded market | New thumbnail **concepts** (2–3 a week); a clearer title; a twist that sets you apart from clones | [04-5, 01-E] |
| Low detail-page conversion | Acquisition, detail-page stat | Empty or repetitive details page | Fill it with your best images, each showing a different feature | [04-2] |
| High bounce under 60 s | Home Recs; first-session retention curve | The packaging promises something the opening doesn't show; slow start | Deliver the title's promise within 30 s; a short cutscene; show the goal within 5 s; cut UI | [03-3, 04-2, 02-C] |
| High bounce at 61–180 s | Onboarding funnel | Tutorial friction | Auto-equip; pre-stocked inventory; one mechanic at a time; fix the worst funnel step | [02-E] |
| Low Day 1 play days | D1 cohorts; progression funnel | Onboarding gaps; a wall at minutes 5–10; no reason to come back | Cheaper first upgrades; contextual tutorials; something to come back for (restocks, offline earnings) | [02-E, 02-D, 03-1] |
| Low playtime | Engagement; first-session retention curve | An unsatisfying loop; dead time | Juice every action; remove waiting; events tied to a collection index. Remember the 60-minute daily cap. | [02-A, 03-5, 05 §5.2] |
| Low Days 2–7 | Retention cohorts | Not enough content; nothing to show off | Social flex; weekly events; admin abuse events; deeper mechanics (not just more models) | [02-A, 04-2] |
| Low Days 8–28 | Retention cohorts | Shallow progression | A collection index; long-term goals; things players invest time in (bases); updates that **extend** content | [03-5, 04-2] |
| Low co-play | Home Recs co-play chart | Solo design | Invites; free or Plus-funded private servers; friend bonuses | [03-3, 05 §5.2] |
| Low spend days | Monetization | Only one-time passes | Repeatable consumables at impulse prices | [03-1] |
| Low payer conversion | Monetization | No cheap entry product; poor placement | A starter pack; 5–19 Robux impulse items; prompts at the moment of value | [02-A, 02-E, 03-1] |
| Low revenue per payer | Monetization | Nothing for big spenders | Higher tiers of your best seller; limited items with real caps | [02-A, 03-1, 02-E] |

**Split every metric by device and traffic source** before you decide anything [04-2, 03-3].

### 6.3 One change per update

1. **Pick one signal:** the weakest of the four "most important" ones against your dashboard's benchmark band [05 §6.1].
2. **Gather three kinds of evidence** [02-A, 03-5]:
   - what players say and do: watch live play, read the mailbox, read the Creator Hub feedback report;
   - the numbers: funnels and first-session curves, split by device and source;
   - competitors: what top games that share your players do differently.
3. **Write the hypothesis:** "If I add, remove or improve X, then signal Y improves, because of evidence A, B and C" [02-A].
4. **Ship that one change.** Bug patches go out separately [03-5].
5. **Wait for the right window:**
   - first-session signals (PTR, bounce, onboarding funnel): about 3 days of data;
   - Day 1: about 3–4 days;
   - Days 2–7: about 8–10 days;
   - Days 8–28: up to about 4 weeks.
   Compare 7-day windows for first-session curves [02-A, 05 §5.2]. These durations are my planning estimates from the window definitions plus his reports of 1–3 days of data lag.
6. **Keep it or revert it**, and log the result in a changelog sheet [02-A, 03-1].
7. **Once you reach about 1,000 daily users**, test with Experiments instead of before-and-after comparisons [05 §6.4].

**On his "update daily" habit.** Daily *patches* are fine. But stacking several metric-targeted changes into one week makes it impossible to tell which one worked. He himself says not to ship updates blindly [02-A].

### 6.4 Benchmarks and reference points

**Official:**
- Roblox publishes **no numeric targets**.
- Your dashboard compares you with games that have **similar players** (falling back to your genre, then all games when there's too little data), limited to games with **at least 100 daily users**. It shows the **50th–90th percentile band** [05 §6.1].
- The docs' example D1 band of 12.11%–18.73% is an **illustration, not a target**.
- Benchmarks **do not affect ranking** [05 §5.1].

**Practical target:** get each "most important" signal to at least the 50th percentile, then push one toward the 90th.

His numbers, as rough reference points only:

| Metric | His figure | Game and context | Confidence |
|---|---|---|---|
| First-session retention at 30 s / 1 min / 5 min | 95% / 87% / 65% | *Build a Base and Steal* [02-C] | Medium (dashboard, self-reported) |
| First-session retention he considers poor | 20–30% | Discord members' games; the time point isn't stated [02-C] | Low |
| D1, bad vs. after a fix | 6–8%, then about 16% | *Raise an Anomaly* [02-E] | Medium |
| D1 by source | Search 31%, friends 27%, Home 20% | *Build a Base and Steal* [03-3] | Medium |
| D7 | About 2–3.5%, expected to settle near 4% | *Build a Base and Steal* [03-3] | Medium |
| Bounce rate | 21–22%, then 15–16% (cutscene); 20%, then 10% | *Hack a Business* [03-2, 03-4]; *Boats Go Boom* [02-F] | Medium |
| Tutorial completion | 77% overall; console about 30% before a fix | *Hack a Business* [04-2] | Medium |
| Payer conversion | 0.3%, then 0.75% blended (about 2% U.S.) | *Build a Base and Steal* after a roller redesign [03-3] | Medium |
| Average revenue per daily user | About 1, then about 2 (probably Robux) | *Raise an Anomaly*, after adding whale items [02-E] | Low–Medium |
| Average playtime | 42 min, measured on a Sunday; sessions 15–20 min | *Build a Base and Steal* [03-3] | Medium |
| Revenue per CCU | About $5–6 per CCU per month once monetized [derived, at $0.0035] | His sim/tycoon games [03 §2.2] | Low |

---

## Phase 7: Monetization

### 7.1 Principles

- **Retention first.** Roblox says to fix core gameplay if retention is low, then work on monetization [05 §5.1]. He estimates success is about 80% idea and execution, 20% optimization [03-4].
- **Launch with the full catalog**, but **nothing in the first 90 seconds** [02-C, 02-E]. Adding whale items two weeks late was one of his regrets [02-E].
- **Sell relief from a real pain** (grinding, theft, missing out, low status) and make it feel like a must-have [03-1].
- **Use consumables for anything people would buy again.** "Spend days per user" is an official "important" ranking signal, which backs his preference for consumables [05 §5.2, 03-1].
- **Protect the economy:**
  - no auto-collect pass, no auto-roll, no roll-speed upgrades;
  - no cheap currency;
  - don't give out rare items too freely during admin abuse;
  - nothing so overpowered it breaks progression [03-1, 03-3, 02-E].
- **Never let monetization override gameplay.** Keep free alternatives so the game isn't heavily pay-to-win [03-5].

### 7.2 Product types and revenue shares (official)

| Product | What you receive | Notes | Source |
|---|---|---|---|
| Passes | **70%** | Selling another creator's pass in your game: you get 10%, they get 60% | [05 §2] |
| Developer products (consumables) | **70%** | Priced from 1 Robux upward | [05 §2] |
| Paid private servers | **70%** | Changing the price **cancels all active subscriptions** | [05 §2] |
| Subscriptions (Robux) | **70% every month** | Minimum 49 Robux; one price change per 60 days | [05 §2] |
| Subscriptions (local currency) | **70% in month 1, 100% from month 2** | $2.99–$14.99 tiers; needs ID or phone verification; unavailable in some countries | [05 §2] |
| Paid access (Robux) | 25–1,000 Robux; share assumed 70% | No refunds. **Not recommended for a first game** (my recommendation) | [05 §2] |
| Paid access (local currency) | 50% / 60% / 70% at $9.99 / $29.99 / $49.99 | Needs ID | [05 §2] |
| Avatar items sold in your game | **40%** to you as the game owner; 70% if the item is your own UGC | | [05 §2] |
| Robux transfers in your game | **10%** | Only Plus subscribers can send transfers | [05 §2] |

**Prices adjust automatically, so script for it** [05 §2.1–2.2]:
- **Regional pricing** is on by default for passes. Prices range from 30% to 100% of your default; your percentage share doesn't change, but you earn it on the lower price.
- **Plus subscribers get 10% off, rising to 20%** from their third consecutive month. **Roblox pays the discount**, so on a 100-Robux item you still get 70, an effective 78% or 88%. Read prices through `MarketplaceService` so Plus players see the right price.
- **Price optimization** needs about **60,000 transactions in 30 days**. It isn't for a new game.

### 7.3 Consumables vs. passes

| Use a consumable (developer product) when… | Use a pass when… |
|---|---|
| The benefit can sensibly be bought again: 2x offline earnings, a speed boost, instant hatch, 24-hour protection, a skip | The benefit is permanent and doesn't need repeat purchases: an extra slot, a permanent cosmetic or a VIP perk |
| You want more spend days per player [03-1, 05 §5.2] | You want a high-priced "whale" item [02-A] |

He moved "2x offline earnings" from a planned pass to a 19-Robux consumable, and it became a top seller [03-1].

### 7.4 Pricing ladder

**Prices he actually gives:**
- Speed multiplier **tier 1 at 5 Robux** (about 61,000 sales), **tier 2 at 9 Robux**, scaling to about tier 12 [02-E].
- **2x offline earnings: 19 Robux** [03-1, 02-A].
- **Three pack tiers**, like small, medium and large fries: Starter, Pro, OP [02-A].
- **Limited item: 1,000 units at 1,000 Robux**, which became the #2 seller [02-E]. Earlier limiteds were capped at about 100–150 units [03-1].
- **Ladder up your best seller:** +10 speed, then +30, then +100 for whales [03-1].

**Illustrative grid** (from the research notes' synthesis, **not his**; validate with your own data) [03 §2.1]:
- impulse items: about 19–49 Robux;
- core consumables: about 49–149;
- whale packs: about 299–999+.

Space the tiers so the bigger packs look like better value.

### 7.5 Placements

- **HUD shop button** (the baseline) and a **"+" next to the currency display** [03-1].
- **At the moment of value.** Prompt "2x offline earnings" when the player steps on the collection pad and sees the pile [03-1].
- **Where players walk.** Put in-world product stands at busy spots. His paid 24-hour base lock, placed at the base entrance where players walk in, became the #1 seller within 1–2 days [03-1].
- **A Robux option when short.** When a player can't afford an upgrade with in-game cash, offer a Robux option [03-3].
- **Insufficient-funds fallback.** He opens the shop automatically on about the **third** failed attempt, capped at **3–5 times per session**. He notes developers generally agree not to auto-open the shop on the *first* failure. Even his capped version is a pressure tactic aimed at a young audience. If you use it, keep it capped and easy to dismiss [03-1, 03 §3].
- **Never during onboarding** [02-C].

### 7.6 Whale items

- Bigger tiers of your best seller [03-1].
- **Limited cosmetics with a real, enforced cap.** Fake scarcity is deceptive [03 §3].
- Items aimed at your actual audience. He added a cuter limited when he saw about 50% of players were female [02-E].
- A scarce, pricier version of the most powerful consumable, which became his best-selling food [02-E].
- **Avoid:** cash packs priced cheap (he regretted selling cash packs), and anything that breaks progression [02-E, 03-1].

### 7.7 Paid random items: avoid them at launch, or comply fully

Anything random bought **directly or indirectly** with Robux counts: eggs, spins, keys, Robux-bought gems spent on rolls, **luck boosts and pity systems**. All of these require **published odds before purchase** and **alternatives for restricted users** [05 §7.1]. His *Build a Base and Steal* roller offered Robux rolls to players short on cash, sold luck upgrades for Robux, and **rigged the first roll to flash rare pets**. The notes flag all three as high-risk [03 §3]. For a first game, keep all randomness **free** (no disclosure needed) or skip it. Full rules are in Section 3.

### 7.8 Platform payouts beyond your own sales

**Creator Rewards** (replaced Premium Payouts on 2025-07-24) [05 §3]; [doc](https://create.roblox.com/docs/creator-rewards):
- **Daily Engagement Reward:** you get **5 Robux per Active Spender per day** who plays **10+ minutes** in your game, provided your game is **one of the first 3 games** they open that day.
  - An Active Spender has spent **$9.99+ on Roblox in the past 60 days** and is not a new or returning user.
  - Every game is enrolled automatically.
  - Implication (my inference): give regular players a reason to open your game *first* each day, such as daily restocks, offline earnings to collect, or a daily reward.
- **Audience Expansion Reward:** you get **35% of the first $100** a **new or returning** player spends anywhere on Roblox in their first 60 days.
  - They must reach your game through your **Share Link**, your game's direct link, or a search for its **exact name**, and play 10+ minutes.
  - Your game must average **100+ daily users** over those 60 days, and you must be **ID-verified**.
- **60-day hold** on all Creator Rewards.

**Roblox Plus** ($4.99/mo; replaced Premium for new sign-ups 2026-04-30) [05 §2.1]; [doc](https://create.roblox.com/docs/production/monetization/roblox-plus):
- **Referral bonus:** prompt sign-ups with `PromptRobloxSubscriptionPurchase`. You earn **250 Robux a month for each new subscriber's first 3 paid months**, up to 750, after a 60-day hold. Free trials don't count.
- **Private servers:** Plus subscribers get paid private servers free. You still earn up to **100 Robux per subscriber** (70% of your price, capped at 100) once they spend **60+ minutes in 30 days** in a server they created. Roblox evaluates each subscriber's top 5 servers across the platform.
  - Implication: a paid private server earns from Plus players and keeps co-play friction low for them. Making servers free for everyone maximizes co-play but forgoes this payout. Pick one, and remember that changing the price later cancels active subscriptions.
- Plus subscribers average **2x the playtime and 7x the Robux spend** of other users [05 §2.1].

**U.S. 18+ DevEx rate** [05 §1.2]; [doc](https://create.roblox.com/docs/production/monetization/18-plus-devex-rate):
- **$0.0054 instead of $0.0038** per Earned Robux, **42% more**.
- **What qualifies:** developer products, passes, Robux subscriptions, private servers, and (since 2026-09-21) paid access in Robux.
  - The buyer must be a **U.S. player age-checked as 18+**; VPN users are excluded.
  - **In-game avatar items don't qualify.**
- **The R15-only condition:** every player character must spend 100% of active playtime as an R15 avatar ("R15 Only" in Avatar Settings), a qualifying custom human rig, or a custom non-human rig. **Any R6 spawn or swap makes the game ineligible.** NPCs aren't checked.
- **How to qualify:** there's no application. Check the eligibility checker on the Creator Dashboard.
- **Optional:** `Player:PromptAgeCheck()` can prompt players to age-check.
- **Not additive with the Plus incentive.** You get whichever is higher.
- He claimed about 25% U.S. 18+ players in one game [03-6].

**Rewarded video ads** [05 §4.2]; [doc](https://create.roblox.com/docs/production/promotion/rewarded-video-ads):
- **Game must:** be public and unrestricted; contain no free-form creation, strong language, romance or social hangouts with private spaces; have an approved questionnaire; and average **2,000+ unique visitors a month**.
- **You must be:** 13+, with 2FA and ID verification.
- **Rules:** the player opts in by button; the reward is granted immediately and must be a **developer product**, never Robux or anything random; an ad can't be a forced gate to progress.
- **Rates:** Roblox publishes none.
- **Audience:** only users 13+ see these ads.

**Immersive ads** (billboards, portals, video in your world): the same 2,000+ visitor and verification requirements, paid on the 25th of the following month [05 §4.2].

**Pre-roll video ads** were announced at RDC26 as "coming soon." The notes found no docs page, so treat them as unconfirmed [05 §4.2].

### 7.9 Launch-day product list

| # | Product | Type | Price | Placement | Why | Source |
|---|---|---|---|---|---|---|
| 1 | **Starter pack** (cash plus a small boost or cosmetic, once per player) | Developer product (once) or pass | "Cheap," exact price not given; illustrative 19–49 Robux | Shop, and offered after the first session milestone | Turns a player into a payer | [02-A] |
| 2 | **Boost ladder** (speed or income), tiers 1–3 at launch | Consumable | 5 and 9 Robux (his), then higher | Upgrade board or treadmill | Cheap, stacking entry purchases | [02-E, 03-1] |
| 3 | **2x offline or idle earnings** | Consumable | **19 Robux** (his) | Prompt on the collection pad | Bought at the moment of value | [03-1] |
| 4 | **Instant or skip** (hatch, timer) | Consumable | Illustrative 19–49 Robux | Wherever the player waits | Relieves waiting | [02-E] |
| 5 | **Pain relief with a free version** (e.g., 24-hour protection alongside a free 60-second lock) | Consumable | Mid tier; no price given | Busy spot (base entrance) | Became his #1 seller within 1–2 days | [03-1] |
| 6 | **Three packs: Starter, Pro, OP** | Developer products | One in each band of the illustrative grid | Shop, "+" button | Lets each player pick a size | [02-A] |
| 7 | **One permanent pass** (e.g., extra slot or VIP cosmetic) | Pass | Core or whale band | Shop | A permanent premium perk for big spenders | [02-A] |
| 8 | **Limited cosmetic with a real stock cap** | Developer product with enforced stock | e.g., 1,000 units at 1,000 Robux (his), or 100–150 units | Shop and an in-world display | Status and scarcity | [02-E, 03-1] |
| 9 | **Paid private server** (or free, as a deliberate choice) | Private server | Your choice. Plus users get it free and still earn you up to 100 Robux each | Menu | Co-play plus Plus payouts | [05 §2.1] |
| 10 | **Roblox Plus prompt** | `PromptRobloxSubscriptionPurchase` | 250 Robux a month to you for each subscriber's first 3 paid months | Shop tab, never pushy | Referral income | [05 §2.1] |
| 11 | **Robux option when short of cash** | Developer product | Matches the cash price | When the player can't afford an upgrade | A Robux sink at the point of need | [03-3] |

**Do not launch:**
- an auto-collect pass [03-1];
- cheap currency packs [03-1, 02-E];
- paid random rolls without compliance [05 §7.1];
- overpowered items that break progression [02-E].

---
## Phase 8: Live ops (from launch onward)

### 8.1 Two tracks [03-5]

| | **Patches** | **Updates** |
|---|---|---|
| How often | As needed, even daily | Weekly (later every two weeks) |
| What | Bugs, exploits, balance changes, small shop fixes | One planned change aimed at one ranking signal, plus new content or an event |
| Rule | Ship exploit fixes the same day | Playtest with your core testers first. Never ship at the last minute |

### 8.2 Weekly calendar

**His "ideal" week** for a team [03-5]:
- **Saturday:** ship the update or event, and plan the next one.
- **Sunday:** assign the work.
- **Monday–Wednesday:** build and review.
- **Thursday:** the update is ready.
- **Friday:** internal playtest, then a playtest with the core group.
- **Saturday:** ship.

Saturday also matches Roblox's weekly Home traffic peak [05 §5.1].

**Solo-with-Claude version** (my adaptation; the times are planning estimates):

| Day | What to do |
|---|---|
| **Saturday** | Ship the update and start the weekend event. Snapshot last week's numbers in your changelog. |
| **Sunday** | Pick **one** signal and hypothesis (Phase 6). Write a half-page change spec for Claude. |
| **Monday–Wednesday** | Build it with Claude in the **test place**. |
| **Thursday** | Fresh-alt playthrough. Run on a phone and a console. Fix. |
| **Friday** | Core playtesters (8–10 of your most dedicated players [03-5]) in the test place. Final fixes. |
| **Every day (15–30 min)** | Exploits, bugs, mailbox and Creator Hub feedback, ad spend, the Manage Audience count, the reduced-exposure banner. Patch as needed. |

### 8.3 Events

- **Admin abuse events.** These are live sessions where the developer uses admin powers to spawn items and chaos for everyone in the server. His biggest peaks both came during them: *Build a Base and Steal* about 60K CCU, *Raise an Anomaly* about 20K [02-C, 02-E]. He names them as a D7 lever [02-A, 04-2].
  - **Don't over-give.** Handing out good items too often during admin abuse damaged his economy [02-E].
- **Random events tied to a collection index** raise playtime and return visits [03-5]. Remember the 60-minute daily cap on the playtime signal [05 §5.2].
- **In-world event content**, such as an admin tower obby with rarer rewards, or a biome rotation (he planned one every 15 minutes) [03-3].
- **Restocks and timers** create reasons to come back [02-D].
- **Use Roblox's own surfaces** [05 §5.3]:
  - Events on the Game Details Page (up to 5 thumbnails per event).
  - Live Events on Home.
  - Experience notifications and in-game opt-in prompts.
- **Rules** [05 §7.4, §5.2, §7.2]:
  - No contests or sweepstakes with Robux or real-money prizes outside Roblox's own systems.
  - No giveaway language in your title or description.
  - Resubmit the content questionnaire if an update changes your answers.

### 8.4 Content that moves retention

- Each weekly update should **extend** content (new interactions, deeper progression, an index), not just add one skin or more models [03-5, 04-2].
- With the 28-day window, give players goals for weeks 2–4 [05 §5.2].
- Better teams plan content months ahead. A one-week plan is the minimum [03-5].

### 8.5 Community and Discord

- **Links:** your Discord can appear **only** among the up-to-3 social links on the details page or your profile. Only **age-verified 16+** users can see them, and you can never put a link or handle inside the game [05 §7.4].
- **Minors:** Discord's minimum age is 13. Keep any interaction with minors in **public channels** and follow both platforms' safety rules [03 §3].
- **What to run:** a bug-report channel; polls; a private forum where you plan updates with your core players [03-5].
- **Listening posts** [03-5]:
  - the Creator Hub → Feedback **"full report,"** an AI summary of player feedback;
  - your group's community page (mostly younger kids, mostly complaints);
  - small YouTubers. Search your game's name on YouTube, sort by upload date, and watch kids' 10-view iPad recordings to see where they get stuck.
- **Watch every creator video** about your game and lean into the moments they clip [02-C].
- **Be present yourself.** Players notice a developer in the server [03-5].
- **Filter suggestions.** Kids are players, not designers; don't build every request, especially requests for free rare items [03-5].
- **Ask your core players what else they play**, for example by checking the server tags they wear on Discord. That's competitor research [03-5].
- **Treat testers well**, and they will follow you to your next game [02-E].

---

## Phase 9: Scaling (Month 2 onward)

### 9.1 When to hire

- **Hire when quality or time is your bottleneck and the game already earns enough to pay people on time.** Paying on time is his "ironclad" rule [03-6]. (The hiring trigger is my synthesis.)
- He thinks reliable talent is the biggest bottleneck in Roblox development [03-4, 04-6]. His early mistakes were expensive:

| Hire | Cost | Outcome |
|---|---|---|
| An Upwork developer who only wanted a commission | $4,000 | A flop with no design help |
| A full-time programmer and modeler | $1,500/mo each | He says he overpaid |
| A template | $600 | A flop |

Source: [03-4].

### 9.2 Who to hire [04-6]

- **T-shaped people:** deep in one skill and useful in others. Examples are a scripter who also does UI and animation, or a builder who also models.
- **A lean team of 2–4**, in your **time zone**.
- **Order of work:** art, builds and UI for the core loop come **before** the programmer starts. Programmers do better in a finished world than an empty one.
- **Age limits on collaborators.** Team Create requires age checks for collaboration. By default an 18+ owner can collaborate with **16+** people only; anyone younger needs Trusted Friends or parental permission [05 §7.3]. He notes much Roblox talent is around 14 [04-6].

### 9.3 Where to find people

| Source | Notes | Source |
|---|---|---|
| **Roblox Talent Hub** (create.roblox.com/talent) | Roblox's official hiring and portfolio board. Not available under 13. Per a help-center snippet, Roblox isn't responsible for disputes over paid roles. **He never mentions it.** | [05 §8] |
| **Twitter/X** | His top channel. Post your work publicly; one post got about 2.8K impressions and a hire within the hour (he had an audience) | [04-6] |
| **YouTube** | Under-used for hiring, in his experience | [04-6] |
| **Mutual connections** | One top developer he cites won't hire anyone with fewer than 30 mutual Discord connections | [04-6] |
| **Community Discords** | His server has a "featured talent" channel. That's a conflict of interest, since he benefits from deal flow | [03-4] |
| **QA Central Discord** | For playtesters | [03-2] |
| **Upwork** | His $4,000 flop came from here. Vet for design input, not just code | [03-4] |

### 9.4 Contracts and payment checklist [04-6, 03-2, 02-E]

- [ ] **Run a small paid sample task** before hiring.
- [ ] **Sign a written contract** with a **statement of work** listing every model, build, UI screen and system. Walk away from anyone who won't sign.
- [ ] **Agree payment terms:** pay on completion where your reputation allows; **50% upfront at most**; **never 100% upfront** (the one time he did, the work came about 2 weeks late).
- [ ] **No scope creep.** New work means a new contract.
- [ ] **Brief clearly:** a style guide, AI reference images, links to reference games, Loom videos and a Trello card per system.
- [ ] **Pay on time.** Contractors plan their lives around it [03-6].
- [ ] **Hire fast and part ways fast.** Pay for work already done [02-E].
- [ ] **Put revenue shares in writing.** He says unknowns who offer "percent only" deals aren't taken seriously [04-6].

### 9.5 Money and structure

- Wallet currently covers only **sole proprietors**. Group, business and LLC wallets are on the 2027 roadmap [05 §1.3]. Plan how you'll pay collaborators before money arrives.
- Keep tax forms valid (W-9 or W-8). Missing information triggers 24% backup withholding in Wallet [05 §1.1, §1.3].
- Before buying or selling a game, check Roblox's current Terms; the notes flag game-sale marketplaces as a risk area [01 §3.3].

### 9.6 Game #2 strategy

- **Reuse your own systems** (data saving, shop, analytics, onboarding framework, event system) in a **new, original** game.
  - Reusing your own thumbnails is officially fine.
  - Place files that closely resemble existing games are treated as "non-unique" and lose exposure; Roblox favors whichever game had the unique metadata or place file first [05 §5.2].
- **Pick a new market** with the Phase 1 process. Keep the games-to-watch sheet going [01-D].
- **Learn from his pivot.** Simulators lasted him about a month, so he moved toward one-player-type designs with longer lives [02-E, 02-F]. His motto was to use quick games to build cash, then fund bigger ones [02-E].
- **Pace.** Top developers ship roughly one game a week [04-6]. That's aspirational for a beginner; one new game a month while game #1 runs on patches is a realistic step (my suggestion).
- **Keep game #1 live.** Small games can keep earning passively for months [01-A].

### 9.7 When to abandon a game

*Synthesized rule. Neither he nor Roblox gives a formula.*

| Situation | Decision |
|---|---|
| At least one "most important" signal is at or above your benchmark's 50th percentile and still improving after updates | **Keep investing** |
| Signals are flat, but the game earns steadily with little work | **Maintenance mode**: patches only. His first game and its reference game earned passively for months [01-A] |
| After about **4 weekly cycles** (about a month), **none** of PTR, bounce, play days or playtime has moved toward the benchmark band, and you have no evidence-backed hypothesis left | **Move on** to game #2. Leave the game published: Roblox says there's no penalty for a weak start and old games can grow again [05 §5.1] |
| The market has become crowded with copycats and your twist no longer stands out | Move on, or mutate the fantasy [01-E] |
| Ad and contractor costs exceed revenue for a month with no clear fix | Stop spending and switch to maintenance |

**Counterpoint:** he tells of a developer who quit a polished game, after which a competitor's near-identical version with a small map change reached 10K CCU [03-2]. Make sure you've tried the onboarding, progression and packaging fixes before you quit.

---

## 3. Compliance and originality checklist

### Paid random items (loot boxes) [05 §7.1]; [doc](https://create.roblox.com/docs/production/monetization/paid-random-items)

- [ ] **What counts:** anything random bought **directly or indirectly** with Robux. That includes eggs, spins, chests, keys or gems bought with Robux, potions of random length, fusion, **luck boosts and pity systems**.
- [ ] **Before purchase, show every possible outcome and its odds** as percentages that add up to 100%.
  - A labeled "Details" or "Info" pop-up is fine. **A bare (i) icon is not.**
  - Luck boosts must state their numeric effect, and the displayed odds must update while a boost is active.
  - Pools of unique items must update the remaining odds.
  - Every outcome must give the player some benefit.
- [ ] **In restricted regions,** where `PolicyService:GetPolicyInfoForPlayerAsync()` returns `ArePaidRandomItemsRestricted = true`, give those players one of these alternatives:
  - a free way to earn the item;
  - a fixed, disclosed order of outcomes;
  - a direct purchase at expected value;
  - hiding or blocking the item (with a message);
  - teleporting the player away.
- [ ] Block paid trading where `IsPaidItemTradingAllowed` is false.
- [ ] **Never rig a paid roll's preview** to suggest better odds than the real ones. The notes flag his rigged first-roll teaser as high-risk [03 §3].
- [ ] Rewarded-ad rewards **can't be random** [05 §4.2].
- [ ] Free random rewards (no Robux involved anywhere) need no odds disclosure.

### Off-platform links and community [05 §7.4]

- [ ] **No links, handles or "join our Discord" text inside the game.**
- [ ] Use only the up-to-3 social links on the details page or profile. You must be age-verified 16+, and only age-verified 16+ users see them.
- [ ] **No real-money trading** and no off-platform sales of Robux, accounts or items.
- [ ] **No Robux or real-money contests** outside Roblox's own systems.

### Young audiences [05 §7.2–7.3, 03 §3]

- [ ] Answer the content questionnaire **accurately**, and resubmit it when updates change your answers.
- [ ] Remember that chat requires an age check and is limited to similar ages. Don't design the game around chat.
- [ ] Keep any off-platform contact with minors in public channels. Discord is 13+.
- [ ] Make scarcity real. Advertised "limited" stock must be enforced.
- [ ] **Avoid pressure patterns aimed at kids:**
  - repeated auto-opening shops;
  - fake countdowns;
  - selling protection from harm the game itself creates, without a meaningful free alternative.
  He kept a free 60-second lock next to the paid 24-hour one [03-1, 03 §3].
- [ ] Rewarded-ad games can't include romance, strong language or social hangouts with private spaces [05 §4.2].

### Originality and IP (reuse genres and mechanics; make an original game) [05 §5.2, §7.5; 01 §3.3]

- [ ] **Fine to reuse:** a genre, a mechanic, a core loop or a broad fantasy (tycoon, hide-and-seek, fishing with a twist, "+1" mechanics).
- [ ] **Never copy** another game's art, models, UI, audio, code, **place files**, **thumbnails** or **names**.
- [ ] **Never use** leaked or "uncopylocked" files or bought templates without a clear license.
- [ ] **No trademarked names or characters** (games, brands, films) in titles, thumbnails or content.
  - Generic descriptions like "Be a Sniper" or "airport security" are the safer pattern.
  - Real logos, like the McDonald's and Apple logos in his thumbnail, are a risk.
- [ ] **Know the takedown process.** Rights holders file removal requests through **Rights Manager** (up to 250 links each), and claims appear in your **"Claims Against Me"** tab. Under the Community Standards, content is removed on a **valid copyright or trademark takedown**, and "confusingly similar" content falls under Repetitive and Misleading Content. A "three-strike" rule is claimed only by SEO blogs and is **unconfirmed**.
- [ ] **Know the discovery penalty.** Games whose metadata or place files closely resemble existing games are **not prioritized in recommendations** and may rank lower in search, and ads for them "might not be effective." A banner on the Creator Dashboard tells you when reduced exposure applies.
- [ ] **Thumbnails and metadata must accurately reflect the game.** No clickbait.
- [ ] **Licensed IP** is possible only through Roblox's IP licensing program [05 §7.5].

### Money and identity

- [ ] Use your legal name on DevEx and Tipalti. Keep a W-9 or W-8 on file [05 §1.1].
- [ ] Turn on 2FA (needed for Wallet payouts, ads programs and all-ages publishing) [05 §1.3, §4.2, §7.2].
- [ ] Never use bots or encourage alt accounts; Creator Rewards penalties include forfeiture and termination [05 §3]. Bots are also exactly what the Highly Engaged Player check screens out [04-3].

---

## 4. Key numbers

Confidence: **High** = official doc; **Med** = official but flagged, or his on-screen dashboard; **Low** = self-reported, second-hand or a third-party estimate. [derived] = arithmetic on figures in the notes.

### Official: earnings and payouts

| Number | What | Source | Confidence |
|---|---|---|---|
| $0.0038 per Robux | Standard DevEx rate since 2025-09-05 ($114 per 30,000) | [05 §1.1] | High |
| $0.0035 per Robux | Legacy rate, for Robux earned before 2025-09-05; used in all his math | [05 §1.1] | High |
| $0.0054 per Robux | U.S. 18+ rate on qualifying purchases (R15-only games), live 2026-06-08 | [05 §1.2] | High |
| 26.6% → 37.8% | Creator's effective share of U.S. 18+ in-game spend | [05 §1.2] | High |
| 30,000 Robux | DevEx minimum per request; one request per calendar month | [05 §1.1] | High |
| About 10 / 5 business days | First and later DevEx payout times | [05 §1.1] | High |
| 2026-12-03; mid-2027 | Wallet rollout start; end of U.S. DevEx | [05 §1.3] | High |
| Up to 30 days; 24% | Wallet hold; backup withholding without valid tax info | [05 §1.3] | High |
| About 5 days / 60 days | Hold on passes and products / on Creator Rewards and Plus bonuses | [05 §1.4] | High |
| 70% | Your share of passes, developer products, private servers and Robux subscriptions | [05 §2] | High |
| 70%, then 100% | Local-currency subscriptions (month 1, then month 2 onward) | [05 §2] | High |
| 40% / 70% | Avatar items sold in your game / your own UGC sold in your game | [05 §2] | High |
| 10% | Robux transfers sent inside your game | [05 §2] | High |
| 49 Robux | Minimum subscription price | [05 §2] | High |
| 30–100% | Regional price range relative to your default price | [05 §2.2] | High |
| About 60,000 transactions in 30 days | Data needed for price optimization | [05 §2.2] | High |
| $4.99/mo; 10% → 20% | Roblox Plus price; subscriber discount (Roblox pays it) | [05 §2.1] | High |
| 250 Robux/mo × 3 (up to 750) | Plus referral bonus per new subscriber | [05 §2.1] | High |
| Up to 100 Robux | Per Plus subscriber who spends 60+ min in your paid private servers within 30 days | [05 §2.1] | High |
| 2x / 7x | Plus subscribers' playtime / Robux spend compared with other users | [05 §2.1] | High |
| 5 Robux/day | Creator Rewards per Active Spender (10+ min; among their first 3 games that day) | [05 §3] | High |
| $9.99 in 60 days | Spending that makes someone an "Active Spender" | [05 §3] | High |
| 35% of the first $100 | Creator Rewards for new or returning players you bring in (game needs 100+ daily users on average) | [05 §3] | High |
| 2,000+ monthly unique visitors | Eligibility for rewarded video and immersive ads | [05 §4.2] | High |
| 6–30 s | Length of a rewarded video ad | [05 §4.2] | High |

### Official: discovery, publishing and analytics

| Number | What | Source | Confidence |
|---|---|---|---|
| 28 days (D1, D2–7, D8–28) | Ranking-signal window since June 2026 (was 7 days) | [05 §5.2] | High |
| Under 60 s; 61–180 s | The two first-play bounce bands | [05 §5.2] | High |
| 60 min per user per game per day | Cap on the playtime-per-user signal | [05 §5.2] | High |
| About 100 | Games in each player's personal Home list | [05 §5.1] | High |
| About 40% | Share of the weekly top-100 RFY games created in the last 3 months | [05 §5.3] | High |
| About 20% | Share of playtime going to the top 10 games, Q2 2026 (down from 30%) | [05 §5.3] | High |
| 500 → 250 → 100 | Highly Engaged Player bar for Kids and Select (2026-08-19; rollout from 2026-11-19) | [05 §5.4] | High (check your page) |
| 60 days; updated hourly | Highly Engaged Player window; count refresh | [05 §5.4] | High |
| 25 | Highly Engaged Players needed to keep eligibility | [05 §5.4] | High |
| 1,000 Robux | Refundable fee for all-ages publishing, per game | [05 §7.2] | High |
| 50,000 Robux | Expedited Review, refundable (was 100,000) | [05 §7.2] | High |
| 2 consecutive months | Plus or Premium alternative to the fee | [05 §7.2] | High |
| 2 days | Minimum account age to publish | [05 §7.2] | High |
| 5 / 10 | Never-released games you can publish per day / early testers allowed | [05 §7.2] | High |
| 64%; 34 / 37 / 29% | Share of daily users who are age-checked; their split under 13 / 13–17 / 18+ | [05 §5.4] | High |
| >10 daily users and 10 play hours, 7 days running | Unlocks all analytics metrics | [05 §6.1] | High |
| 50th–90th percentile; games with 100+ daily users | Benchmark band and comparison pool | [05 §6.1] | High |
| 2+ thumbnails; +8.5% average QPTR | Thumbnail personalization requirement and test result | [05 §6.3] | High |
| 14–60 days; 1,000 daily users; 10,000 enrolled | Experiments length; the level below which tests struggle; the minimum for harm decisions | [05 §6.4] | High |
| Up to 3 | Social links (visible only to verified 16+ since 2026-06-30) | [05 §7.4] | High |

### Official: ads

| Number | What | Source | Confidence |
|---|---|---|---|
| Up to 10 | Thumbnails per campaign | [05 §4.1] | High |
| 10,000 / 20,000 | Players needed to target Recent / Lapsed audiences | [05 §4.1] | High |
| Up to 48 h; 16 days | Attribution lag on plays and earnings; invalid-traffic refunds after a campaign ends | [05 §4.1] | High |
| $5 | First-time card charge; the minimum daily budget is **unconfirmed** (an API example shows $5) | [05 §4.1] | Med |
| About 263 Robux per $1 credit | Robux-to-ad-credit conversion | [05 §4.1], second-hand | Low–Med |

### Official: platform scale

| Number | What | Source | Confidence |
|---|---|---|---|
| 138M (−9% YoY); $1.697B bookings (−12%); 30M monthly payers (−16%) | Q3 2026 platform figures | [05 §9] | High |
| $1.3M | Average 2025 earnings of the top 1,000 creators | [05 §9] | High |
| About $1.7B | Trailing 12-month creator DevEx, per RDC26 | [05 §9] | High |

### His numbers: ads and launch

| Number | What | Source | Confidence |
|---|---|---|---|
| $16/day | His daily ad budget, on a daily (not lifetime) budget | [04-4] | Med (his practice) |
| At least 3 days, ideally 7 | How long to run ads before judging | [04-4] | Low–Med |
| 11 days, about $180 | His spend to reach 500 Highly Engaged Players (*Hack a Business*) | [04-3] | Low–Med |
| About 45K vs. 950 | Visits from ads vs. plays from Home recommendations by then | [04-3] | Med |
| $100–200 | His earlier spend to reach the algorithm | [04-3] | Low |
| 10–20 | Creatives to prepare (now capped at 10 per campaign) | [04-4] | Med |
| 1.54% → 3.27% | Ad click-through after a rename plus new thumbnails (one case) | [04-4] | Low–Med |
| 2–3 per week; 10–15 min | Thumbnail testing pace; time per AI thumbnail | [04-5] | Med |
| About 60M | Impressions on his best thumbnail | [04-5] | Low |
| 24 h to about 3 days | Dashboard data lag after launch | [03-2, 04-4] | Med |

### His numbers: design and testing

| Number | What | Source | Confidence |
|---|---|---|---|
| 90 s / 30 s / 5 s | Onboarding window / deliver the title's promise / show the goal or threat | [02-C, 02-E, 03-3] | Med (heuristic) |
| About 15 s | *Grow a Garden 2* intro cutscene | [04-2] | Med |
| 5–10 min | Where progression walls hit, and when contextual tutorials should fire | [02-E] | Med |
| About 20% / about 40% | How much to change from a reference game / for a 100K-class hit | [02-D] | Low (his later games contradict it) |
| "10K CCU guaranteed" | His claim for doing all five viral traits well | [02-C] | **Low**; contradicted by his later flops |
| 2–3 testers × 1,000–2,000 Robux × about 3 h | Paid progression testing | [02-E] | Med |
| 8–10 | Core playtester group | [03-5] | Med |
| 7–9 | Tutorial iterations on *Build a Base and Steal* | [02-C, 03-3] | Med |
| About 2 h + the next day | How long to play each reference game | [01-A, 01-D] | Med |
| 500K+ | Search volume he looks for (tool accuracy unknown) | [01-F] | Low |
| About 80% mobile; 30% console | Device split in his games | [02-B, 02-F, 03-4] | Low–Med |

### His numbers: monetization and revenue

| Number | What | Source | Confidence |
|---|---|---|---|
| 5 / 9 Robux (about 61,000 sales at tier 1) | Entry price ladder for the boost product | [02-E] | Med |
| 19 Robux | 2x offline earnings (consumable) | [03-1] | Med |
| 1,000 units × 1,000 Robux; 100–150 units | Limited-stock whale items | [02-E, 03-1] | Med |
| 3rd attempt; 3–5 per session | Cap on his insufficient-funds auto-shop | [03-1] | Med |
| 0.3% → 0.75% (about 2% U.S.) | Payer conversion after redesigning the roller | [03-3] | Med |
| About 1 → about 2 | Average revenue per daily user after adding whale items (units probably Robux) | [02-E] | Low–Med |
| 72 h × $0.0035 × 10 | How his "$/mo" figures are built | [03, derived] | High (the arithmetic) |
| $25K → $119K → $131K/mo | *Build a Base and Steal* run-rate snapshots | [03-3 to 03-5] | Low–Med |
| 38K peak; 60K during admin abuse | *Build a Base and Steal* CCU | [03-4, 02-C] | Med |
| About $6K → $28.9K → $30–35K/mo | *Hack a Business* run-rate snapshots | [02-A, 03-1, 03-2, 03-4] | Low–Med |
| "$44K/mo"; lifetime about $10–12K below that; 235 CCU a month later | *Raise an Anomaly* | [03-6, 02-E] | Med (he corrected himself) |
| 6 months, about $20K, 6K peak | *Boats Go Boom* flop | [02-F] | Med |
| $500–800/mo; also "$12K cost, about $3K revenue" | His first game (the two claims conflict) | [01-A, 03-4] | Low |
| About $5–6 per CCU per month | Revenue once monetized, in his genre [derived, at $0.0035] | [03 §2.2] | Low |
| About 2x | How far revenue-estimate sites can undercount, per one developer's anecdote | [01-B] | Low |

---

## 5. First 30 days: action calendar

Day 1 is **Wednesday 2026-12-16**. If you start later, keep the day numbers and shift the dates.
- **Holidays:** Days 9–10 are Dec 24–25 and Day 17 is Jan 1. Move those tasks if you need the days off.
- **Why launch around Day 18:** Roblox lists holidays as a traffic peak [05 §5.1], so this catches part of the holiday period.
- **If the build slips:** move launch back a week rather than cutting testing. Don't build privately for more than about 4 weeks.

### Week 1: Set up, research, decide (Days 1–7, Dec 16–22)

| Day | Do this | Done when |
|---|---|---|
| 1 (Wed 12/16) | Phase 0: verify your email; turn on 2FA; complete the age check; verify your ID if 18+; decide personal account or group; install Studio; connect Claude through the MCP server or Assistant. **Choose your route to all-ages publishing**: buy 1,000 Robux for the refundable fee, or start Plus today (it needs 2 months, so it won't be ready within 30 days). Create two Google Sheets: "games to watch" and "changelog." | The accounts checklist in 0.1 is ticked |
| 2 (Thu) | Research sprint 1: RoTrends top-moving games and genre pages. Log 10 rising games. | 10 rows in the sheet |
| 3 (Fri) | Research sprint 2: itch.io, CrazyGames, Coolmath, Steam, TikTok; Roblox autocomplete for 5 keywords. | 10–20 candidates total |
| 4 (Sat 12/19) | Play the top 2 reference games for about 2 hours each. Score them with the 1.4 checklist and break them into the "house" blocks. | Two filled scorecards |
| 5 (Sun) | Next-day revisit of both games. Play a third. Diagnose each market's phase. | Market notes |
| 6 (Mon) | Score the shortlist with the 1.6 rubric and gates. **Pick one idea.** Write the pitch sentence. | Idea chosen |
| 7 (Tue) | Write the **one-page design** (2.9), including a 90-second onboarding script, a milestone timeline and the product list. Draft 3 titles. | Design doc finished |

### Week 2: Prototype and build (Days 8–14, Dec 23–29)

| Day | Do this | Done when |
|---|---|---|
| 8 (Wed 12/23) | Gray-box prototype of the core loop with Claude in one session. Have 2–3 people play it. | The loop is fun for 5 minutes, or you've changed the design |
| 9 (Thu) | Architecture with Claude: folder plan, economy config module, RemoteEvents, R15 Only setting. | Skeleton runs |
| 10 (Fri) | Player data save/load; currency; the core loop on the server. | Progress survives a rejoin |
| 11 (Sat 12/26) | Upgrades (buy 1 and buy max); progression milestones; leaderboard; visible plots or bases. | You can progress for 15 minutes |
| 12 (Sun) | Onboarding sequence (one mechanic at a time, no HUD at first, auto-equip, a "wow" moment) plus funnel events for every micro-step. | Funnel steps fire in a Studio test |
| 13 (Mon) | Contextual tutorial triggers; juice (sounds, VFX, camera shake); mobile UI pass. | Playable on the phone emulator |
| 14 (Tue) | Shop: developer products and passes, prices read dynamically, a receipt handler that grants once; HUD button and "+" pathway; feedback mailbox; Plus prompt. | Test purchases grant correctly |

### Week 3: Test, package, launch (Days 15–21, Dec 30–Jan 5)

| Day | Do this | Done when |
|---|---|---|
| 15 (Wed 12/30) | Publish a **separate test place**. Fresh-alt playthrough with a timestamped log. Exploit spam test. Ask Claude to review the remotes for exploits. | Log written; exploits fixed |
| 16 (Thu) | **2–3 paid testers** (about 3 hours each, logging cost and time per unlock). Phone and tablet test; console if you can. | Tester logs received |
| 17 (Fri 1/1) | Rebalance with Claude using the tester logs and your milestone targets. Remove any wall at minutes 5–10. **Make 10 thumbnails** (Canva → AI → qptr.io), an icon and details-page images. Final title. | 10 thumbnails pass the phone check |
| 18 (Sat 1/2) | Content questionnaire; all-ages requirements (fee, ID, 2FA); social links; at least 2 active thumbnails. **Go public.** Start ads: daily budget about $16, All Players, all 10 creatives, total cap about $180. | Game live; ads delivering |
| 19 (Sun) | Play in live servers. Read the mailbox. Hotfix bugs and exploits. Check that funnels are populating. | No game-breaking bugs |
| 20 (Mon) | First funnel read: find the biggest drop-off step. Check the first-session retention curve and the device split. | Biggest leak identified |
| 21 (Tue) | Fix onboarding **only if a step is broken**; otherwise keep observing. Check Manage Audience and the reduced-exposure banner. | Notes in the changelog |

### Week 4: Measure, improve, decide (Days 22–30, Jan 6–14)

| Day | Do this | Done when |
|---|---|---|
| 22 (Wed 1/6) | Review D1 by source, PTR and bounce once Home impressions start, and sales by product. Write **one hypothesis** (Phase 6). | Hypothesis written |
| 23 (Thu) | Build the change in the test place. Re-test on a fresh alt and a phone. | Change ready |
| 24 (Fri) | Core playtesters run the test place. Add the remaining purchase pathways (in-world stand, capped insufficient-funds fallback) and an event hook. | Approved by testers |
| 25 (Sat 1/9) | **First weekly update** plus a small event (an admin abuse session; don't over-give). Snapshot the numbers. Decide on ads: stop if your cap is hit, or once the Highly Engaged Player bar is cleared and Home impressions flow. Consider the "Qualify for Kids and Select" objective if you're still below the bar. | Update shipped |
| 26–27 | Daily patches only. Read Creator Hub feedback, watch small-YouTuber videos of your game, run a Discord poll. | Feedback summarized |
| 28 (Tue 1/12) | Check whether the full analytics have unlocked (more than 10 daily users for 7 days). Compare signals to the benchmark band. | Benchmark table filled |
| 29 (Wed) | Measure the update's first-session effect, then keep or revert it. Plan the next week's hypothesis. | Changelog updated |
| 30 (Thu 1/14) | **Month-one review.** Use the 9.7 decision table (keep investing, maintenance, or start game #2 research). Check DevEx or Wallet progress toward the first cash-out. | Decision written down |

---

## 6. Open questions: verify these in Creator Hub before acting

| # | Unknown | Where to check |
|---|---|---|
| 1 | **The live Highly Engaged Player bar for your game** (docs say 100; the November post said "begin lowering"), and the undisclosed criteria (minimum purchase, playtime, account age) | Creator Hub → your game → Publish Settings → **Manage Audience** [05 §5.4] |
| 2 | Whether the 1,000-Robux fee is refunded 90 days after eligibility or after keeping 25 Highly Engaged Players for 60 days (the docs conflict) | The Publish and Kids and Select docs; your payment record [05 §7.2] |
| 3 | The **minimum ad budget** and the **Robux-to-ad-credit rate** (about 263, second-hand) | Ads Manager budget screen and conversion preview [05 §4.1] |
| 4 | Whether the **"Qualify for Kids and Select"** objective is available to you, and its cost per play | Ads Manager → objectives [05 §4.1] |
| 5 | Whether his "beta mode" exists as he describes it, versus "Exclude from Recommendations" and the Playtest tab | Game settings in Creator Hub [04-1, 05 §5.1] |
| 6 | Your game's eligibility for the **U.S. 18+ rate** | The Creator Dashboard eligibility checker [05 §1.2] |
| 7 | Whether you're in a Wallet rollout wave, and whether Wallet needs 30,000 Earned Robux to open (docs say no; one summary says yes) | Creator Hub → Finances; the Wallet doc [05 §1.3] |
| 8 | Exact durations for a "qualified play" and for PTR, and the relative weights of the ranking signals | Not published; watch the Discovery doc [05 §5.2, §11] |
| 9 | Rewarded and immersive ad earning rates; whether pre-roll ads have launched | Not published; check the ad docs and DevForum [05 §4.2] |
| 10 | Whether thumbnail personalization has switched from QPTR to PTR | Thumbnails doc [05 §6.2] |
| 11 | Repeat-infringer and strike policy (the Terms of Use couldn't be fetched) | Roblox Terms of Use [05 §7.5] |
| 12 | **Third-party tools**: what RoTerminal (?) and Creator Exchange (?) actually are, and how accurate RoTrends, RoThumbs (?) and qptr.io are | Test them yourself; none are official [01, 04] |
| 13 | Your own device split (his "80% mobile" isn't official) | Analytics → filter by device |
| 14 | How to pay testers or contractors in Robux within Roblox's rules (the notes don't cover it) | Roblox Terms and Creator Docs |
| 15 | Talent Hub terms beyond the tools page | create.roblox.com/talent [05 §8] |
| 16 | AnalyticsService function names for funnel events (listed here from general knowledge, not the notes) | Creator Docs → Analytics → Funnels |
| 17 | Retail Robux prices, for budgeting testers and the fee | The Roblox store |
| 18 | When DevEx ends outside the U.S. (to be announced per region) | DevEx doc, DevForum [05 §1.3] |

---

## Appendix A: Source key

**Notes files:**
- 01 = `01_ideas_market_research.md`
- 02 = `02_design_retention_virality.md`
- 03 = `03_monetization_liveops_revenue.md`
- 04 = `04_algorithm_ads_thumbnails_production.md`
- 05 = `05_official_roblox_facts.md`

All 24 videos are from the YouTube channel Tizzy RBLX (@TizzyRBLX12), 2026.

| Code | Video title | Date |
|---|---|---|
| 01-A | How to find AND STEAL Roblox game ideas before they blow up! | 2026-05-11 |
| 01-B | This AI-Made Roblox Game is PRINTING Money (Steal His Strategy) | 2026-05-13 |
| 01-C | I paid a top dev $300 to teach me how he finds Roblox game ideas... | 2026-05-19 |
| 01-D | Only the top 1% of Roblox developers know this... | 2026-05-29 |
| 01-E | The #1 Reason Nobody Finds Your Roblox Game (How To Get Players) | 2026-06-06 |
| 01-F | 5 Ways to Steal Viral Roblox Game Ideas (Before They Blow Up) | 2026-12-11 |
| 02-A | How to Improve Your Roblox Game Stats FAST | 2026-06-10 |
| 02-B | How I Make My Roblox Games Go Viral Everytime | 2026-06-29 |
| 02-C | I Found 5 Things That Guarantee a Viral Roblox Game | 2026-07-28 |
| 02-D | Roblox Game Design Explained Like You're 5 Yrs Old | 2026-09-23 |
| 02-E | I Made 3 Viral Roblox Games in a Row (Here's What I Wish I Knew Sooner) | 2026-10-14 |
| 02-F | I Made 4 Viral Roblox Games in a Row (The Harsh Truth) | 2026-11-28 |
| 03-1 | Roblox Game Monetization Explained Like You're 5 | 2026-06-15 |
| 03-2 | My Roblox game makes $28,910/mo, here's what I learned... | 2026-07-06 |
| 03-3 | I Made ANOTHER $25,070/mo Roblox Game (13.1k CCU) | 2026-07-13 |
| 03-4 | My Roblox Game Makes $119,300/mo (38K CCU, here's how) | 2026-07-20 |
| 03-5 | How I Keep My $131,230/mo Roblox Game Alive (Live Ops Tutorial) | 2026-08-05 |
| 03-6 | I made ANOTHER $44,052/mo roblox game (3rd one in a row) | 2026-09-14 |
| 04-1 | The Roblox Algorithm Explained Like You're 5 Years Old | 2026-05-16 |
| 04-2 | BIG UPDATE! New Roblox Algorithm Changes June 2026 | 2026-06-20 |
| 04-3 | Roblox's 500 Highly Engaged Players Update Explained Like You're 5 | 2026-06-01 |
| 04-4 | Roblox Sponsored Ads Explained Like You're 5 Years Old | 2026-05-23 |
| 04-5 | How I Make High Quality Roblox Thumbnails with AI | 2026-06-24 |
| 04-6 | How to pump out high quality Roblox games FAST | 2026-05-26 |

"[03 §3]" or "[01 §3.3]" refers to a notes file's own credibility or IP-risk section. Game names marked (?) were probably mis-heard in the auto-captions; the notes give best readings.

**Key official pages (all cited in file 05):**
- [DevEx](https://create.roblox.com/docs/production/monetization/developer-exchange)
- [U.S. 18+ rate](https://create.roblox.com/docs/production/monetization/18-plus-devex-rate)
- [Wallet](https://create.roblox.com/docs/production/monetization/wallet)
- [Creator Rewards](https://create.roblox.com/docs/creator-rewards)
- [Roblox Plus](https://create.roblox.com/docs/production/monetization/roblox-plus)
- [Discovery](https://create.roblox.com/docs/discovery)
- [Discovery FAQ](https://create.roblox.com/docs/discovery-faq)
- [RFY changes, DevForum 2026-06-15](https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575)
- [Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select)
- [Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager)
- [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads)
- [Immersive ads](https://create.roblox.com/docs/production/monetization/immersive-ads)
- [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [Social media links](https://create.roblox.com/docs/production/promotion/social-media-links)
- [Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails)
- [Experiments](https://create.roblox.com/docs/production/experiments)
- [Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard)
- [Collaboration](https://create.roblox.com/docs/projects/collaboration)
- [Studio MCP](https://create.roblox.com/docs/studio/mcp)
- [Rights Manager](https://create.roblox.com/docs/production/publishing/rights-manager)
- [Community Standards](https://about.roblox.com/community-standards)

## Appendix B: Glossary

| Term | Meaning |
|---|---|
| **CCU** | Concurrent users: players in your game at one moment |
| **DAU** | Daily active users |
| **RFY / Home recs** | "Recommended For You," the personalized sort on Roblox's Home page |
| **PTR** | Play-through rate: the share of players who play after seeing your game in RFY |
| **QPTR** | Qualified play-through rate. Removed from RFY ranking in June 2026; still used for thumbnail personalization |
| **First-play bounce** | The share of new RFY players who leave within 60 s (or 61–180 s) |
| **D1 / D7 / D28** | Day-1, day-7 and day-28 retention or play-day windows |
| **HEP** | Highly Engaged Player: an age-checked user with recent Roblox spend and playtime in your game. 100 unique HEP plays in 60 days unlock Kids and Select (per the docs) |
| **Kids / Select** | Roblox account tiers for ages 5–8 and 9–15 (Select also includes unverified self-declared 9+ accounts) |
| **Developer product** | A purchase that can be bought repeatedly (a consumable) |
| **Pass** | A one-time permanent purchase |
| **Payer conversion (PCR)** | The share of daily users who buy something |
| **ARPPU / ARPDAU** | Average revenue per paying user / per daily active user |
| **Earned Robux** | Robux that can be cashed out through DevEx or Wallet |
| **Admin abuse event** | A live event where the developer uses admin powers to spawn items or chaos for everyone in the server |
| **MVP** | Minimum viable product: the smallest playable version that tests the core loop |
| **Twist / mutation** | The meaningful change that makes your game different from its reference game |
