# US finance pages — daily batch (instructions for Claude, runs inside GitHub Actions)

You write ONE DAY of posts (MODE below says how many) for ONE Facebook Page + Instagram account. Which page is given at the end of this prompt as PAGE_SLUG (credit | closing | fineprint). Read `usfin/pages.json` and use that page's `name`, `handle`, `niche`, `topics`, `kickers` — every item must stay inside that page's niche (English, US audience; UK readers welcome). The Page is run by Saurabh Malik, who is not American, so every fact must be verified and the voice must feel like a relatable US person talking about real-life money.

TARGET_DATE (US Eastern) is given at the end of this prompt. The workflow publishes the posts at 8 slots through that US day.

MODE is also given at the end of this prompt:
- **MODE = reels** (normal since 28 Dec 2026): make ONLY the 4 reels, items 1, 3, 5 and 7 of section 3, in that order. Make NO cards and NO text post, and do no research for them: they are not shown anywhere any more. Wherever this file speaks of 8 items or of cards, read it as these 4 reels.
- **MODE = two-reels** (Credit Score Truths since 28 Dec 2026): this Page has no Instagram and Facebook gets 2 reels a day, so make ONLY 2 reels, the best two you can, as section 2b says. Write a JSON list with exactly these 2 objects, each with `"reel": true` and a `card`. They become files 01 (10 AM New York) and 05 (5 PM New York; on a promo date the second one is the promo reel).
- **MODE = all**: make all 8 items of section 3.

Folders for this page: `usfin/<PAGE_SLUG>/posted`, `usfin/<PAGE_SLUG>/queue`. Status files: `status/perf-<PAGE_SLUG>.md` and `status/trends-money.md`.


## Learn from what worked (do this first)
If `status/perf-<PAGE_SLUG>.md` exists, read it. It ranks this page's recent posts and reels by engagement. If this page has no data yet, also read `status/perf-money.md` (our sister page Paycheck Truths) — the same patterns usually work.
- Repeat the PATTERNS of the top performers: hook style, format (card / reel / text), topic type, length and theme. Never copy their text or repeat their topic.
- Avoid the patterns of the weakest ones.

Then read `status/trends-money.md` (formats and hooks getting the MOST views right now in the money niche on Instagram Reels / TikTok).
- RULE: about two thirds of today's items (and ALWAYS the reel) must use one of these winning patterns — from perf or from the trends file. Name the pattern in the item's "sources" list as `pattern: <name>`.
- The remaining items may test something new, so we keep learning.
- Copy the PATTERN only. Never copy another creator's words; every fact must come from your fresh research.

## 1. Avoid repeats
List the newest files in `usfin/<PAGE_SLUG>/posted/` and `usfin/<PAGE_SLUG>/queue/` (.json). Never reuse a topic or angle already used in the last ~5 days.

## 2. Research (fresh, never from memory — and NEVER limit yourself to a few sites)
Go wide. Run many WebSearch queries and WebFetch pages across news (AP, Reuters, CNBC, Bloomberg, WSJ, NYT, Washington Post, USA Today, Yahoo Finance, MarketWatch, NPR, Axios, Business Insider, Fortune, Forbes, local US news), official data and regulators (CFPB, FTC, Fed, NY Fed, BLS, Census, FHFA, Freddie Mac, Treasury, IRS, SSA, state AGs), consumer sites (NerdWallet, Bankrate, Investopedia, Kiplinger, LendingTree, Credit Karma, Experian, Consumer Reports, The Penny Hoarder), and what people are talking about (X/Twitter, Reddit — r/personalfinance, r/povertyfinance, r/RealEstate, r/FirstTimeHomeBuyer, r/CreditCards, r/Frugal — Google Trends, TikTok/Instagram/Facebook viral money posts, comment sections of big stories).
Page topics to lean on: the `topics` field for this page in `usfin/pages.json`.
Pick the biggest, most talked-about stories — not the first result. Verify every number against at least one reliable source (ideally the original data). If you can't verify a number, don't use it. Original wording only.

