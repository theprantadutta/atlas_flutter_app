# Measuring Atlas

How to tell whether Atlas is growing, and the baseline to compare against.
Everything here is real data read from the consoles; refresh the baseline
table whenever you take a new reading, and never decide from a single week.

## Where the numbers live

| What | Where |
|---|---|
| Play funnel (impressions, listing visitors, installs) | Play Console > Grow users, and Store listings > "Your performance on Play" |
| Play search terms | Store listings > Visitors > Show details > dimension "Search term" |
| Android crashes the SDK can't see | Play Console > Android vitals > Crashes and ANRs |
| Crashes and non-fatals | Firebase Crashlytics, project `atlas-b9aae` |
| In-app events, funnels, retention | GA4 property `a167242807p529647677` (Firebase Analytics) |
| iOS funnel and sales | App Store Connect > Analytics (app id 6797224284) |
| Revenue | Play Console > Monetize, App Store Connect > Sales, backend `purchases` table |

## Events (all defined in `lib/core/telemetry/telemetry.dart`)

First run, in order:

1. `first_open` (automatic)
2. `intro_page` {page} for each intro page seen, then `intro_exit` {action: skip | create_account | have_account, page}
3. `auth_attempt` {method: email | google | apple, screen: login | signup},
   **or** `guest_start` (tapped "Try it without an account")
4. `legal_accept` {where: auth | gate | guest}
5. `login` / `sign_up` {method}, or `auth_fail` {method, kind: cancelled | network | rejected | server | other}
6. `setup_complete` {focus_count} **(key event)**
7. `first_tend` {minutes}: first habit or task done within 24 h of setup, minutes after setup
8. `day0_three_tends` {minutes}: the third one within those 24 h

`first_tend` and `day0_three_tends` only fire for accounts created on 2.1.3 or
later (the clock starts in setup, which existing users never revisit).
Logic and tests: `lib/core/telemetry/activation.dart`,
`test/core/telemetry/activation_test.dart`.

Guests (no account, local only, since 2.1.3):
- `guest_start` when they begin, `guest_upgrade` {method} when they make an
  account or sign in (their rows move to the account,
  `AtlasDatabase.reassignUser`).
- User property **`account_type`** = `guest` | `account`, registered in GA
  as the user-scoped dimension "Account type". Use it as a breakdown or
  comparison on any report: retention, funnel, paywall.
- Guests can't reach Aurora, purchases or sync; those routes send them to
  sign-up (`firstRunRedirect`), and `ApiService.guest` blocks every
  non-`/auth/` request before it leaves the device.

Using the app: `tend_habit`, `tend_task`, `goal_reached`, `day_complete`,
`level_up`, `aurora_message`, `aurora_letter`.

Ratings: `review_prompt`, when the native store review sheet is requested
after a day is complete (the store decides whether it shows).

Money: `paywall_view` {source}, `paywall_dismiss` {source},
`purchase_start` {product_id, source}, `purchase_complete` {product_id,
trial, lifetime, source}. `source` values are in `PaywallSource`.

GA registrations: custom dimensions for action, page, where, method, screen,
kind, source, product_id, focus_count (plus the others listed under Admin >
Custom definitions); custom metric "Minutes after setup" (`minutes`).

**To do once they first appear in GA (Admin > Events > Recent events, click
the star):** mark `purchase_complete` and `first_tend` as key events. GA
can't star an event that hasn't fired yet.

## The questions to ask, and how

0. **Saved report:** GA > Explore > **"First-run funnel"**: first open, saw
   the intro, chose a way in (`auth_attempt` or `guest_start`), finished
   setup, first habit or task, three done on day 0. Switch the breakdown
   to "Account type" once guests exist.
1. **Is the listing bringing the right people?** Play search terms: share of
   visitors whose term is just "atlas" (people looking for other apps), and
   listing conversion (install clicks / visitors). Compare 28-day windows.
2. **Do new people get through the door?** GA Explore > Funnel exploration
   with the first-run steps above, "open funnel" off, broken down by
   platform. The biggest drop is the thing to fix next.
