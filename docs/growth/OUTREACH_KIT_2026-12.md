# Atlas outreach kit, December 2026

**Status: DRAFTS ONLY.** Nothing here has been posted, sent or submitted anywhere, and no
accounts were created. Everything is for the owner to review, edit into their own voice,
and post themselves (or not).

Copy rule from `CLAUDE.md` applies to every draft: warm, kind, calm, and no em or en
dashes. If you edit a draft, keep it that way.

---

## 0. Start here: the honest picture

**Where Atlas is (from `docs/ANALYTICS.md`, baseline 2026-11-24, plus the brief):**

| Metric | Value |
|---|---|
| Real new users | about 20 a month |
| Accounts ever | 62 |
| Long-term users | 5 or 6 |
| Play ratings | 0 |
| Play listing visitors (28 days) | 292, mostly search, and 64% of searchers typed just "atlas" |
| Play listing conversion | 2.4% (10 install clicks from 292 visitors) |
| GA first_open (28 days, both platforms) | 46 |
| Unexplained burst | 17 signups in one week, September 2026 |

**What that means for outreach, plainly:**

- At 2.4% conversion and zero ratings, the listing loses most people who arrive. 1,000
  visitors from Reddit would be about 24 installs if Reddit visitors behave like search
  visitors. They usually convert better (they arrive already curious), but nobody can
  promise how much better. Treat any number below as a guess to be checked, not a plan.
- So the most valuable thing this month is **not raw installs. It is the first 5 to 10
  honest ratings and 5 to 10 real conversations with people who tried it.** Ratings lift
  every future visitor's chance of installing; feedback tells you what to fix.
- A single Reddit post most often gets a handful of upvotes and 0 to 20 clicks. Now and
  then one catches and brings a few hundred visitors in a day. Short video is the same:
  most early videos get a few hundred views from the platform's test audience, and you
  will not know which one lands until you post many. Expect a slow month, and judge it
  by section 5, not by feel.
- **Cheap homework first (10 minutes):** find out what caused the September burst. GA4 >
  Reports > Acquisition > User acquisition, set the date range to that week, look at
  "First user source / medium" and "First user campaign". Then Play Console > Grow users,
  same week, traffic source. If it was a mention, a feature or a one-off ad, that tells
  you which channel already worked once.

### Reddit ground rules (sitewide and common sense)

- **Disclose every time.** "I'm the developer" in the first lines of any post or comment
  that mentions Atlas. Undisclosed promotion is what gets accounts banned sitewide.
- **Account history matters.** New or low-karma accounts are often filtered silently by
  AutoMod. Spend week 1 commenting helpfully (no links) so the account has real history.
  A rough guide many moderators still use: no more than 1 in 10 of your posts and
  comments should be about your own thing.
- **No link shorteners** (bit.ly and similar are commonly spam-filtered). Use the full
  tracked Play link from section 5.
- **One subreddit per post, a few days apart.** Never paste the same post into several
  subreddits on the same day; Reddit's spam filter and moderators treat that as spam.
- **Stay and reply.** Answer every comment in the first 2 to 3 hours. Thank critics. That
  is where trust, and most clicks, come from.

---

## 1. Reddit plan

### 1.1 Subreddit rules (researched 2026-12-03, please verify before posting)

**Caveat:** Reddit blocks automated reading of rule pages, so I could not read the live
rules myself. The table below comes from third-party rule trackers (checked between
Aug and Nov 2026) and community guides, and they sometimes disagree. **The live sidebar,
rules tab and pinned posts are the only source that counts.** Read them on the day you
post; if anything is unclear, send modmail and ask first. Moderators are usually kind to
people who ask.

