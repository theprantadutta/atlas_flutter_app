# App Store Connect: handover for a macOS session

Last updated 2026-12-03 by the macOS session that worked through this list.
Each step says why, with the real numbers behind it. Steps 1 to 5 are done;
see the status block below for what actually happened, including three places
where reality did not match the plan.

## Next for a macOS session: ship 2.1.5 (21), added 2026-12-24

2.1.4 is live on the App Store. 2.1.5 improves the first minute after setup;
the reasons and numbers are in `docs/ANALYTICS.md` (2026-12-24, second look).

1. Pull master, build and upload 2.1.5 (21).
2. Test on a real iPhone, fresh install, "Try it without an account":
   - Setup leads straight to Home: no examples question, no tour, no sheet.
   - "Start here" is under the hero with "Take three slow breaths" and Tend.
   - After Tend, the reminders sheet comes about 4 seconds later, once.
   - Make an account afterwards: what was tended must still be there.
3. What's New, all languages: copy from `docs/store_listings/RELEASE_NOTES_2.1.5.md`.
4. The screenshots are still the old design (step 6 below). Best done now, before
   the New Year posts send people to the page.

## Status after the macOS session (2026-12-03)

| Step | State |
|---|---|
| 1. Check where iOS stands | Done. 2.1.2 was approved and is live. Nothing was rejected. |
| 2. Build and submit 2.1.4 (20) | Done. IPA built, uploaded via Transporter, build 20 attached, submitted 2026-12-03. Version is Waiting for Review. **Except step 2.4, the device testing, which nobody has run.** |
| 3. Listing positioning | Done. Subtitle, keywords, description and promotional text applied in en-US. Name kept. |
| 4. Localizations | Done. Indonesian, Hindi and Spanish (Mexico) added, each with its own name, subtitle, keywords, description, promotional text and What's New. |
| 5. Regional prices | Done for 4 countries, effective Dec 4, 2026. See the corrections below. |
| 6. Screenshots | **Not done.** The 30 screenshots that went to review are the ones carried over from 2.1.2, which still show the pre-Daylight design. |
| 7. Server notifications | Nothing to do. Already set. |
| 8. macOS | Not started. |

Three corrections to this document, found by doing the work:

1. **Bangladesh is not possible on iOS.** It is not in Apple's territory list
   for any of the three products, because Apple has no paid storefront there.
   The price table below is 4 countries, not 5.
2. **Apple only sells fixed price tiers**, so three targets moved to the
   nearest point: Pakistan monthly Rs 699 became Rs 700, Pakistan yearly
   Rs 3,499 became Rs 3,900, Philippines lifetime 1,999 became 1,990. India
   and Indonesia landed exactly on the numbers in the table.
3. **"Keep current price for existing subscribers" was never offered**, because
   every change is a decrease. Apple moves existing subscribers to the lower
   price automatically and gives no choice. The lifetime purchase is now on
   manual pricing in those 4 countries, so Apple will not auto-adjust them for
   tax or exchange rates.

Still open, in priority order: the device test in step 2.4, the screenshots in
step 6, then steps 8 and 9.

Related files:
- `docs/ANALYTICS.md`: events, baseline numbers, how to judge each change.
- `docs/store_listings/PLAY_LISTINGS_2026-12.md`: the December positioning and
  the full listing copy in en, id, hi and es (reuse it for iOS).
- `docs/store_listings/SCREENSHOT_CAPTIONS.md` and `tool/screenshots/`:
  translated screenshot captions and the script that composes them (if
  present; made 2026-12-03).
- `docs/growth/OUTREACH_KIT_2026-12.md`: outreach drafts (owner posts them).
- `STORE_LISTING.md`: keyword rules for both stores.

App: **Atlas: Habits & Self-Care**, Apple ID `6797224284`, bundle
`com.pranta.atlas`, SKU `atlas`. Console:
https://appstoreconnect.apple.com/apps/6797224284

Reading the console: the small number under the Name and Subtitle fields is
characters **remaining**, not used. "0" under the subtitle means full.

## Why all this (December 2026 audit, real numbers)

- Play, last 28 days: 20.4K impressions, 270 listing visitors, 1.9%
  conversion, about 20 real new users (after removing Google's test robots,
  Apple reviewers and our own phones). 62 real accounts ever, 13% came back
  on a second day, 0 paying. iOS: about 500 impressions, 16 page views and 8
  downloads a month (page to download ~50%, fine; volume is the problem).