3. **Do they get going on day 0?** Median `minutes` on `first_tend`, and the
   share of `setup_complete` users who reach `day0_three_tends`. Snake
   Classic found day-0 depth is the best predictor of coming back (1 run: 9%
   D1, 4 to 6 runs: 28%).
4. **Do they come back?** GA Retention report (D1, D7), and Play "7-day
   device retention". Split by whether `first_tend` happened.
5. **Does anyone pay?** `paywall_view` by source, then `purchase_start`, then
   `purchase_complete`. Compare against Play/App Store revenue: the store is
   the source of truth for money.

## Baseline, 2026-11-24 (last 28 days unless noted)

| Metric | Value |
|---|---|
| Play impressions | 33K (peaked ~3,300/day early Nov, ~430/day by Nov 22) |
| Play listing visitors | 292 (search 264, ads/referrals 28) |
| Play search term "atlas" | 174 of 273 search visitors (64%) |
| Play install clicks | 10 (3%); default listing conversion 2.4% |
| Play device acquisitions / first opens | 6 / 4 |
| Play monthly active devices | 12 |
| iOS (30 days) impressions / page views / first downloads | 504 / 16 / 8 |
| GA first_open (both platforms) | 46 |
| GA users reaching paywall / starting a purchase | 3 / 1 (5 attempts, all cancelled) |
| Revenue | $0 |
| Crashlytics crash-free users (7 days) | 90%, the only issue being a cancelled purchase wrongly reported as fatal (fixed in 795911d) |
| Play vitals crashes / ANRs | none |

Before 2.1.2 (28 days to Nov 16), screen views: splash 28, intro 24, legal 13,
login 11, signup 2, setup 7. That is ~70% lost between the intro and setup.

## Changes to judge against this baseline

| Date | Change | Read it by |
|---|---|---|
| 2026-11-21 | 2.1.2 on Play: "Create your account" opens sign-up, documents accepted inline | First-run funnel, `intro_exit` actions |
| 2026-11-24 | Play title "Atlas" to "Atlas: Habit Tracker & Planner", short description now says "habit tracker & daily planner" (sent for review) | Search-term mix and listing conversion, 28 days after approval |
| 2026-11-24 | iOS App Store Server Notifications URL set | Backend logs for `apple/notifications`; iOS renewals/cancels reflected in `purchases` |
| 2.1.3 | Guest mode ("Try it without an account"); `first_tend` / `day0_three_tends`; cancelled purchases no longer fatal | First-run funnel step 3 to 4 (was ~30% before 2.1.2), `guest_start` vs `auth_attempt`, `guest_upgrade` rate, D1/D7 split by Account type, Crashlytics crash-free users |
| 2026-12-03 | Play listing repositioned: "Atlas: Self-Care Habit Tracker", gentle no-guilt copy; Indonesian, Hindi and Spanish (LatAm) listings added | Search-term mix, listing visitors by country, conversion, 28 days after approval |
| 2026-12-03 | Lower Play prices for new subscribers in IN, ID, BD, PK, PH (e.g. India Rs 1,150 to 299 a month) | paywall_view to purchase_start to purchase_complete by country |
| 2.1.4 | Store rating prompt after a fully tended day (`review_prompt`) | Play ratings count (was 0), review_prompt events |
| 2.1.5 (Play review sent 2026-12-24) | First minute: no examples question, no automatic tour, reminders asked after the first tend (or on a later day), "Start here" with a do-it-now first step at the top of Home | Share of `setup_complete` users with `first_tend`, app version 2.1.5 only. Before: 5 of 14 |
| 2.1.5 | `page`, `focus_count` and `trial` sent as text | "Intro page" and "Setup focus count" stop showing "(not set)" |
| 2.1.5 on iOS (review sent 2026-12-25) | App Store page: new Daylight screenshots and first app previews, iPhone and iPad; Indonesian and Spanish captions | App Store Analytics conversion rate by territory, 28 days after approval |

## Readings

### 2026-12-10 (one week after the Dec 3 changes; Play data lags to Dec 6)

Too early and too small to judge; nothing has moved yet.