| Subreddit | App posts allowed? | Flair / format | Promo day or thread | Confidence | Use it for |
|---|---|---|---|---|---|
| r/getdisciplined (~2.2M) | Restricted. App and product promotion reported as allowed only in designated weekly threads. | Posts use bracketed title tags (for example [Method], [Question], [Discussion]); check the current list. | Weekly themed threads (one guide mentions "Method Monday"); look in the pinned posts for the one that allows tools. | Medium | Value-first post **with no Atlas mention**; mention the app only inside a thread that allows tools. |
| r/habits (~206K) | Trackers disagree: one says allowed, one says only in designated threads or under conditions. One notes habit-app posts without your own real results "feel like content marketing". | Check sidebar. | Unclear; check pinned posts. | Low | Value-first post (draft C), mention Atlas once with disclosure only if the rules allow it; otherwise use the no-mention version. |
| r/selfimprovement | Restricted, low tolerance. Product posts get removed; answering questions without a link is welcome. | n/a | None found. | Medium | Comments only (templates in 1.3), no links. |
| r/productivity | **No.** Reported as no self-promotion in any form, even when someone asks for recommendations. | n/a | None found. | High (sources agree) | Nothing. Read only; don't mention Atlas here at all. |
| r/androidapps (~565K) | Restricted. Reported as developer self-promotion only inside the weekly self-promo thread; a top-level app post outside it reportedly brings removal and a 7-day ban. One source says self-promotion is now directed elsewhere. | Check sidebar for developer flair. | Weekly self-promo thread (check pinned posts). | Medium | Short version of draft A, inside the weekly thread only. |
| r/SideProject | Yes, the most open of the list. "No spam, genuine participation." Bare link drops still get removed. | Title convention reported as "[Project name] - [Short description]". Check available flair. | Any day. | Medium to high | Draft A, the "I built this" story. |
| r/indiehackers | Yes, **once per product**, framed as a feedback request, not an ad. Revenue claims need proof. | A self-promotion flair (sources name it "Self Promotion" or "SHOW IH"; use whichever exists). | Any day. | Medium | Draft B, the feedback request. You get one shot, so post it when you can stay for replies. |
| r/AppHookup | Only for genuine price drops or free promotions, not launches. | Title "[Platform] [App name] [Price change] [Description]". 2024 rule change also limits subscription-only apps; deals must be through the store's normal purchase. | Any day. | Medium (rules text is from 2024) | **Not now.** Only if you run a real, time-limited discount on lifetime premium. |
| r/productivityapps (alternative) | Reported as allowed, about once a month, minimum ~10 community karma. | Check sidebar. | n/a | Low to medium | A second home for draft A, a week or more after r/SideProject. |
| r/iosapps (alternative) | Restricted: reported as once per developer per 30 days, with a monthly megathread. | Check sidebar. | Monthly megathread. | Low to medium | Only once the iOS listing is in good shape. |
| r/ADHD, r/GetMotivated, r/DecidingToBeBetter | Restricted. | n/a | n/a | Medium | Skip for promotion. Helpful comments only, if you are genuinely part of those communities. |

