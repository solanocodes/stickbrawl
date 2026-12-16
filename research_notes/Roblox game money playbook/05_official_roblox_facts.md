# 05 — Official Roblox facts: creator economy, discovery, policy (as of 2026-12-16)

Purpose: a reference for fact-checking advice from a Roblox developer YouTuber. Sources are official Roblox pages unless marked **[2nd-hand]**. Items I could not confirm are marked **[UNCONFIRMED]**. Most create.roblox.com doc pages listed here carried a `last_updated` stamp of 2026-12-15 when I read them. DevForum and investor items carry their own dates.

Abbreviations: DevEx = Developer Exchange, RFY = Recommended For You (Home sort), HEP = Highly Engaged Player, PTR = play-through rate, QPTR = qualified play-through rate, O18 = over 18.

---

## 0. The biggest 2025–2026 changes (older advice is likely wrong on these)

| Change | Date | Source |
|---|---|---|
| DevEx rate raised from $0.0035 to **$0.0038** per Earned Robux (+8.5%) | 2025-09-05, 10am PT | [DevForum](https://devforum.roblox.com/t/increasing-devex-creators-will-now-earn-85-more/3920159) |
| Premium Payouts (Engagement-Based Payouts) and Creator Affiliate **ended** and were replaced by **Creator Rewards** | 2025-07-24 | [EBP doc](https://create.roblox.com/docs/production/monetization/engagement-based-payouts), [DevForum](https://devforum.roblox.com/t/introducing-creator-rewards-earn-more-by-growing-the-community/3777628) |
| Age check needed to use **any chat**: live in AU/NZ/NL 2025-12-03, global **2026-01-07** | Nov 2025 to Jan 2026 | [DevForum](https://devforum.roblox.com/t/age-checks-to-access-chat-studio-team-create-and-links-on-roblox/4079702), [Newsroom](https://about.roblox.com/newsroom/2025/11/roblox-requires-age-checks-limits-minor-and-adult-chat) |
| **Roblox Plus** ($4.99/mo) replaces Premium for new sign-ups | 2026-04-30 | [Newsroom](https://about.roblox.com/newsroom/2026/04/introducing-roblox-plus-subscription) |
| **U.S. 18+ DevEx rate $0.0054** for eligible games (R15) | Announced 2026-04-30; live 2026-06-08 | [DevForum](https://devforum.roblox.com/t/introducing-the-us-18-devex-rate-earn-42-more-on-spend-from-18-us-players/4607091), [doc](https://create.roblox.com/docs/production/monetization/18-plus-devex-rate) |
| **Roblox Kids (5–8) / Roblox Select (9–15)** account tiers. A game reaches under-16s only after passing a **Highly Engaged Player evaluation** | 4 countries 2026-05-19; global 2026-06-16 | [Doc](https://create.roblox.com/docs/production/publishing/kids-and-select), [DevForum](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717) |
| RFY signals moved from a **7-day to a 28-day** window. **QPTR removed** and replaced by PTR plus first-play bounce rate | Announced 2026-06-15 (tested from about April) | [DevForum](https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575), [Discovery doc](https://create.roblox.com/docs/discovery) |
| HEP entry threshold: **500, then 250 (2026-08-19), then 100 (rollout began 2026-11-19)** | 2026 | See §5.4 |
| **Roblox Wallet**: daily USD payouts for U.S. 18+ sole proprietors. **DevEx to end in the U.S. in mid-2027** | Announced 2026-09-11 (RDC26); rollout began 2026-12-03 | [Doc](https://create.roblox.com/docs/production/monetization/wallet), [DevForum](https://devforum.roblox.com/t/introducing-roblox-wallet-and-card-get-paid-faster/4865505) |

---

## 1. Developer Exchange (DevEx) and Roblox Wallet

### 1.1 DevEx today ([doc](https://create.roblox.com/docs/production/monetization/developer-exchange))
- **Standard rate: $0.0038 per Earned Robux**, which is $114 per 30,000 Earned Robux.
- **Legacy rate: $0.0035** applies to Robux earned **before 2025-09-05 10am PT** ($105 per 30,000). Legacy balances cash out first.
- **U.S. 18+ rate: $0.0054** per Earned Robux on qualifying sales (see §1.2). It is cashed out first.
- **Minimum to cash out: 30,000 Earned Robux** per request.
- **Eligibility:**
  - At least 13 years old.
  - Roblox-verified email.
  - Valid DevEx Portal account. The portal is run by **Tipalti**.
  - IRS **W-9** (U.S.) or **W-8** (non-U.S.) on file.
  - Compliance with the Terms of Use and Community Standards.
  - Use your legal name. A name mismatch can cause rejection.
- **Process:**
  - Cash out under Creator Hub > Finances.
  - First-time participants get a Tipalti invite and must add a payment method and tax form **within one week**, or the request is declined and refunded.
- **Payout timing:** about **10 business days** for a first cash-out and about **5 business days** for returning participants, counted from completed portal registration, plus bank transfer time.
- **Frequency:** one completed request per **calendar month**.
- **What counts as Earned Robux:**
  - Sales of passes, developer products, subscriptions, paid private servers and paid access in Robux.
  - Roblox Plus incentives.
  - In-game ads (immersive and rewarded).
  - Creator Store and avatar-item sales.
  - Creator Rewards.
- **What doesn't count:**
  - Purchased Robux, monthly subscription grants and gift cards.
  - Trades and resales.
  - Robux received from transfers.
  - Pass sales in template games with no legitimate visits.
  - Moderated content.
- Roblox has final say on what counts as Earned Robux.

### 1.2 U.S. 18+ DevEx rate ([doc](https://create.roblox.com/docs/production/monetization/18-plus-devex-rate), [DevForum post by peraldon, 2026-04-30](https://devforum.roblox.com/t/introducing-the-us-18-devex-rate-earn-42-more-on-spend-from-18-us-players/4607091))
- **Rate:** $0.38 becomes **$0.54 per 100 Earned Robux** (+42%), effective **2026-06-08**.
- **Qualifying purchases:** developer products, passes, Robux subscriptions and private servers, bought by **U.S. players age-checked as 18+** (facial age estimation or government ID).
  - Location is based on U.S. economic location. VPN users are excluded.
  - Paid Access in Robux was added on 2026-09-21 (per the post's 2026-10-12 update).
  - **In-game avatar items do not qualify.**
- **Game eligibility:** player characters must spend 100% of active playtime as one of:
  - an R15 platform avatar, with Avatar Settings set to "R15 Only";
  - a qualifying custom human-form rig;
  - a custom non-human rig.
  - **Any R6 spawn or swap during active playtime makes the game ineligible.** NPCs are not evaluated.
  - There is no application. Eligibility is shown in an eligibility checker on the Creator Dashboard. Roblox runs ongoing compliance checks.
- **Age Check API (added 2026-10-12):** `Player:PromptAgeCheck()` and `Player.AgeChecked`, limited to one prompt per player per 15 minutes. Console and VR are not supported.
- **Stacking:** this rate and the Roblox Plus incentive are **not additive**. The creator gets whichever is higher.
- **Effective share of dollars spent:** Roblox's Q1 2026 letter says the effective earnings rate on O18 U.S. in-game spend rises **from 26.6% to 37.8%**. That is 70% × $0.0038 versus 70% × $0.0054, per $0.01 of Robux ([Q1 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026028882/ex991-q12026earningsshar.htm)).

### 1.3 Roblox Wallet, the DevEx replacement ([doc](https://create.roblox.com/docs/production/monetization/wallet), [DevForum 2026-09-11, update 2026-12-03](https://devforum.roblox.com/t/introducing-roblox-wallet-and-card-get-paid-faster/4865505))
- **Eligibility:**
  - 18+ and a **U.S. resident**.
  - **Independent creator (sole proprietor) only.** Groups, LLCs and corporations are not eligible yet.
  - No active ban and no active DevEx suspension.
  - Identity verification (SSN and government ID per the DevForum post).
  - Approval by the financial partner. Payment services are provided by **Airwallex US, LLC**.
  - Opt-in, rolled out in waves. **The rollout began 2026-12-03.**
- **How it pays:** new earnings are paid in **USD every business day** once their hold clears. No DevEx request is needed.
  - Rate: **$0.0038/Robux**, or **$0.0054** on eligible U.S. 18+ sales.
  - Holds last **up to 30 days** depending on the transaction (the DevForum post says the default is 30 days), and some can be longer.
  - Robux earned before opening a Wallet remain DevEx-eligible until DevEx ends in your region.
- **Two-factor authentication is required** before any payout.
- **Tax:** a W-9 means no withholding. Missing or invalid tax info triggers **24% backup withholding**, and payouts can pause for up to 180 days.
- **Buying Robux from the Wallet:** $0.0038 each ($38 per 10,000), capped at **30,000 Robux/month** at launch. These Robux are not DevEx-eligible. You can also pay for Roblox ads from the Wallet.
- **Bank links:** up to 5 bank accounts. A new bank account has a **$500/day** withdrawal limit for 72 hours.
- **DevEx sunset:** "We'll transition away from DevEx in **mid-2027 in the U.S.**" Other regions keep DevEx longer, and end dates will be announced per region.
- **2027 roadmap:** group and business wallets, 13+ creators with parental consent, international payouts with optional local currency, and the **Roblox Card** (a debit-style card, select markets).
- **[UNCONFIRMED]** One summary of the DevForum post listed "at least 30,000 earned Robux" as a Wallet requirement. The Wallet doc's eligibility list does not include it. The 30,000 minimum is documented only for DevEx.

### 1.4 Holds and escrow for other earnings
- **Robux subscriptions, passes and developer products:** the hold is "approximately 5 days" ([Subscriptions doc](https://create.roblox.com/docs/production/monetization/subscriptions)).
- **Local-currency subscriptions:** 30-day hold.
- **Paid access in Robux:** escrow up to 7 days.
- **Paid access in local currency:** escrow at least 60 days, paid monthly via Tipalti.
- **Creator Rewards and Plus sign-up bonuses:** 60-day hold.
- **Immersive ads:** paid on the 25th of the following month.

---

## 2. Revenue share by product

| Product | What the creator receives | Source |
|---|---|---|
| **Passes** (your own, sold in your game) | **70%** of Robux spent. Roblox's 30% is the "Marketplace Fee." Selling **another creator's** pass in your game: you get a 10% affiliate fee and the pass creator gets 60%. | [Monetize your games](https://create.roblox.com/docs/monetize-experiences), [Get started: monetization](https://create.roblox.com/docs/get-started/monetization) |
| **Developer products** | **70%** (same Marketplace Fee). Price range 1 to 1 billion Robux. | Same as above; [Developer Products doc](https://create.roblox.com/docs/production/monetization/developer-products) |
| **Private servers** (paid, monthly Robux fee) | **70%** of the server price (per the Plus doc's worked examples). Changing the price **cancels all active private server subscriptions**. | [Private servers](https://create.roblox.com/docs/production/monetization/private-servers), [Roblox Plus doc](https://create.roblox.com/docs/production/monetization/roblox-plus) |
| **Subscriptions (in Robux)** | **70% every month**. Minimum 49 Robux. Regional pricing is always on. Price changes allowed once every 60 days, with 30 days' notice for increases. | [Subscriptions](https://create.roblox.com/docs/production/monetization/subscriptions) |
| **Subscriptions (in local currency)** | **70% in the first month, 100% from month 2 onward**, paid in Robux at $0.01 per Robux of base price after platform fees. Tiers: $2.99, $4.99, $7.99, $9.99, $14.99. Requires an account verified by ID or phone. Unavailable in AR, CN, CO, IN, ID, JP, RU, TW, TR, AE, UA and VN. Subscriptions can't be cross-sold and earn no affiliate fees. | [Subscriptions](https://create.roblox.com/docs/production/monetization/subscriptions) |
| **Paid access in Robux** | 25–1,000 Robux price range. The share isn't stated on the page; the general 70% applies **[assumed]**. No refunds. | [Paid access (Robux)](https://create.roblox.com/docs/production/monetization/paid-access-robux) |
| **Paid access in local currency** | **$9.99 tier: 50%; $29.99: 60%; $49.99: 70%**, minus taxes and VAT. Requires 13+ with a verified ID and a Tipalti-supported country. | [Paid access (local)](https://create.roblox.com/docs/production/monetization/paid-access-local-currency) |
| **Avatar items (UGC) on the Marketplace** | Progressive creator share: **30% at the item type's price floor**, rising to 50% at 2× and **70% at 6× or more**. | [Marketplace fees](https://create.roblox.com/docs/marketplace/marketplace-fees-and-commissions) |
| **Avatar items sold inside a game** | Item creator **30%**, game owner (affiliate) **40%**, Roblox **30%**. Selling your own UGC in your own game nets **70%**. | Same |
| **Limited resales** | Community resale: reseller 50%, original creator 10%, affiliate 10%, Roblox 30%. Reselling requires Plus or Premium. | Same |
| **UGC upload fees** | 80 Robux standard; 500 with an emissive mask; 200 for backgrounds. Generally non-refundable. There is also a refundable "publishing advance" whose amount varies. | Same |
| **Creator Store** (models and plugins, sold in USD) | **100% of net proceeds** after taxes and payment processing. Minimum price $4.99 for plugins and $2.99 for models. 30-day escrow. | [Get started: monetization](https://create.roblox.com/docs/get-started/monetization) |
| **Robux transfers in your game** (Plus subscribers only) | Your game gets **10%** of the Robux sent; the recipient gets 90%. The 10% is DevEx-eligible. | [Robux transfers](https://create.roblox.com/docs/production/monetization/robux-transfers) |
| **Commerce products** (physical goods via Shopify) | Creator must be 18+ with ID verification and a Shopify store. **Only U.S. users can buy**: 13+, or 18+ in Texas. | [Commerce products](https://create.roblox.com/docs/production/monetization/commerce-products) |

### 2.1 Roblox Plus and its creator incentives ([doc](https://create.roblox.com/docs/production/monetization/roblox-plus), [Newsroom 2026-04](https://about.roblox.com/newsroom/2026/04/introducing-roblox-plus-subscription))
- **Price and timing:** $4.99/month globally, launched 2026-04-30. **Premium closed to new sign-ups.** Existing Premium members keep their stipend and trading, but lost the 10% Robux-purchase bonus on 2026-05-30.
- **Subscriber discount:** **10%** on passes, developer products, subscriptions, paid access and avatar items, rising to **20% from the 3rd consecutive month**.
  - **Roblox pays the discount, so the creator still earns 70 Robux on a 100-Robux item.** The effective share is 78% at a 10% discount and 88% at 20%.
  - Prices must be read through `MarketplaceService` (not hard-coded), or the UI shows Plus users the wrong price.
- **Sign-up bonus:** use `PromptRobloxSubscriptionPurchase`. You earn **250 Robux per month for the subscriber's first 3 paid months (up to 750 Robux per new subscriber)**. Free trial periods don't count, and there is a 60-day hold.
- **Paid private servers:** Plus users get paid private servers free. The creator earns **up to 100 Robux per subscriber** when that subscriber spends **at least 60 cumulative minutes in 30 days** in a paid server they created.
  - The payout is 70% of the server price, capped at 100.
  - It is evaluated over the subscriber's top 5 servers across Roblox.
- **Scale:** the Q3 2026 letter says "millions" of subscribers, who average **2× the playtime and 7× the Robux spend** of non-Plus users ([Q3 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm)).

### 2.2 Regional pricing, price optimization and price testing
- **Managed pricing** ([doc](https://create.roblox.com/docs/production/monetization/managed-pricing)) is one opt-in that combines regional pricing and price optimization.
  - New games and new items are enrolled by default.
  - Subscriptions, private servers and developer servers are regionalized automatically.
- **Regional pricing** ([doc](https://create.roblox.com/docs/production/monetization/regional-pricing)):
  - Prices are bounded at **30% to 100% of your default price**. They are never more than a 70% discount and never above the default.
  - Price is set by the user's "economic location" (VPN use, billing history, account history).
  - It is on by default for passes.
  - The revenue-share percentage doesn't change, but you earn on the lower price.
  - `GetUsersPriceLevelsAsync` returns a level from 1 to 1000; 1000 is full price.
- **Price optimization** ([doc](https://create.roblox.com/docs/production/monetization/price-optimization)):
  - Automated price tests for **passes and developer products only** (not subscriptions).
  - Needs enough data: "in most cases … **at least 60,000 transactions over the previous 30 days**."
  - A test takes about **3 weeks**.
  - New prices are applied only if total revenue rises incrementally. Tests re-run at least every 90 days.
  - There is a 4-week price review period, during which 2% of users keep the original prices.
  - Prices must be dynamically scripted, and a "Dynamic Price Check" tool finds hard-coded prices.
- **In-game A/B tests (Experiments)** can also test pricing (§6.4).

---

## 3. Engagement-based earnings: Premium Payouts are gone; Creator Rewards replace them

- **Premium Payouts / Engagement-Based Payouts:** "Effective **July 24, 2025**, the Engagement-Based Payouts program is deprecated and has been replaced by the Creator Rewards program" ([EBP doc](https://create.roblox.com/docs/production/monetization/engagement-based-payouts)). **Any 2026 video still telling you to "get Premium players for Premium Payouts" is out of date.** New Premium sign-ups also ended on 2026-04-30.
- **Creator Rewards** ([doc](https://create.roblox.com/docs/creator-rewards); [announcement 2025-06-24](https://devforum.roblox.com/t/introducing-creator-rewards-earn-more-by-growing-the-community/3777628); live 2025-07-24; no 2026 change to the formula found):
  - **Daily Engagement Reward: 5 Robux** per Active Spender per day.
    - The Active Spender must play **10+ minutes** that day, summed across sessions.
    - Your game must be **one of the first 3 games** that user launches that day.
    - Playing longer than 10 minutes earns nothing extra. Every game is enrolled automatically.
    - "This payout may change in the future."
  - **Active Spender:** a user with **$9.99 USD or more** in qualifying purchases (Robux, Premium, UGC/experience subscriptions) in the **past 60 days**, who was not a new or reactivated user in that window.
  - **Audience Expansion Reward: 35%** revenue share on the **first $100** of a **new or reactivated** user's platform-wide qualifying purchases in their **first 60 days**. A reactivated user had no login for 60 consecutive days.
    - **Attribution** (the user must play 10+ minutes in that session) through one of:
      - your **Share Link**;
      - the game's **direct link** as their first session that day;
      - **searching the game's exact name** as their first session that day.
    - Your game must average **100+ DAU** over the 60 days after the user joins.
    - The creator must be **ID-verified** and in good standing.
  - **Payout:** issued as Earned Robux after a **60-day hold**. There is no program-level cap.
  - **Banned:** bots, encouraging alt accounts, impersonation. Penalties include forfeited rewards, removal or termination.
- **Other "free money" streams in 2026:** Plus private-server time and sign-up bonuses (§2.1), rewarded and immersive ads (§4.2), and Robux-transfer fees (§2).

---

## 4. Ads

### 4.1 Ads Manager: sponsored Home and search ads ([doc](https://create.roblox.com/docs/production/promotion/ads-manager), [Ads API guide](https://create.roblox.com/docs/cloud/guides/advertising))
- **Who can use it:** 13+ with a verified email.
- **Payment, two options:**
  - **Credit or debit card in USD (18+ only).** A $1 verification hold. First-time card users are charged $5 at submission, applied to the first bill. After that the card is billed whenever spend reaches a threshold that rises over time (example given: $100), or at month-end.
  - **Ad credits (13+).** Bought by converting Robux. **The conversion is permanent and irreversible.** Minimum purchase 1 ad credit. Robux earned at the U.S. 18+ rate convert first. Credits are spent in real time and charged once a day. Unused credits are refunded when a campaign ends. Ad credits are USD-denominated (the API uses micro-USD).
  - **[2nd-hand]** About **263 Robux per ad credit** (= $1 ÷ $0.0038). Roblox's docs don't print this number; Ads Manager shows a conversion preview.
- **Minimum budget [UNCONFIRMED]:** the Ads API guide's example error reads "must be at least 5000000 (minimum campaign budget)" (that is, $5.00). The same guide says to read the live minimum from `campaign-options` `budgetConstraints`. Treat $5/day as illustrative, not guaranteed.
- **Budgets:** daily or lifetime. Lifetime minimums apply per day. Auto-reload of credits is available.
- **Bidding:** **auto-bidding only**. You set budget and duration and Roblox computes the bid. "Ads system discounts" apply to games that are engaging.
- **Objectives:**
  - **Plays.**
  - **Earnings** (limited availability; API `ROBUX_SPEND`).
  - **Qualify for Kids and Select** (API `ENGAGEMENT`). It targets age-checked Highly Engaged Players, expects a higher cost per play, accepts **no targeting**, and stops automatically at the threshold. It launched 2026-06-16 as the "Engagement" beta.
- **Audiences:**
  - All Players.
  - New Players.
  - Recent Players (played in the last 30 days; only for games with **10,000 or more** recent players).
  - Lapsed Players (only with **20,000 or more** lapsed players).
  - Advanced targeting by location, age, gender, genre and device.
  - New/Recent/Lapsed audiences and genre and gender targeting reach only users eligible for personalized ads.
- **Creatives:** up to **10** 16:9 thumbnails per campaign, AI-generated thumbnails optional. Ads show on **Home and in search results** automatically.
- **Reporting:**
  - Impressions and clicks are real-time. Plays and earnings are attributed with up to 48 hours of delay.
  - Attribution windows: New users, 30 days. Recent (played in the last 7 days), the ad session only. Resurrected 7–29 days, 7 days. Resurrected 30+ days, 30 days.
  - Metrics include Spent, Impressions, Clicks, Plays, **CPP** (cost per play) and Earnings. Earnings shows Robux and USD at the DevEx rate, includes Creator Rewards, and excludes subscriptions.
  - Invalid-traffic refunds are applied 16 days after the campaign ends.
- **Ads and RFY:** "Running ads does not affect how your game ranks in Recommended For You."
  - Ad-acquired users are **excluded** from RFY signals, even if they later return through Home.
  - RFY impressions can dip after ads because those users count as "already acquired." Roblox says **this is not a penalty**.
  - Ads can still trigger RFY consideration at the *retrieval* stage (§5.1).
  - Source: [Discovery FAQ](https://create.roblox.com/docs/discovery-faq).

### 4.2 Ads that pay creators
- **Rewarded video ads** ([doc](https://create.roblox.com/docs/production/promotion/rewarded-video-ads)):
  - Full-screen, click-to-play, **6–30 seconds**.
  - Earnings = **EPM** (earnings per 1,000 impressions) × impressions.
  - **Shown only to users 13 and older** ([Ad integrations](https://create.roblox.com/docs/production/promotion/ad-integrations)).
  - **Game requirements:**
    - Public and unrestricted.
    - No free-form creation, strong language, romance, or social hangouts with private spaces.
    - An approved content questionnaire.
    - An **average of 2,000 or more unique visitors per month**.
  - **Publisher requirements:** **13+, 2FA and ID-verified**.
  - **Rules:**
    - Use an explicit opt-in button and a clear reward disclosure.
    - Grant the reward immediately.
    - The reward must be a **developer product**: no Robux, nothing randomized, nothing that inflates the economy.
    - Ads can't be a forced progress gate.
  - **"Join with Reward"** (a placement on the Experience Details Page, mobile-only) is in closed beta.
  - **Not published:** no official EPM rates or per-user caps **[UNCONFIRMED: any "$X per 1,000 views" figure a YouTuber quotes is not from Roblox docs]**.
- **Immersive ads** ([doc](https://create.roblox.com/docs/production/monetization/immersive-ads)): eligibility is **13+, ID-verified, 2FA, approved questionnaire and 2,000+ unique monthly visitors** (bots excluded). Earnings by format:
  - Click-to-play video: paid per view of at least 15 seconds.
  - Autoplay video: paid per impression (0.5 s or more of looking, 1.5% or more of the viewport, viewing angle 55° or less, 50% or more of pixels visible).
  - Image: paid per impression (1 s or more).
  - Portal: paid per successful teleport.
  - Paid on the **25th of the following month**. Fraud leads to clawback and suspension.
- **Pre-roll video ads [UNCONFIRMED as launched]:** announced at RDC26 (2026-09-11) as "coming soon": skippable mobile video while a game loads, with revenue shared and no integration needed. Plus subscribers won't see them ([RDC26 recap](https://devforum.roblox.com/t/rdc26-what-we-announced/4865880)). I found no docs page for them.

---

## 5. Discovery

### 5.1 How RFY works ([Discovery doc](https://create.roblox.com/docs/discovery), [Discovery FAQ](https://create.roblox.com/docs/discovery-faq))
- **Two stages.**
  - **Retrieval:** picks candidate games per user "based on key signals like engagement, retention, and monetization."
    - Traffic from sponsored ads, curation, search, charts, friends, teleports, notifications and social sharing can **accelerate consideration**.
    - "Games that have even a small number of people playing" can qualify. The retrieval minimum is "a very low minimum number of plays from any source."
  - **Ranking:** uses **only users who organically joined from the RFY sort on Home**.
    - "Roblox doesn't count the engagement, monetization, or retention of users first acquired from ads, curation, friends, search, social media, or any other source in the ranking stage."
- The list narrows to about **100 games** per user's Home.
- Explore/expand: the algorithm tests a game daily with new cohorts and scales up if they retain.
- **There is no penalty for a weak start.** Signals use a moving window, and old games can grow again.
- **Signals are per-user averages, not totals.** Roblox says small games are not disadvantaged.
- **Genre is not an explicit ranking factor.**
- **Benchmarks and "benchmark games" do not affect the algorithm.** They are only a comparison point in the dashboard.
- **Four factors drive Home impressions:**
  1. your game changes;
  2. Roblox algorithm changes;
  3. total Home traffic and seasonality (weekly peaks on Saturday, plus summer and holidays);
  4. competitors improving faster ("you update your game and drive your signals up 50%," but competitors improve more, so growth is minimal).
- **Retention vs. monetization:** games strong in only one of the two still get impressions. Games strong in both "might receive broader distribution." Advice: "If retention is low, focus on core gameplay first. Once retention is strong, improving monetization can help."
- **A custom thumbnail is required** to receive any Home recommendation impressions.
- **You can opt out:** "Exclude from Recommendations."

### 5.2 RFY signals since June 2026 ([DevForum 2026-06-15, BurningEmbar](https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575); [webinar transcript 2026-06-18](https://create.roblox.com/docs/videos/recommended-for-you-algorithm-q-a))

**What the post changed:**
1. The signal window grew **from 7 to 28 days**, measured over **Day 1, Days 2–7 and Days 8–28**.
2. **QPTR was removed.** It was replaced by **PTR** and **first-play bounce rate**. Staff said in the webinar that "QPTR has too high of a weight."
3. Roblox now publishes the **relative priority** of each signal, and the charts are in Creator Analytics.
   - The Home Recommendations dashboard went from 6 charts to 21, backfilled one month.

**What the post does not contain:**
- **No numeric thresholds.** There is no "500 players" or similar figure. The 500 figure is the Kids/Select gate (§5.4).

**Timing discrepancy:**
- The Q2 2026 shareholder letter says the 28-day update happened "in April." The Q1 letter (2026-04-30) called it a test.
- Treat April as the test or rollout and **June 15 as the public announcement**.

**Official priority order (Discovery doc):**

| Priority | Signal | Windows |
|---|---|---|
| **Most important** | **Play-through rate (PTR):** the rate at which users play after seeing the game in RFY | none |
| Most important | **First-play bounce rate** (a **negative** signal) | under 60 s; 61–180 s |
| Most important | **Play days per user** | D1, D2–7, D8–28 |
| Most important | **Playtime per user**, **capped at 60 minutes per user, per game, per day** | D1, D2–7, D8–28 |
| Important | Intentional co-play days per user (friends via join, invites or private servers) | D1, D2–7, D8–28 |
| Important | Qualified play sessions per user ("filters out accidental clicks or quick bounces") | D1, D2–7, D8–28 |
| Important | Spend days per user | D1, D2–7, D8–28 |
| Important | Robux spent per user | D1, D2–7, D8–28 |

**How the signals are measured:**
- PTR and bounce rate measure **only first sessions of users acquired organically from RFY**.
- The D2–7 and D8–28 windows follow those same users even if they come back through Continue.
- Play days for D2–7 means the number of the 6 days played, on average.
- **New games don't wait 28 days.** First-session signals start immediately, followed by D1, then D2–7, then D8–28. The model also predicts later behavior before it is observed.

**Exact qualifying times [UNCONFIRMED]:** the docs don't define the session length for a "qualified play," or the seconds threshold PTR uses beyond "playing at least for a few seconds."

**Older doc text conflicts:** the [Acquisition doc](https://create.roblox.com/docs/production/analytics/acquisition) still says the algorithm "cares about" **D1 retention, average session time, payer conversion and ARPPU** against benchmarks. That is pre-2026 framing. The Discovery doc and FAQ are the current statement.

**Reduced exposure:** content gets **reduced exposure** for:
- leading with giveaways (for example "Robux! Play now!");
- metadata that doesn't match the content;
- **non-unique games** ("metadata and place files that closely resemble existing games … no longer prioritized … might rank lower in search");
- policy violations.

When reduced exposure applies, a **daily-updated banner** appears on the Creator Dashboard. For duplicates, Roblox prioritizes "the game that first added the unique metadata and/or placefile." Reusing your own thumbnails is fine.

### 5.3 Other surfaces
- **Home:** Continue Playing, Friends, **Sponsored**, curated sorts, **Standout Games** (hand-curated), Live Events and "Today's Picks."
- **Search:** semantic and natural-language search in supported languages. Ads also appear in search.
- **Discover/Charts:** top and trending sorts.
- **Notifications:** experience notifications and in-game opt-in prompts.
- **Game Details Page:** events (up to 5 thumbnails per event), similar-game recommendations, groups.
- **Acquisition sources tracked in analytics:**
  - Home recommendations, Continue play, Today's Picks, Home other, Friends.
  - Search (includes recommendations shown on detail pages).
  - Charts, Sponsored ads (including Sponsored Takeovers), Search ads, Portal ads.
  - Teleport, Other.
- Of the weekly RFY top 100 games by impressions, **about 40% were created in the last three months** ([Q3 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm)).
- The top 10 games had **about 20% of hours** in Q2 2026, versus 30% three years earlier ([Q2 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026051059/ex991-robloxq22026earnin.htm)).

### 5.4 The "500 highly engaged players" threshold: what it is, what it gates, how it's counted
**It is not a Recommended For You or discovery threshold.** It is the **evaluation bar for a game to become playable by Roblox Kids (ages 5–8) and Roblox Select (ages 9–15) accounts** ([Kids and Select doc](https://create.roblox.com/docs/production/publishing/kids-and-select)).

**Why it matters for reach:**
- Accounts that are **not age-checked and self-declare 9+ are placed in Select** until they age-check.
- So a game that hasn't passed evaluation is playable only by **age-checked users 16+** and Trusted Friends.
- Through Q3 2026, **64% of global DAUs had age-checked**. Of those, **34% are under 13, 37% are 13–17 and 29% are 18+** ([Q3 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm)).

**How a HEP is counted (official, deliberately incomplete):**
- A HEP meets requirements on "**account tenure, playtime in your game, and platform spend**."
- "Platform spend" means a **minimum purchase anywhere on Roblox in the last 60 days** plus time in your game in that window. **No spend in your game is needed. Free-to-play games count.**
- The bar is "**unique plays** by highly engaged **age-checked** users within a **60-day window**." It is evaluated **hourly**.
- Track it at **Creator Hub > game > Publish Settings > Manage Audience** (earlier called the "Audience Reach" tab).
- **[UNCONFIRMED / not disclosed]:** the minimum purchase amount, minimum playtime and account-age cutoff. The 2026-07-06 "relaxed" definition was not published either.

**Threshold timeline:**

| Date | Event | Source |
|---|---|---|
| 2026-04-16 | AMA: "500 highly engaged user play threshold" for Kids and Select. Games under 500 can't appeal the evaluation. | [AMA](https://devforum.roblox.com/t/ama-publishing-requirements-roblox-kids-select/4580953) |
| 2026-05-11 / 05-19 / 05-27 | Optional 1,000-Robux refundable fee added. Games with **500 or more HEP in the last 60 days** auto-qualified at the 4-country rollout (05-19). Games under **100** could lose eligibility. HEP definition clarified (05-27). | [Alternate requirements](https://devforum.roblox.com/t/alternate-publishing-requirements-for-roblox-kids-and-select/4630944) |
| 2026-06-16 | Global launch. "Engagement" ads objective in beta. Expedited Review launched at **100,000 Robux**. | [Global launch](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717) |
| 2026-07-06 | HEP definition relaxed. Roblox estimated **33% more** new games entering the catalog. | Same thread, update |
| 2026-07-16 | **Maintenance** bar lowered from **100 to 25** HEP. | Same thread, update |
| 2026-08-19 | **Entry** bar lowered from **500 to 250**. | [HEP 250](https://devforum.roblox.com/t/highly-engaged-player-threshold-drops-to-250/4820164) |
| 2026-09-11 | Expedited review cut to **50,000 Robux**. Creators under 18 can verify with facial age estimation instead of ID. Bans "reduced by nearly 40%." **250 to 100 planned for November.** | [Making Publishing Easier](https://devforum.roblox.com/t/making-publishing-easier-our-vision-and-whats-coming/4865780) |
| 2026-10-12 | Early testers (up to 10). One-question path to reach 16+. HEP counts refresh hourly. | [Simpler Path](https://devforum.roblox.com/t/a-simpler-path-to-publish-plus-invite-early-testers/4930524) |
| **2026-11-19** | "Starting today, we'll **begin lowering** the Highly Engaged Player Threshold from 250 to **100**." | Same thread, update |
| 2026-12-15 (docs) | Docs: "Evaluation process requires **100 unique plays from highly engaged players in the last 60 days**." | [Kids and Select doc](https://create.roblox.com/docs/production/publishing/kids-and-select) |

**Caveats:**
- The November post said Roblox would "begin lowering," so the change may be rolling out gradually.
- **Check your own Manage Audience page** for the live bar.

---

## 6. Analytics: official definitions

### 6.1 Access, benchmarks and segments ([Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard))
- **Access:** all KPIs unlock once a game has **more than 10 DAU and 10 play hours for 7 consecutive days**.
- **Benchmarks:**
  - The pool is "**games with similar players**." If there isn't enough data, it falls back to **Genre**, then **All experiences**.
  - Comparisons are with games of **at least 100 DAU**, updated daily.
  - Benchmarks are shown as the **50th–90th percentile band**. Example: a D1 benchmark of 12.11%–18.73% means 50% of similar games are at or below 12.11% and 10% are at or above 18.73%.
  - Benchmarked KPIs: all **Retention** KPIs, **average session time**, **ARPPU, ARPDAU, conversion rate**, and **play-through rate**.
  - "Overall success" KPIs (DAU, revenue, etc.) are compared with the **top 1,000 games by 30-day playtime** (games at least 30 days old), in tiers of Top 200, 500 and 1,000.
  - The **Benchmarks API** returns percentiles 10, 50 and 90. It is experimental ([doc](https://create.roblox.com/docs/cloud/guides/analytics/benchmarks)).
- **Segments:**
  - "Platform spender status: **Active** = $9.99 or more spent anywhere on Roblox in the last 60 days" (same as Creator Rewards).
  - "Active payer status": top 15%, intermediate 35% and casual 50% of the game's own spenders, plus lapsed and never.

### 6.2 Metric definitions
- **D1 / D7 / D30 retention** ([Retention](https://create.roblox.com/docs/production/analytics/retention)):
  - Share of new users (cohorted by **first play date**) who return after 1 day, 7 days ("on the 8th day") and 30 days ("on the 31st day").
  - The cohort table covers 10 days (daily) and 10 weeks (weekly), with 7D playtime per user, 7D payer conversion, and 7D and 30D revenue per user.
  - API names: `ForwardD1Retention`, `ForwardD7Retention`, `ForwardD30Retention`.
- **Average session time:** total time in the game ÷ number of sessions ([Engagement](https://create.roblox.com/docs/production/analytics/engagement)). API `AverageSessionLengthMinutes`.
  - **Average playtime** is per DAU: `AveragePlayTimeMinutesPerDAU`.
  - There is also a "New user first session retention" chart: the share still playing after X minutes.
- **Monetization** ([doc](https://create.roblox.com/docs/production/analytics/monetization)):
  - **Conversion rate** = % of DAU who are paying users.
  - **ARPPU** = average revenue per paying user.
  - **ARPDAU** = average revenue per DAU, which combines conversion and ARPPU.
  - Revenue is split into developer products, passes and commissions.
- **Acquisition** ([doc](https://create.roblox.com/docs/production/analytics/acquisition)):
  - Conversion rate = % of new users who played after an impression.
  - D7 retention, 7D playtime per user, **30D payer conversion**, and **30D revenue per user** (excludes subscriptions, engagement payouts and immersive ads).
  - Share-link funnels report qualified plays, 7-day playtime, D7 and 30-day revenue.
- **Play-through rate and QPTR:**
  - API metrics: `RFYPlayThroughRate`; `QualifiedEndToEndCVR` ("Qualified play through rate per user"); `EndToEndCVR`; `ImpressionCVR`; `ClickCVR` ([metrics list](https://create.roblox.com/docs/cloud/guides/analytics/metrics)).
  - Thumbnail docs define **QPTR** as "the percentage of qualified plays divided by impressions from home page recommendations" ([Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails)).
  - **QPTR is no longer an RFY ranking signal** (June 2026), but it still drives thumbnail personalization. Roblox said it will test switching that to PTR.
- **RFY signal metrics** (API): `RFYDuration0To60`, `RFYDuration61To180`, `RFYD1Playtime`/`D2To7`/`D8To28`, `RFYD2To7PlayDays`, `RFYD8To28PlayDays`, `RFY…CoplayDays`, `RFY…QualifiedPlaySessions`, `RFY…SpendDays`, `RFY…RobuxSpend`.
- **Not found:** I found no official retention or session-length "targets" beyond benchmarks. Any "you need X% D1 to get featured" number is **[not from Roblox]**.

### 6.3 Thumbnail and icon testing
- **Thumbnail personalization** (Home): needs **2 or more active thumbnails**.
  - It is a multi-armed bandit, not a fixed A/B test: each user group sees its winner, while the other thumbnails keep minimal traffic.
  - During testing, it averaged **+8.5% QPTR**, with "some games +50%."
  - Roblox advises keeping several thumbnails active rather than picking one winner.
- The details page allows up to 10 images or videos. Ads Manager allows up to 10 creatives per campaign.
- **Icon A/B testing:** **not an official feature** as of December 2026 (only feature requests found). **[UNCONFIRMED that it exists]**

### 6.4 Experiments ([doc](https://create.roblox.com/docs/production/experiments))
- In-game (config-based) and matchmaking A/B tests run for **14–60 days**.
- Up to 2 variants plus a control (matchmaking allows up to 3 variants).
- Metric sets: Default, Rewarded Video Earnings, and Custom (up to 3 custom metrics).
- Early-harm checks run in the first 24 hours. Harm decisions need at least **10,000 enrolled players**.
- Results update every 24 hours, with significance based on the confidence interval.
- **"Games with fewer than 1,000 daily active users might struggle to get useful data from experiments."**

---

## 7. Policies that affect monetization and reach

### 7.1 Paid random items ("loot boxes") ([doc](https://create.roblox.com/docs/production/monetization/paid-random-items), [Community Standards](https://about.roblox.com/community-standards))
- **What counts:** anything random bought **directly or indirectly** with Robux. That includes spin tickets, keys and gems bought with Robux, egg hatches, chests, random-duration potions, fusion, and **luck boosts and pity systems** (probability modifiers).
- **Odds disclosure:** you must show **all possible outcomes and their numerical odds before purchase**.
  - Odds are percentages that sum to 100%.
  - A "Details" or "Info" pop-up with a word label is OK. **A bare (i) icon is not sufficient.**
  - Purchasable luck boosts must state their numeric effect, and the displayed odds must update while the boost is active.
  - Unique-outcome pools must update the remaining odds.
  - "All possible outcomes … must provide some benefit to the user."
- **Free random rewards** (no Robux involved) don't need odds disclosed.
- **Restricted regions and users:** where `PolicyService:GetPolicyInfoForPlayerAsync()` returns `ArePaidRandomItemsRestricted = true`, you must give those users one of:
  - a free earnable path;
  - a fixed, disclosed order of outcomes;
  - a direct purchase at expected value (example: a 10-Robux, 5% box becomes a 200-Robux sword);
  - hiding or removing the item;
  - blocking the purchase with a message;
  - teleporting the user away.
- **Paid trading:** blocked where `IsPaidItemTradingAllowed` is false.
- Rewarded-video rewards **cannot be randomized** (§4.2).

### 7.2 Age tiers, maturity labels and their effect on reach ([Kids and Select doc](https://create.roblox.com/docs/production/publishing/kids-and-select), [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings), [Publish doc](https://create.roblox.com/docs/production/publishing/publish-games-and-places))
- **Account tiers:**
  - **Kids:** ages 5–8. Minimal or Mild content. Chat off by default.
  - **Select:** ages 9–15, **including all non-age-checked self-declared 9+ accounts**. Minimal, Mild or Moderate (9+). Chat off for self-declared accounts.
  - **Roblox:** age-checked 16+. All rated content except **Restricted**, which is for **ID-verified 18+ only**.
- **Ratings:**
  - Minimal and Mild: Kids and Select.
  - Moderate: Select and 16+.
  - **Content May Vary** (the one-question path): age-checked 16+ only.
  - **Restricted:** 18+ verified.
  - Ratings filter **search results, Home and Charts recommendations, and even direct links**.
  - An unrated game "restricts the playability of the game on the platform for all players."
  - Inaccurate ratings lead to moderation. **Updates that change the answers require resubmitting the questionnaire.**
- **Publishing to 16+ (and Trusted Friends):**
  - Account in good standing and **at least 2 days old**.
  - **Age check** by facial age estimation or ID.
  - Answer the age-restricted content question.
  - No fee.
- **Publishing to all ages (Kids and Select):**
  - Everything above.
  - **Verification:** facial age estimation if under 18; **government ID if 18+**.
  - **2FA**.
  - The **full questionnaire**, with a Minimal, Mild or Moderate result.
  - **One of:**
    - a **1,000-Robux refundable fee per game**;
    - **Plus or Premium held for 2 consecutive months**.
  - **Pass the HEP evaluation** (§5.4).
- **Expedited review:** **50,000 Robux** refundable per game (was 100,000 until 2026-09-11). It bypasses the HEP requirement. Refundable after 90 days if the game is in good standing and maintains 25 HEP. Forfeited only for permanent removal for severe violations.
- **Fee refund docs conflict:**
  - Kids and Select FAQ: refunded automatically **90 days after eligibility**, or 90 days after payment if never eligible.
  - Publish doc: refunded if the game "maintains **25 highly engaged players for 60 days** without moderation."
  - Both say no refund on permanent moderation.
- **Release limits:**
  - **Up to 5 never-released games per day.**
  - Early testers: up to 10 similar-age friends.
  - Pre-release access is set under Manage access > Playtest tab (Early testers / Playtesters).
- **Ads and ratings:** ad eligibility needs an approved questionnaire. Resubmitting the questionnaire **temporarily removes ad eligibility** while it is reviewed.

### 7.3 Age checks: chat, Team Create and links
- **Chat:**
  - All chat (experience, party, direct, voice) **requires an age check**: live **globally since 2026-01-07**.
  - Users chat only with **similar age groups** unless they are Trusted Connections (13+).
  - Under 9 needs parental consent.
  - Sources: [DevForum 2025-11-18](https://devforum.roblox.com/t/age-checks-to-access-chat-studio-team-create-and-links-on-roblox/4079702), [Newsroom](https://about.roblox.com/newsroom/2025/11/roblox-requires-age-checks-limits-minor-and-adult-chat).
- **Team Create collaboration** ([Collaboration doc](https://create.roblox.com/docs/projects/collaboration)):
  - An **age check is required to collaborate**. Solo Team Create doesn't need one.
  - The game or group owner must age-check before collaborators can join.
  - **Default age-compatible pairings:** under 9 with under 13; 9–12 with under 16; 13–15 with 9–17; 16–17 with 13+; **18+ with 16+**.
  - Outside those pairings you need Trusted Friends or parental permission. Blocked collaborators keep Edit permission outside Team Create sessions.
- **Business impact:**
  - Roblox called the age-check rollout a "greater-than-expected headwind" ([Q1 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026028882/ex991-q12026earningsshar.htm)).
  - On-platform communications had "not yet returned above pre-age-check levels" ([Q2 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026051059/ex991-robloxq22026earnin.htm)).

### 7.4 Off-platform links ([Social media links doc](https://create.roblox.com/docs/production/promotion/social-media-links), [Community Standards](https://about.roblox.com/community-standards))
- **No off-platform links or handles inside the game.**
  - "Any other efforts to direct users off of Roblox to an external website or service are prohibited."
  - Example in the docs: ❌ "Join our Discord discord.gg/…" versus ✅ "Links on our game's page."
- **Social links:**
  - Up to **3** links on the game details page, Creator Store pages or profiles.
  - Allowed types: Facebook, X/Twitter, YouTube, Twitch, Discord, Guilded, Roblox community.
  - The creator must be **age-verified 16+**.
  - **Visible only to age-verified users 16+** since **2026-06-30** (previously 13+).
- **Real-money trading** and off-platform sales of Robux, accounts or items are prohibited.
- Contests or sweepstakes with Robux or real-money prizes are prohibited unless run through Roblox's own systems.
- Metadata that implies giveaways is down-ranked (§5.2).

### 7.5 IP, copying and takedowns
- **Rights holders** must register and verify ownership, then file removal requests through **Rights Manager** (up to 250 links per request). Claims appear in the accused creator's "Claims Against Me" tab ([Rights Manager](https://create.roblox.com/docs/production/publishing/rights-manager)).
- **Community Standards:** infringing content is removed "upon receiving a **valid copyright or trademark takedown request** from a rights holder." Content "**confusingly similar** to that of other creators" falls under Repetitive and Misleading Content.
- **Copy and clone games** are also hit by discovery: "Non-unique games" with "metadata and place files that closely resemble existing games" are **not prioritized** in RFY and rank lower in search. Ads for them "might not be effective."
- **[UNCONFIRMED]:** a "three-strike" DMCA ban system is claimed only by SEO blogs. I could not open the Terms of Use (HTTP 403), so the repeat-infringer wording is unverified.
- **Licensed IP:** Roblox runs an IP licensing program (License Manager, Iconic IP) ([docs](https://create.roblox.com/docs/ip-licensing)).

---

## 8. Tools (2026)

- **Assistant (Studio)** ([guide](https://create.roblox.com/docs/assistant/guide)):
  - An LLM agent that writes and runs Luau, edits the data model, inserts Creator Store assets (free and paid), and playtests.
  - It has a screen-capture subagent.
  - `/generate_mesh` creates textured meshes from text or an image, with an optional triangle cap (default 10,000).
  - `/generate_procedural_model` is limited to **50 per rolling 24 hours**.
  - **Bring your own API key** (Anthropic, OpenAI or Google) under Assistant > Manage API Keys ([AI landing](https://create.roblox.com/docs/ai/accelerated-workflows)).
- **Studio MCP server** ([doc](https://create.roblox.com/docs/studio/mcp)): built into Studio. External AI clients can read and edit the place, run scripts, generate models and playtest.
- **Code Assist:** inline completions.
- **Material and texture generators.**
- **Cube:**
  - **Roblox Cube** 3D model, March 2025, open-sourced ([Newsroom](https://corp.roblox.com/newsroom/2025/03/introducing-roblox-cube)).
  - **4D generation beta**, February 2026: players generate functional objects in-game, such as drivable cars. It is available as `GenerationService:GenerateModelAsync()` with schemas `Car5` and `Body1` ([Newsroom](https://about.roblox.com/newsroom/2026/02/accelerating-creation-powered-roblox-cube-foundation-model), [Model generation doc](https://create.roblox.com/docs/parts/model-generation)).
  - **[2nd-hand]** "64% more playtime" in Wish Master is one developer's claim reported by Roblox.
- **Build (mobile AI game maker)** ([doc](https://create.roblox.com/docs/ai/build)):
  - 2D and 2.5D games only, for **age-checked users 9+**.
  - Rolling out gradually, starting in New Zealand.
  - Free daily prompts; more credits can be bought with Robux.
  - **Build games default to 16+ only.** Reaching younger players requires the Select review.
  - The Q3 2026 letter reports **500,000+ users and 70,000+ published games**.
- **RDC26 roadmap (announced 2026-09-11; [recap](https://devforum.roblox.com/t/rdc26-what-we-announced/4865880)):**
  - Late 2026: scene generation, asset moderation, and player-support and observability tools.
  - Early 2027: Branch and Merge.
  - Late 2026: Play on the Web.
  - Mid-2027: offline play.
- **Talent Hub** ([create.roblox.com/talent](https://create.roblox.com/talent)): Roblox's hiring and portfolio board, listed in the [Tools doc](https://create.roblox.com/docs/get-started/tools).
  - **[2nd-hand, help-center snippet]** Not available to users under 13. Roblox is not responsible for disputes over paid roles.
  - I found no 2026 Talent Hub changes.
- **Team Create / Collaborate:** see §7.3 age rules. Version history, activity history, Script Sync and Rojo are documented.

---

## 9. Platform scale (investor reports; figures as of each quarter)

| Period | DAUs | Bookings | Revenue | DevEx fees | Notes / source |
|---|---|---|---|---|---|
| FY2025 | — | **$6.788B** (+55%) | $4.891B (+36%) | **$1.503B** | Top 1,000 creators averaged **$1.3M** each in 2025. [Q4 2025 letter](https://www.sec.gov/Archives/edgar/data/1315098/000131509826000009/ex991-q42025shareholder.htm) |
| Q4 2025 | **144M** (+69%) | $2.222B (+63%) | $1.415B | $477.2M (+70%) | 45% of DAUs age-checked by 2026-01-31 |
| Q1 2026 | 132M (+35%) | $1.731B (+43%) | $1.442B | $423M (+50%) | FY26 bookings guide cut to $7.33–7.60B. [Q1 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026028882/ex991-q12026earningsshar.htm) |
| Q2 2026 | 123M (+10%) | $1.557B (+8%) | $1.469B | $363M (+15%) | Kids/Select: about 30,000 games. [Q2 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026051059/ex991-robloxq22026earnin.htm) |
| Q3 2026 (released 2026-10-29) | **138M (−9% YoY**, +12% QoQ) | **$1.697B (−12%)** | $1.572B (+16%) | **$403M (−6%)**; 24% of bookings | 30M monthly unique payers (−16%). Hours about 34B (−15%). [Q3 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm) |
| Q4 2026 guide | — | $1.89–2.00B (−10% to −15%) | $1.47–1.58B | — | Same letter |

- **Creator earnings, trailing 12 months:**
  - RDC26 (2026-09-11): "about **$1.7B** through DevEx, up about 50%."
  - My sum of quarterly DevEx fees for Q4 2025 through Q3 2026 is about **$1.67B**.
  - DevEx for the first nine months of 2026 was **$1.189B** (versus $1.026B).
- **Arithmetic, not a company figure:** implied FY2026 bookings ≈ **$6.88–6.99B**, roughly flat versus 2025. This is my sum of Q1–Q3 actuals plus Q4 guidance.

---

## 10. Quick fact-check list for common YouTuber claims

| Claim you may hear | Official status (Dec 2026) |
|---|---|
| "DevEx is $3.50 per 1,000 Robux" | **Outdated.** $3.80 per 1,000 since 2025-09-05. $5.40 per 1,000 on eligible U.S. 18+ sales. U.S. Wallet users get USD daily. |
| "You need 30k Robux to cash out" | **True for DevEx** (and 13+, a verified email, and a W-9 or W-8). |
| "Get Premium players for Premium Payouts" | **Outdated.** Ended 2025-07-24, replaced by Creator Rewards (5 R$ per Active Spender who plays 10+ minutes, first 3 games of their day). Premium closed to new sign-ups 2026-04-30. |
| "Roblox takes 30% of game passes" | True: the creator keeps **70%**. Plus discounts are paid by Roblox, not the creator. |
| "Discovery rewards D1 retention / QPTR / session length" | **Outdated framing.** Since June 2026 the most important signals are PTR, first-play bounce (under 60 s and 61–180 s), play days per user and playtime per user (capped at 60 min/day), over D1, D2–7 and D8–28. QPTR was removed. |
| "Ads hurt (or boost) your algorithm" | Officially **neither for ranking.** Ad users are excluded from RFY signals. Ads can help a game enter the *retrieval* pool, and RFY impressions may dip after ads without a penalty. |
| "You need 500 highly engaged players to get recommended" | **Wrong target.** HEP was the **Kids/Select (under-16) eligibility** bar: 500 → 250 (Aug 19) → **100 unique HEP plays in 60 days** (rollout from 2026-11-19). Without it a game reaches only age-checked 16+ users. |
| "Big games are favored" | Roblox says the signals are per-user averages, not totals. |
| "Clone a trending game" | Non-unique metadata or place files get reduced exposure, and IP claims lead to removal. |
| "Put your Discord in-game" | Prohibited. Links only on the details page, visible only to age-verified 16+. |
| "Loot boxes are fine if cheap" | Odds must be disclosed and add to 100%, including indirect currency and luck boosts. Alternatives are required for restricted users. |
| "Price optimization works for any game" | Roblox says it generally needs about **60,000 transactions in 30 days**. Experiments struggle under about 1,000 DAU. |
| "Rewarded ads pay $X CPM" | **No official rates published.** Eligibility: 13+, ID and 2FA, 2,000+ monthly unique visitors. Ads are shown only to 13+ users. |

## 11. Not confirmed / open items
- Exact HEP criteria: the minimum platform purchase, playtime and account age (Roblox says these "may change").
- Whether the HEP bar of 100 is fully live for every game. The docs say 100; the 2026-11-19 post said "begin lowering."
- The qualified-play duration and the PTR time cutoff.
- The relative weights of RFY signals (published only as a chart image and the "most important" / "important" tiers).
- The ad credit-to-Robux rate (about 263 Robux, 2nd-hand) and the current minimum daily budget ($5 seen only in an API error example).
- Rewarded video and immersive ad EPM/CPM rates.
- Pre-roll ads launch status (announced as "coming soon" at RDC26).
- Whether Wallet requires 30,000 Earned Robux to open (DevForum summary yes; docs no).
- The repeat-infringer and strike policy. The Terms of Use page could not be fetched.
- Talent Hub details beyond the tools page and a help-center snippet.
- The exact date the 28-day RFY window went live: tested from about April 2026, announced 2026-06-15.