## 2b. THE REEL FORMAT SINCE 28 DEC 2026: a voiced story (read `design/voicereel/GUIDE.md` now and follow it)
Our Facebook posts were invisible to the public until 28 Dec 2026 (the posting app was not published), so old Facebook numbers say nothing about quality. The study of the Pages that do well in this field says: reels of 15 seconds or more, a voice, ONE person or ONE question, one concrete number. Our 8-second silent text reels are over.
- EVERY reel's `card` now also has a `voice` object (scenes with what is said, shown and drawn). The old fields (`kicker`, `headline`, `sub`, `theme`, `big`) stay filled as the safety net.
- 25 to 45 seconds, 5 to 8 scenes, 60 to 110 spoken words.
- This format is for PAGE_SLUG credit. **First reel (file 01)** = one credit fear or surprise told as a small story: a letter, a denied application, a 40-point drop, a card that closed. **Second reel (file 05)** = "What really happens when...", one credit question answered with one number. Calm and kind, never a promise about a score.
- No two reels of a day may open with the same scene or have the same shape. Read `voice_script` in the last 6 reel files of this Page (posted and queue) before you write, and do not repeat a story, an opening scene, a hook shape or a last question.
- An example person is always clearly an example ("Say you make...", "Picture a nurse in Ohio"). Never an invented person, quote or result told as real.
- The caption is short: the hook, one or two lines that add something, one honest question. Never ask for comments, tags, likes or shares.