Sources: [ReplyHey rule tracker](https://www.replyhey.com/subreddits),
[Thread Otter r/productivity](https://www.threadotter.com/subreddit-rules/productivity),
[OneUp r/productivity](https://oneup.today/tools/reddit-self-promotion-checker/productivity),
[OneUp 49-subreddit study](https://oneup.today/blogs/reddit-selfpromo-rules-study-2026),
[Mediafast r/AndroidApps](https://www.mediafa.st/subreddit/androidapps),
[GetLaunchList r/SideProject](https://getlaunchlist.com/directories/subreddits/r-sideproject),
[soarsh productivity subreddits list](https://github.com/soarsh/awesome-productivity-subreddits/blob/main/README.md),
[subriff list](https://subriff.com/subreddits-that-allow-self-promotion),
r/AppHookup June 2024 mod post on posting rule changes (via Reddit mirrors).

**Before each post, a 2-minute checklist:**
1. Read the rules tab and the pinned posts today.
2. Check required flair and title format.
3. Search the sub for "habit tracker" to see how recent app posts were received.
4. Use the tracked link for that subreddit (section 5).
5. Block 2 hours afterwards to reply.

### 1.2 Post drafts

Fill the `[brackets]` with your own words. Real details beat polished ones; Reddit can
smell marketing copy. If you use example (seed) data in screenshots, say so.

---

#### Draft A: "I built this" story (r/SideProject; short version for the r/androidapps weekly thread)

**Title:** Atlas: a habit tracker where missing a day costs you nothing

**Body:**

> Hi all, I'm a solo developer and I've been building Atlas, a habit, task and goal
> tracker for Android and iOS. I wanted to share it and hear what you think.
>
> [Your real reason, one or two sentences. For example, what happened with the habit
> apps you tried before.]
>
> So I tried to build the opposite of a streak counter:
>
> - **A small world grows as you look after yourself.** Habits and tasks you tend earn XP,
>   levels and new tiles in your world. It's gamified, but there are no red failure
>   screens and no streak shaming. Miss a day and nothing is lost. You just pick it up
>   again.
> - **Offline first.** Everything lives on your phone and works without an account.
> - **Aurora**, an optional AI companion. Once a week she writes you a letter about your
>   actual week (what you did, not a generic pep talk). She can also plan your day, break
>   a big goal into small steps, and chat. Aurora needs a free account; premium gives
>   unlimited use.
>
> Honest numbers: about 60 people have made an account so far and it has zero ratings,
> so I'm very much at the "does this help anyone?" stage. If you try it, I'd love to know
> what felt good and what felt confusing in the first five minutes.
>
> Play Store: [tracked link: reddit / sideproject]
>
> Happy to answer anything about how it's built (Flutter, local database as the source
> of truth, sync as an extra).

**Short version for a weekly self-promo thread (r/androidapps):**

> **Atlas** (free, with optional premium). I'm the solo developer. A habit, task and goal
> tracker where a little world grows as you tend yourself. No streak shaming: miss a day
> and nothing is lost. Works offline and without an account. Optional AI companion,
> Aurora, writes you a weekly letter about your real week. Feedback very welcome, it's
> early.
> [tracked link: reddit / androidapps]

---

#### Draft B: feedback request (r/indiehackers, with the self-promotion flair; one post per product)

**Title:** 62 signups, 0 ratings: I'd love blunt feedback on my habit app's first five minutes

**Body:**

> I'm a solo dev. Atlas is an offline-first habit, task and goal tracker for Android and
> iOS. The idea: a small world grows as you tend your habits (tiles, XP, levels), but
> it never punishes you. No streaks to break, miss a day and nothing is lost. There's an
> optional AI companion, Aurora, that writes a weekly letter about your real week, plans
> your day and breaks goals into steps.
>
> Where it stands, honestly:
> - About 20 new users a month, 62 accounts ever, 5 or 6 who've stuck around.
> - Zero ratings on Play.
> - The Play listing converts about 2.4% of visitors.
> - One week in September brought 17 signups and I still don't know why.
>
> What I'd really value:
> 1. **The listing:** would you install from it? What's unclear?
> 2. **The first five minutes:** where did you get bored or lost?
> 3. **The idea itself:** is "gentle and gamified" a real need, or am I solving my own
>    problem?
>
> I'll reply to every comment and share what I change because of it.
>
> Play Store: [tracked link: reddit / indiehackers]

---

#### Draft C: value-first post (r/habits; no-mention version for r/getdisciplined or r/selfimprovement)

**Title (r/habits):** What finally helped me keep habits: making the bad days cost nothing

**Title (r/getdisciplined, adjust tag to the sub's list):** [Method] Make missing a day
free, and you'll miss fewer weeks

**Body:**

> Most of us don't quit a habit on day one. We quit on the day after we miss, because
> the missed day feels like proof we failed. These are the small things that helped
> me [and people I've talked to] keep going anyway:
>
> 1. **Shrink the habit until it's almost silly.** "Read" becomes "open the book". On a
>    good day you'll do more; on a bad day the tiny version still counts.
> 2. **Never miss twice is kinder than never miss.** One missed day is just a day. Plan
>    only for not letting it become two.
> 3. **Track what you did, not what you didn't.** A list of things you showed up for
>    feels very different from a broken streak counter.
> 4. **Pick a "reset ritual" for after a bad day.** Something tiny and the same every
>    time: one glass of water, two minutes of tidying, one line in a notebook. It turns
>    starting again into a habit of its own.
> 5. **Review the week, gently.** Once a week, write three lines: what went well, what
>    got in the way, one small change for next week. Not a grade, just notes.
> 6. **Make progress visible.** A jar of marbles, a wall calendar, a plant you water
>    after each session. Seeing something grow does a lot of quiet work.
>
> What's your reset ritual after a bad day?

**Optional closing line, r/habits only, and only if the rules allow a mention:**

> Disclosure: I'm a developer and I built a free app around points 2, 5 and 6 (a little
> world that grows, a weekly letter about your week, nothing lost if you miss a day).
> Happy to share it if anyone wants, but the list above works with paper too.

(Put the link only in a reply if someone asks. Don't put it in the post.)

### 1.3 Template replies for comment threads

Use only where they genuinely answer the person. Rewrite each time so they don't read
as copy-paste; never post the same text twice. Links only where the subreddit allows
them, and only if the person asked for an app.

1. **Someone feels guilty after breaking a streak (no app mention):**
   > That guilt is so common, and it's honestly the streak's fault more than yours.
   > One missed day doesn't undo the days before it. What helped me was deciding in
   > advance that a bad day only needs the tiniest version of the habit, even 30
   > seconds. Would a tiny version of yours be possible tomorrow?

2. **Someone asks for a habit tracker that isn't stressful:**
   > Full disclosure, I'm the developer of one, so weigh this accordingly: Atlas is a
   > habit and task tracker where missing a day costs nothing, no streaks to break. It
   > works offline without an account. [link if allowed] If you'd rather not use an
   > app at all, a paper calendar where you only mark the good days works surprisingly
   > well too.

3. **Someone asks for a gamified tracker:**
   > I'm biased (I make one), but I'd look for gamification that rewards showing up
   > rather than punishing gaps. In my app, Atlas, you grow a small world with XP and
   > tiles, and nothing is taken away when you miss. Habitica is a good, well-known
   > option too if you like the RPG angle. [link if allowed]

4. **Someone struggles with a big goal they can't start:**
   > Breaking it into a first step so small it feels too easy usually helps. "Write a
   > novel" becomes "write one sentence about the main character". Then just decide when
   > that one step happens. (I'm a developer and my app's AI companion does this
   > breaking-down for you, but honestly a sticky note does the job just as well.)

5. **Someone tried Atlas and has a complaint or bug:**
   > Thank you for trying it and for telling me, I'm the developer. That's exactly the
   > kind of thing I need to hear. [Specific acknowledgement.] Could you tell me your
   > phone model and roughly what you tapped before it happened? I'll reply here when
   > it's fixed.

---

## 2. Short video plan (TikTok, Instagram Reels, YouTube Shorts)

### 2.1 What works for small indie apps (brief research)

- **The first 2 to 3 seconds decide everything.** Lead with tension or curiosity, a
  specific number, or a strong visual. Never open with "Hey guys" or a logo.
- **Hook, context, payoff.** A great hook is wasted if the video doesn't deliver what it
  promised.
- **Same format, posted often.** Indie apps that grow on TikTok tend to post one
  repeatable format very regularly. Consistency beats polish.
- **Behind the scenes works for indie apps.** Solo-dev honesty (real numbers, small wins,
  decisions) is a format people follow.
- **Test hooks:** post the same footage with 2 or 3 different hooks over a few weeks and
  compare watch-through, not likes.

Sources: [Game Developer: TikTok guide for indie devs](https://www.gamedeveloper.com/business/tiktok-guide-for-indie-game-devs),
[Indie Hackers: indie hackers on TikTok](https://www.indiehackers.com/post/creators/meet-the-indie-hackers-killing-it-on-tiktok-3znZ4MnXFrhlr5CCVuio),
[AppInstitute: TikTok SEO for mobile apps](https://appinstitute.com/tiktok-seo-for-mobile-apps/),
[Airbridge UGC handbook: hooks and soft CTAs](https://www.airbridge.io/en/resources/handbook/ugc/04-hooks-and-soft-cta),
[dev.to: hooks that stopped the scroll](https://dev.to/jackloh84/50-tiktok-hooks-that-stopped-the-scroll-and-why-hey-guys-isnt-one-of-them-5d1d).
Most of these are vendor or community posts: treat them as directional.

**Honest expectation:** expect most of your first 10 to 20 videos to get a few hundred
views. That is normal and not a verdict on Atlas. The point of month one is to find one
format worth repeating.

### 2.2 Recording setup

- Record on a real phone (A24 or Tab A9), never an emulator. Android screen recorder,
  portrait, 1080p. Turn on Do Not Disturb, set a clean status bar, full battery.
- **Light theme and dark theme both look good;** pick one per video and stay with it.
- **Use real data where you say "my week".** Your own real use is best. If you use the
  optional example data, put "example data" in small on-screen text. Never present
  example data as your real week.
- Film one take of each core clip once, then reuse them across videos:
  1. Home in the morning: the morning check in.
  2. Tending a habit: tap, the sunrise-gradient check, haptic, XP ticks up.
  3. The world: globe or world view, a new tile appearing, a slow pan.
  4. Aurora's weekly letter: opening it, scrolling slowly.
  5. Aurora breaking a goal into steps.
  6. Opening the app after a missed day: nothing lost, no warning.
  7. Airplane mode on, app still works.
- Add on-screen text in the app's own spirit: short, warm, sentence case.
- Captions on every video (auto captions are fine; check the spelling of "Aurora" and
  "Atlas").
- Keep the end short: "Atlas, free on Android and iOS" plus "link in bio". Put the
  tracked link for that platform in your bio (section 5).

### 2.3 Scripts

#### Video 1: "Miss a day, lose nothing" (20 s)

| Time | Shot | Voice / on-screen text |
|---|---|---|
| 0 to 2 s | Phone showing a generic broken-streak "0" (draw it, or a sticky note with "streak: 0", not another app's screen) | Text: "My habit app made me feel worse." |
| 2 to 8 s | Cut to Atlas Home, calm, morning | VO: "So I built one where missing a day costs you nothing." |
| 8 to 15 s | Clip 6: opening after a missed day, everything still there, tend a habit, check animates | Text: "No streaks to break. No red screens." |
| 15 to 20 s | Clip 3: world with a new tile | Text: "Your world just keeps growing. Atlas, free." |

Caption: Built the habit app I needed: miss a day and nothing is lost. 🌅 Solo dev,
honest feedback welcome.
Hashtags: #habittracker #selfcare #gentleproductivity #indiedev #habits

#### Video 2: "An AI wrote me a letter about my week" (25 s)

| Time | Shot | Voice / on-screen text |
|---|---|---|
| 0 to 2 s | Clip 4, envelope or letter opening, zoomed in | Text: "Every Sunday my app writes me a letter." |
| 2 to 15 s | Slow scroll of a real letter (blur anything private) | VO: "It's about my actual week. What I did, what was hard, one small idea for next week." |
| 15 to 22 s | Quick cuts of the week's tends behind it | Text: "Not a pep talk. My real week." |
| 22 to 25 s | Aurora spark, app name | Text: "Aurora in Atlas. Free account needed." |

Caption: Sunday ritual: reading what my week actually looked like. ✉️
Hashtags: #weeklyreview #journaling #aitools #habittracker #selfimprovement

#### Video 3: "Solo dev, 0 ratings" build-in-public (30 s)

| Time | Shot | Voice / on-screen text |
|---|---|---|
| 0 to 2 s | Your face or hands, phone showing the Play listing with no rating | Text: "I spent [time] building an app. It has 0 ratings." |
| 2 to 12 s | Fast montage of clips 2, 3, 4 | VO: "It's a habit tracker where a little world grows as you look after yourself, and missing a day never costs you anything." |
| 12 to 24 s | Clip 7, airplane mode, app working | VO: "It works offline, no account needed. I made it alone and I'd love to know if it helps anyone." |
| 24 to 30 s | Back to you | Text: "Would you try it? Be honest." |

Caption: Day [n] of trying to get my solo app its first users. Roast it kindly. 🙏
Hashtags: #buildinpublic #indiedev #solodev #flutter #habittracker

#### Video 4: "Tend with me: morning check in" (15 s, ASMR style, no voice)

| Time | Shot | On-screen text |
|---|---|---|
| 0 to 2 s | Clip 1, morning light on Home | "My 20-second morning routine" |
| 2 to 11 s | Tap through three habits, each check with haptic and sound | "water", "stretch", "one page" (your real habits) |
| 11 to 15 s | XP and level ticking, world tile | "That's it. Have a gentle day." |

Caption: The calmest 15 seconds of my morning. ☀️
Hashtags: #morningroutine #thatgirl #habits #calm #productivity

#### Video 5: "Big goal, tiny steps" (25 s)

| Time | Shot | Voice / on-screen text |
|---|---|---|
| 0 to 2 s | Text typed into Aurora: a big real goal | Text: "I asked an AI to make my goal less scary." |
| 2 to 18 s | Clip 5: Aurora returns small steps, scroll | VO: "It broke it into steps small enough to actually start today." |
| 18 to 25 s | First step tended, check animation | Text: "Step one: done. Atlas, free on Android and iOS." |

Caption: Goals feel lighter in small pieces. 🧩
Hashtags: #goalsetting #aiassistant #productivitytips #habittracker #newyeargoals

(This one fits late December well, when people plan New Year goals.)

#### Video 6: "Watch my world grow" time-lapse (20 s)

| Time | Shot | Voice / on-screen text |
|---|---|---|
| 0 to 2 s | Final world, wide, then hard cut to an empty start | Text: "Day 1 vs day [n]." |
| 2 to 16 s | Series of screenshots of your world over time, 0.5 s each, or a slow pan | Text: "Every habit I tended added a little to it." |
| 16 to 20 s | Rest on today's world | Text: "The days I missed? Nothing lost." |

Caption: I've been growing a tiny world one habit at a time. 🌍
Hashtags: #cozygames #habittracker #gamification #selfimprovement #indiedev

**Video 6 needs real history:** start taking one screenshot of your world every few days
now, so you have honest footage later. If you don't have it yet, post this one in week 4
or later.

**Note on emoji in captions:** they're fine on these platforms and keep the tone warm,
but drop them if you prefer.

---

## 3. Message to existing users (asking for a rating and honest feedback)

**The owner decides whether and how to send this.** Things to check first:

- **Who to send it to:** only people whose sign-up and the privacy policy allow product
  emails. With 62 accounts, a personal, plain-text email from your own address feels
  more human than a newsletter tool. An in-app notice also works and needs no email
  permission.
- **Google Play and App Store rules:** don't offer anything in return for a rating, and
  don't ask only happy users to rate (no "love it? rate us; don't? email us" gating).
  Offer both options, side by side, to everyone. The variants below do that.
- **The in-app prompt already exists** (`lib/features/feedback/review_prompt.dart`: after
  3 tend days, once per version, at most 3 times, 30 days apart). This message is for the
  people who already passed that point or never saw it; don't add another popup.
- Reply personally to every answer.

### Variant 1: personal email (plain text)

**Subject:** A small favour from the person who made Atlas

> Hi [first name],
>
> I'm [your name], and I make Atlas on my own. You're one of the first people who ever
> used it, which means a lot to me.
>
> I have two small asks, and both are completely optional:
>
> 1. **An honest rating on the store.** Atlas has no ratings yet, so new people can't
>    tell whether it's any good. Whatever you really think, a rating helps: [Play link]
>    (or search "Atlas" in the App Store on iPhone).
> 2. **One line of feedback.** Just reply to this email. What do you like? What annoys
>    you? What made you stop, if you did? There are no wrong answers, and I read every
>    single one.
>
> Thank you for giving it a try. I hope your world is growing gently.
>
> [Your name]
> Atlas
>
> You're getting this because you have an Atlas account. If you'd rather not hear from
> me, reply "no thanks" and I won't write again.

### Variant 2: in-app notice (short, for a card on Home or in Profile)

**Title:** A note from the maker

> Hi, I build Atlas on my own. If you have a moment, an honest rating helps other people
> find it, and a line of feedback helps me make it better for you. Whatever you think is
> welcome.
>
> [Rate Atlas] [Send feedback] [Maybe later]

(Show all three buttons equally to everyone, once, and never again after "Maybe later"
or after either action. "Rate Atlas" opens the store listing; "Send feedback" opens the
existing feedback sheet.)

---

## 4. Four-week posting calendar (30 to 45 minutes a day)

Assumes you start Monday 7 December 2026. Shift dates freely; the order matters more
than the days. Weekends are light on purpose.

**Daily baseline, about 15 minutes, every weekday:** 10 minutes of genuinely helpful
comments in r/habits, r/getdisciplined or r/selfimprovement (no links unless asked and
allowed), 5 minutes replying to any comments on your own posts and videos.

### Week 1 (Dec 7 to 13): prepare, no promotion yet

| Day | Task (on top of the daily baseline) |
|---|---|
| Mon | Check the September burst source (section 0). Note today's baseline numbers in section 5's table. |
| Tue | Record core clips 1 to 4 on the A24 (section 2.2). |
| Wed | Record clips 5 to 7. Start the "world screenshot every few days" habit for video 6. |
| Thu | Create the TikTok / Instagram / YouTube profiles if you want them (yourself), with the tracked links in the bios. |
| Fri | Edit video 1 and video 4. Re-read all Reddit drafts and make them yours. |
| Sat | Off, or send the existing-users message (section 3) if you've decided to. |
| Sun | Off. |

### Week 2 (Dec 14 to 20): first posts

| Day | Task |
|---|---|
| Mon | Post video 1 on all three platforms. |
| Tue | Read r/SideProject rules. Post draft A. Stay 2 hours to reply. |
| Wed | Post video 4. |
| Thu | Reply to every Reddit comment; note what people asked or misunderstood. |
| Fri | Post video 2. Edit video 3. |
| Sat | 15 minutes: replies only. |
| Sun | 15 minutes: write down what you learned (top questions, any bug reports). |

### Week 3 (Dec 21 to 27): holidays, keep it light

| Day | Task |
|---|---|
| Mon | Post video 3 (build in public). |
| Tue | Fix or note the top issue people raised in week 2. |
| Wed | Post video 5 (goals, New Year timing). |
| Thu | Holiday: replies only, or off. |
| Fri | Holiday: off. |
| Sat | Replies only. |
| Sun | Off. |

### Week 4 (Dec 28 to Jan 3): New Year interest is high, use it

| Day | Task |
|---|---|
| Mon | Post draft C on r/habits (value first; link only if rules allow and someone asks). |
| Tue | Post draft B on r/indiehackers (your one self-promotion post there). Stay 2 hours. |
| Wed | Post video 1 again with a different hook ("New Year habits that survive February?"). |
| Thu | r/androidapps weekly self-promo thread: short version of draft A, if the thread is open. |
| Fri | Post video 5 or 6 (6 only if you have honest history). |
| Sat | Replies only. |
| Sun | Fill in section 5's week-4 numbers. Decide what to keep for January. |

**If something lands** (a post with real traction or a video well above your usual
views): drop the plan for that day, reply to everyone, and make a follow-up in the same
format a few days later. That is worth more than the calendar.

**If you miss days:** in Atlas's own spirit, nothing is lost. Pick it up the next day.

---

## 5. How we'll know it worked

### 5.1 Numbers to watch

Read them weekly, compare 28-day windows, and never decide from a single day.

| Number | Where | Baseline (Nov 24) | What "it worked" looks like after 4 weeks |
|---|---|---|---|
| Play ratings count | Play Console > Ratings | 0 | 5 or more. This is the main goal. |
| Play listing visitors | Play Console > Grow users, store listing performance | 292 / 28 days | Visible spikes on post days, and the 28-day total clearly above baseline. |
| Play listing conversion | install clicks / listing visitors | 2.4% | Above 2.4% for tracked sources. If Reddit traffic also converts poorly, the listing (screenshots, first lines) is the next thing to fix. |
| Installs by tracked source | Play Console acquisition reports, UTM breakdown (section 5.2) | n/a | Any non-zero number per channel tells you which one to keep. |
| GA first_open | GA4 > Reports > Engagement > Events, and Acquisition > User acquisition by first user source / campaign | 46 / 28 days | Above baseline, with some first_opens attributed to the outreach campaign. |
| Activation | GA "First-run funnel" saved report: `setup_complete`, `first_tend`, `day0_three_tends` | see ANALYTICS.md | Same or better share as before. If new users drop off more, the traffic is the wrong audience. |
| Real conversations | your notes | 0 | 5 to 10 people who told you something specific. |
| iOS page views / downloads | App Store Connect > Analytics > Sources > Campaigns | 16 / 8 (30 days) | Any campaign-attributed downloads. |

Write your readings here each Sunday:

| Week ending | Ratings | Listing visitors (7d) | Install clicks (7d) | GA first_open (7d) | Tracked installs, by source | Notes |
|---|---|---|---|---|---|---|
| Dec 13 | | | | | | |
| Dec 20 | | | | | | |
| Dec 27 | | | | | | |
| Jan 3 | | | | | | |

### 5.2 Tracked links

**How it works:** Google Play passes the `referrer` value to the app on install. Play
Console shows UTM-tagged installs in its acquisition reports, and Firebase Analytics
reads the install referrer, so GA should attribute `first_open` to the source and
campaign. Counts appear with a delay of a day or two, and very small numbers may be
hidden by privacy thresholds, so a source showing 0 may mean "fewer than a handful".

Values inside `referrer` must be URL-encoded (`=` is `%3D`, `&` is `%26`), as below.
Campaign for everything this month: `outreach_2026_12`.

**Play (Android), copy as is:**

| Channel | Link |
|---|---|
| Reddit r/SideProject | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Dreddit%26utm_medium%3Dsocial%26utm_campaign%3Doutreach_2026_12%26utm_content%3Dsideproject |
| Reddit r/indiehackers | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Dreddit%26utm_medium%3Dsocial%26utm_campaign%3Doutreach_2026_12%26utm_content%3Dindiehackers |
| Reddit r/habits | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Dreddit%26utm_medium%3Dsocial%26utm_campaign%3Doutreach_2026_12%26utm_content%3Dhabits |
| Reddit r/androidapps | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Dreddit%26utm_medium%3Dsocial%26utm_campaign%3Doutreach_2026_12%26utm_content%3Dandroidapps |
| Reddit comments (any sub) | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Dreddit%26utm_medium%3Dcomment%26utm_campaign%3Doutreach_2026_12 |
| TikTok bio | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Dtiktok%26utm_medium%3Dvideo%26utm_campaign%3Doutreach_2026_12 |
| Instagram bio | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Dinstagram%26utm_medium%3Dvideo%26utm_campaign%3Doutreach_2026_12 |
| YouTube Shorts (description, pinned comment, channel links) | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Dyoutube%26utm_medium%3Dvideo%26utm_campaign%3Doutreach_2026_12 |
| Email to existing users | https://play.google.com/store/apps/details?id=com.pranta.atlas&referrer=utm_source%3Demail%26utm_medium%3Dexisting_users%26utm_campaign%3Doutreach_2026_12 |

Note: the email link mostly goes to people who already have Atlas, so it measures rating
visits rather than installs.

**iOS (App Store):** campaign links need your provider token (`pt`), which I don't have.
In App Store Connect > Apps > Atlas > Analytics > Sources > Campaigns, use "Generate a
campaign link" to get it, or fill it in here:

`https://apps.apple.com/app/apple-store/id6797224284?pt=[PROVIDER_TOKEN]&ct=[campaign]&mt=8`

Suggested `ct` values (max 40 characters): `reddit_sideproject`, `reddit_indiehackers`,
`reddit_habits`, `tiktok_bio`, `instagram_bio`, `youtube_shorts`, `email_users`.

**One-link tip for bios:** TikTok and Instagram bios hold one link. If most of your
viewers are on Android, use the Play link; otherwise a simple page with both tracked
store links (on a site you already own) avoids splitting the bio.

### 5.3 Deciding after 4 weeks

- **Ratings went from 0 to 5 or more:** the most important box is ticked. Keep the
  in-app prompt as it is and keep talking to users.
- **One channel brought most tracked installs:** do more of that one in January and drop
  the weakest.
- **Traffic came but conversion stayed near 2.4%:** the listing is the bottleneck. Work
  on the first two screenshots and the short description before driving more traffic.
- **Installs came but `first_tend` share dropped:** the audience or the first run is
  off; read the feedback before posting more.
- **Almost nothing moved:** that is a normal outcome for a first month of outreach, not
  a failure. Keep the formats that got even small replies, and remember that Snake
  Classic's growth came almost entirely from Play search, so the store listing keyword
  work (see `docs/ANALYTICS.md`, "Play search terms") may matter more than social in the
  long run.