- 64% of Play search visitors typed just "atlas". Generic "habit tracker" is
  owned by apps with millions of installs.
- Decision: position Atlas as the **gentle, no-guilt self-care habit
  tracker**, localize the listing for the countries that send traffic
  (Indonesia, India, Paraguay and Latin America), lower prices there, and get
  first ratings with an in-app prompt.

## What Android already has (to mirror on iOS)

| Change | Android state |
|---|---|
| 2.1.3 (19): guest mode ("Try it without an account"), cancelled purchase no longer a fatal crash, activation analytics | Live |
| 2.1.4 (20): store rating prompt after a fully tended day | In review since 2026-12-03 |
| Listing renamed "Atlas: Self-Care Habit Tracker", new short and full description | Live |
| Listing translations: Indonesian, Hindi, Spanish (Latin America) | Live |
| Lower prices in India, Indonesia, Bangladesh, Pakistan, Philippines | Live (new subscribers only) |
| Translated screenshot captions (id, es-419) | Being uploaded |

## To do, in order

### 1. Check where iOS stands (DONE)

Sign in to App Store Connect (the Windows session was logged out). iOS 2.1.2
was In Review on 2026-11-24; release it if approved. If it was rejected, read
the reason first; it may affect step 2.

### 2. Build and submit iOS 2.1.4 (20) (DONE, except the device test in 2.4)

master already contains everything (2.1.3 and 2.1.4). Steps:

1. `git pull`, check `pubspec.yaml` says `2.1.4+20`.
2. `flutter build ipa --release`, upload with Xcode Organizer or Transporter.
3. New version 2.1.4 in App Store Connect, attach the build.
4. Test on a real iPhone before submitting:
   - Fresh install, Skip intro, "Try it without an account", setup, tend a
     habit, kill and reopen (guest must persist).
   - **Make an account from the guest** (Profile, "Make a free account") and
     confirm the habits are still there. This upgrade has only been tested
     by unit test (`test/data/database/reassign_user_test.dart`), never on a
     device.
   - Aurora tab as a guest shows "Make a free account", not an error.
   - Rating prompt: iOS uses `SKStoreReviewController` through the
     `in_app_review` plugin. In a debug build the sheet always shows; in
     TestFlight it never shows; in production Apple limits it to 3 times a
     year. To trigger it in debug, tend things on 3 different days (or
     edit the prefs keys `review_prompt_tend_days`, see
     `lib/features/feedback/review_prompt.dart`), then finish a whole day.
     On Android this was verified on a device on 2026-12-03: Play's rating
     sheet appeared right after the 100% moment.
5. App Review notes: add one line, "Atlas can be used without an account
   (Try it without an account on the sign-up screen); Aurora, purchases and
   sync ask for a free account." Keep the existing demo account notes; never
   copy them anywhere else.
6. What's New (no em or en dashes, house style), en-US:

> You can now try Atlas without an account, and start right away: habits,
> tasks, goals, your world and reminders all work on your device. Make a
> free account whenever you like to meet Aurora, and everything you've
> tended comes with you.
>
> Atlas also asks, gently and rarely, if you'd like to rate it after a day
> you've fully tended. Plus small fixes and polish.

### 3. Listing: apply the new positioning (DONE)

Do this on the 2.1.4 version (name, subtitle and keywords only change with a
version submission). The current name already fits the niche; keep it.

| Field | Now | New |
|---|---|---|
| Name | `Atlas: Habits & Self-Care` | keep |
| Subtitle | `Daily routines, goals, streaks` | `Gentle habit tracker, no guilt` (30/30) |
| Keywords | `tracker,routine,goal,task,todo,streak,wellbeing,journal,mindfulness,productivity,reminder,planner` | `routine,goal,streak,task,todo,planner,journal,mindful,productivity,reminder,wellbeing,mood,focus` (96/100) |

Keyword rules: singular, no spaces, nothing already in the name or subtitle
(Apple pools them). Description: reuse the en-US full description from
`PLAY_LISTINGS_2026-12.md`, replacing "can be managed in your Google Play
account" with "can be managed in your Apple ID subscription settings".
Promotional text (editable any time, 170 max):

> Try Atlas without an account. A gentle habit tracker where a missed day
> costs nothing, your world keeps growing, and Aurora writes you a letter.

### 4. Listing: add localizations (DONE)