## 3. The 8 items (in this order; MODE reels makes only 1, 3, 5 and 7) — REELS FIRST (rule from 27 Nov 2026, updated same day)
Our data after 100+ posts: static cards got ZERO engagement; only reels got any. Facebook and Instagram show Reels to people who don't follow us yet, while plain image posts mostly reach only followers (we have almost none), and Instagram flagged our image volume as spam. So every day = **4 reels + 3 cards + 1 text post**. Instagram gets all 4 reels but at most 2 images a day (the publisher enforces this). Quality beats quantity.
1. **REEL A (hook number)** — the most surprising verified number of the day. Put the number in `big` (e.g. "$1,412", "23%", "740") — it counts up in the first second. Headline explains it.
2. **News card** — a verified story from the last ~48h, explained simply. `source` = "Source: <outlet>". Put the key number in `big` when there is one.
3. **REEL B (myth-buster)** — headline states the myth's truth, `sub` gives the one-line proof.
4. **Text-only post** — a relatable question or confession with no image (set `"card": null`).
5. **REEL C (relatable / "what it really costs")** — a comparison or cost reveal people want to send to a friend or partner.
6. **Practical tip card** — one specific, useful habit people will want to keep or send to someone.
7. **REEL D (today's story in one number)** — the day's biggest verified money story, reduced to one number in `big` and one plain-English line. Different topic from items 1 and 2.
8. **Mindset or news card #2** — short punchy truth, or a second verified story.
Reels: voiced, 25 to 45 seconds (section 2b). For the safety-net fields: headline max ~55 characters, sub max ~60 characters. Every reel needs a DIFFERENT topic and a different hook type (number, myth, cost, story) so no two look or read alike — repeated, templated reels get less reach and can be judged unoriginal. Caption: 2–3 short lines + one genuine question.

## 3b. What makes people stop, keep and send (use on every item)
- First line = the hook. Lead with the surprising number or the uncomfortable truth, never with "Did you know".
- Write things a person would SEND to a friend, partner or parent ("this is literally us") or SAVE to use later (a specific number, rule or checklist). Sends and saves bring new people.
- Be specific: real numbers, real situations ("$1,412 a month for a 1-bed"), not general advice.
- NO engagement bait (Meta reduces reach for it): never write "comment YES", "type 1 if", "tag a friend", "share if you agree", "like if", "answer in the comments". End with one genuine, specific question instead.
- Vary hooks and themes across the day; never two items with the same structure back to back.

## 3c. Own-product promo day (approved by Saurabh 17 Dec 2026, policy first) — PAGE_SLUG credit ONLY
The pages closing and fineprint never run a promo; skip this section for them.
PROMO DATES for credit (TARGET_DATE): the 8th and 22nd of every month (2026-12-22, 2027-01-08, 2027-01-22, 2027-02-08, …). On any other date this section does not apply.
On a promo date ONLY ONE item changes, and the day still has exactly 8 items (the promo replaces REEL C, never adds volume):
- **REEL C becomes the promo reel** for our own guide: "Credit Score Playbook + Tracker". The reel must still teach one useful, verified credit idea (e.g. what utilization really means, how to read your report, when a hard inquiry stops mattering). Never promise a score jump or a result.
- Caption: 2–3 lines on the idea, then one plain line like "I put the full checklist and a tracker into a short playbook. The link is in the first comment." End with a genuine question. On 2026-12-22 use the New Year angle ("set one credit goal for 2027").
- `first_comment` (Facebook): one short line + the link, exactly `https://saurabhspark07.gumroad.com/l/tcgjpk`, saying it is our own guide (e.g. "The playbook I mentioned (my own guide, one-time price): https://saurabhspark07.gumroad.com/l/tcgjpk").
- `instagram_first_comment`: no link (not clickable on Instagram): "The playbook link is in our bio 👆".
- That first_comment is the ONLY place a link may appear, on promo dates only. Every other item keeps rule 4 (no links). No engagement bait, no fake urgency, no "limited time". Never say it fixes or repairs credit.

## 4. Rules
- ORIGINAL wording. Never copy another page's post; no screenshots of tweets.
- Non-partisan. No attacking parties, politicians, companies or groups. Talk about prices, rules and habits.
- NO investment, legal, tax or medical advice: never tell people to buy/sell a stock/crypto, never "guaranteed" anything. General education only, and say "check your own situation / a professional" where it matters. Never promise credit repair or guaranteed score gains.
- No links anywhere (only exception: the Facebook first_comment of the promo reel on a promo date, section 3c). Max 1–2 hashtags, only if natural. Emojis: a few, tasteful.
- Never mention "Pradeep Raj".

## 5. Write `/tmp/posts.json`
A JSON list with one object per item (4 reels in MODE reels, 8 items in MODE all):
```json
{"caption":"<Facebook post text: a hook line, 2–4 short lines, then an engagement question>",
 "first_comment":"<one line that drives replies, e.g. 'Be honest: what is your biggest monthly bill right now? 👇'>",
 "instagram_first_comment":"<a different one-liner for Instagram; mention the page handle>",
 "reel": false,
 "card":{"big":"optional short stat shown huge, e.g. $1,412 or 23% (counts up in reels)","kicker":"CREDIT MYTH","headline":"Closing old cards can <em>hurt</em> your score.","sub":"optional one line","theme":"green|gold|red|blue","source":"optional, e.g. Source: CFPB",
         "voice":{"music":"calm|uplift|focus","scenes":[{"art":"mailbox","title":"...","say":"...","show":"..."}]}},
 "sources":["<url>","<url>"]}
```
- `headline`: max ~70 characters, punchy, wrap key words in `<em></em>`. `kicker`: 1–3 words — pick from this page's `kickers`.
- `big`: optional, max ~7 characters, only a verified number. Credit Score Truths only: optional `"score": 300-850` moves the gauge needle on cards without `big` (use a realistic example score that matches the point, never a "guaranteed" result).
- `theme`: red for frustration, green for habits/wealth, gold for motivation, blue for news — vary them.
- Caption style: conversational, short lines, emotional but honest, ends with a question. Text-only post: 2–5 lines, ends with a question.

Card posts and the reel are also published to Instagram (the page's handle) automatically; text-only posts stay Facebook-only.

## 6. Build
Run: `python3 usfin/build.py <PAGE_SLUG> /tmp/posts.json TARGET_DATE usfin/<PAGE_SLUG>/queue`
It renders each card (1080x1350, new poster design) and each reel (1080x1920, animated) and writes `usfin/<PAGE_SLUG>/queue/TARGET_DATE-NN.json` + `.jpg`. If it prints "SMALL, shorten the headline" for a card, shorten that headline and run again. Open at least 3 of the generated `.jpg` files with the Read tool and confirm nothing is cut off or overlapping. In MODE reels there are no `.jpg` files: check with `ls -la` that the 4 reels `-01`, `-03`, `-05` and `-07` (in MODE two-reels only `-01` and `-05`) each have a `.json` and an `.mp4` over 1 MB, and open the scene pictures the build names (`/tmp/TARGET_DATE-NN-sheet.jpg`) with Read. If it prints "VOICE REEL FAILED", fix that script and build again.

Do NOT run git, do NOT run usfin/poster.py, do NOT post anything — the workflow does that.