| Metric | Value | vs baseline |
|---|---|---|
| Play listing visitors, Dec 3 to 6 | 17 (4 days) | same pace as before (~270 per 28 days is ~39 per 4 days, so slightly lower) |
| Play listing conversion, 28 days | 3.7% | was 1.9%, but the window is mostly pre-change |
| Play impressions, 28 days | 17.7K | down 60%, still falling since the early-Nov peak |
| Play installs, Dec 3 to 8 | 0 (last were 2 on Dec 2) | |
| Search term "atlas" share | 62% (105 of 169, 28 days) | was 64% |
| Play ratings | 0 | 0 |
| GA, Dec 3 to 9 | 14 first opens (about 9 to 10 real after removing our A24, a test robot and likely Apple reviewers), 2 guest_start, 8 setup_complete, 2 first_tend, 1 day0_three_tends, 0 review_prompt | new events firing correctly |
| Revenue | $0 | $0 |
| Crash-free users, 7 days | 100% | |

Notes: the production database no longer accepts direct connections on 5432
(the API is healthy), so account counts weren't read this time. iOS 2.1.4
was submitted Dec 3 by the macOS session (see `docs/APP_STORE_CONNECT.md`).
Next reading: the 28-day comparison on or after 2026-12-31.

### 2026-12-24 (three weeks after the Dec 3 changes, 2.1.4 live throughout)

Correction to the reading above: installs after Dec 3 were not zero, Play's
data was late. Dec 8 had 2.

Equal 18-day windows on Play:

| Metric | Nov 15 to Dec 2 | Dec 3 to 20 |
|---|---|---|
| Listing visitors | 115 | 86 |
| Install clicks | 8 (7%) | 7 (8%) |
| Search visitors, term "atlas" | about 70 | 11 |
| Search visitors, other terms | about 37 | 70 |

The listing now draws better matched people, but installs are flat.

| Other | Value |
|---|---|
| Play installs, Dec 3 to 22 | 8 |
| Impressions, 28 days | 16K, steady at 450 to 740 a day |
| Play and App Store ratings | 0 and 0 (review_prompt fired for 1 person) |
| Search rank (Play web, top 30) | "atlas habit" US #1, "habitos y autocuidado" MX #26, all other niche terms not listed |
| Paywall, Dec 4 to 23 | 3 views, 0 purchase starts, $0 |
| Crash-free users, 30 days | 100%; the 11 "Sync failed" non-fatals are mostly SignalR failing to connect, grouped under an old title |

First run, GA users Dec 4 to 23: first_open 18 (4 are Google's IN2025 test
robots), intro 15, auth_attempt 10, guest_start 1, setup_complete 9, Home 14,
first_tend 3, day0_three_tends 1. Day 1 retention is about 5%.

**Biggest leak: Home to first habit.** 14 people reached Home, 3 ever tended.
A new person meets the examples sheet, a 3-step tour and the reminders sheet
before they can tap Tend. That this causes the drop is a hypothesis.

### 2026-12-24, second look: every new person's path (Nov 26 to Dec 23)

Read in GA > Explore > **"First-run paths by hour and city"** (free form tab: hour,
city, event, screen). At this size that is close to one row group per person, and it
answers what the totals can't.

Correction: "14 reached Home, 3 tended" above mixed in existing users. Counted per
person, leaving out one likely Apple reviewer, **14 people finished setup and 5
completed something**; 9 did not.

- **7 of the 9 opened tabs beyond Home**, so they were already past the examples sheet,
  the tour and the reminders sheet. The popups alone don't explain it.
- **5 of the 14 uninstalled on their first visit**; one of them had completed a day.
- One person stays: about two weeks of daily use.
- One person needed three sign-up attempts over 13 days. The first two have no
  outcome event at all, so the cause is unknown.

Working theory, not proven: people looked for something to do and most starter habits
can't be done on the spot ("Wind down before bed"), nor is it obvious what "Tend" does.

Also found: numbers sent to a GA custom dimension show as "(not set)". Send text.
Values for custom metrics (`minutes`) stay numbers.