App Store Connect, App Information and the version page, add languages:
Indonesian, Hindi, Spanish (Mexico). Use the copy in
`PLAY_LISTINGS_2026-12.md` (iOS name and subtitle are both 30 max; keep the
"app is in English" line at the end of each description; swap the Google
Play subscription sentence as above). Suggested subtitles (check counts in
the console):

| Language | Subtitle |
|---|---|
| Indonesian | `Habit tracker lembut, tanpa rasa bersalah` is too long; use `Kebiasaan baik tanpa beban` |
| Hindi | `Gentle habit tracker, no guilt` (Indian users search in English) |
| Spanish (Mexico) | `Hábitos y autocuidado sin culpa` is 31, use `Hábitos sin culpa, con calma` |

Each localization needs its own keywords field: build it from the keyword
table in `PLAY_LISTINGS_2026-12.md`, section 1.

### 5. Regional prices (mirror Android) (DONE for 4 countries, Dec 4 2026)

Play prices were changed on 2026-12-03 for new subscribers. Set the closest
App Store price points for the same countries (Subscriptions, each
subscription, Subscription Prices, edit by country; and the lifetime in-app
purchase `atlas_founder_lifetime`). US prices stay $9.99 / $99.99 / $199.99.

| Country | Monthly | Yearly | Lifetime |
|---|---|---|---|
| India | ₹299 | ₹1,499 | ₹2,999 |
| Indonesia | Rp 49,000 | Rp 299,000 | Rp 599,000 |
| Bangladesh | about $3 (৳349 on Play) | about $15 | about $29 |
| Pakistan | Rs 699 (or nearest) | Rs 3,499 | Rs 6,999 |
| Philippines | ₱199 | ₱999 | ₱1,999 |

Why: the old prices were straight exchange-rate conversions (₹1,150 a month
in India, about 3 times ChatGPT Go's ₹399). Choose "keep current price for
existing subscribers" when asked.

### 6. Screenshots (NOT DONE)

- The iOS screenshots still show the old, pre-Daylight design
  (`ios_app_store_screenshots/`, `ipad_app_store_screenshots/`). Capture a
  new set on a simulator or iPhone with the example data on (lead with the
  growing world, the habit list and Aurora's letter, not the login screen).
  Sizes: 6.9" iPhone (1320x2868) is the required set; 13" iPad if the iPad
  app stays enabled.
- Localized captions: the Play set has Indonesian and Spanish captions made
  by `tool/screenshots/compose_localized.py` (strings in
  `docs/store_listings/SCREENSHOT_CAPTIONS.md`). Run the same script against
  the new iOS captures for the Indonesian and Spanish localizations.
- The app UI itself is English only, so screenshots show English screens.

### 7. Server notifications check

Production URL is set to
`https://atlas.pranta.dev/api/v1/billing/apple/notifications` (answers 200).
After the next real iOS subscription event, check the API logs for
`POST /api/v1/billing/apple/notifications` and the matching row in
`purchases`. **Sandbox URL stays empty on purpose**: the handler doesn't
check `environment`, and there is one database, so TestFlight events would
change real accounts. Only set it once the handler ignores sandbox or there
is a staging API.

### 8. macOS

Atlas is not on the Mac App Store; the `macos/` folder is the Flutter
template and has never been shipped. Options, cheapest first:
1. In App Store Connect, Pricing and Availability, make sure "iPhone and iPad
   Apps on Apple Silicon Macs" is on, so Mac users can install the iPad app
   with no extra work.
2. A real macOS build is a separate project (window sizing, menus, sign in
   with Apple on macOS, StoreKit for Mac, notarization). Don't start it
   without numbers that say Mac users want it.

### 9. After shipping

- Add each change with its date to the "Changes to judge" table in
  `docs/ANALYTICS.md`.
- 28 days after the listing changes go live, compare App Store Analytics >
  Acquisition > Sources (search vs browse) and downloads by territory
  against the baseline above.
- In-app localization (UI in Indonesian and Spanish, Aurora replying in the
  user's language) is the next big step if the translated listings bring
  visitors from those countries. Pinpoint did it with gen-l10n ARB files and
  an in-app language setting; see that project for the pattern.

## Don't do

- Don't put credentials, review-account details or personal contact info in
  any repo file or chat.
- No co-author or AI attribution in commit messages (owner's rule).
- No em or en dashes in any user-facing copy (house style).
