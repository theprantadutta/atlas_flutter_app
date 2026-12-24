import 'package:material_ui/material_ui.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:atlas_flutter_app/core/gamification/days.dart';
import 'package:atlas_flutter_app/features/auth/providers/auth_provider.dart';

import 'package:atlas_flutter_app/features/habits/providers/habit_providers.dart';
import 'package:atlas_flutter_app/features/tasks/providers/task_providers.dart';
import 'package:atlas_flutter_app/shared/themes/app_colors.dart';

/// Device-level: the value-proposition intro shown *before* sign-in. Kept per
/// device (not per account) because it is what earns the sign-up.
const _kIntroSeen = 'atlas_intro_seen';

/// Account-level: the personalisation step shown after sign-in.
const _kSetupComplete = 'atlas_setup_complete';
const _kCoachMarksSeen = 'atlas_coach_marks_seen';

/// The local day setup was finished, as a day key. Missing for anyone who set
/// up before this was recorded.
const _kSetupDay = 'atlas_setup_day';

/// The first thing on a new person's Home: small enough to do on the spot, so
/// the first tend is seconds away. Most starter habits belong to later in the
/// day, and people who opened Atlas to nothing they could do right then looked
/// around and left (docs/ANALYTICS.md, 2026-12-24).
const kFirstStepTitle = 'Take three slow breaths';

/// A gentle starting intention the user can pick during onboarding. Each area
/// seeds a couple of matching habits so the world has something to tend on day
/// one — the user's own choice, not example data.
class FocusArea {
  const FocusArea({
    required this.id,
    required this.label,
    required this.blurb,
    required this.icon,
    required this.color,
    required this.category,
    required this.habits,
  });

  final String id;
  final String label;
  final String blurb;
  final IconData icon;
  final Color color;

  /// Drift habit category these seed into.
  final String category;

  /// (title, gentle note) pairs seeded when this area is chosen.
  final List<(String, String)> habits;
}

const kFocusAreas = <FocusArea>[
  FocusArea(
    id: 'calm',
    label: 'Calm',
    blurb: 'Quiet the noise',
    icon: Icons.self_improvement_rounded,
    color: AppColors.categoryMindfulness,
    category: 'mindfulness',
    habits: [
      ('Take 10 quiet minutes', 'Breathe, sit, just be'),
      ('Wind down before bed', 'Let the day settle'),
    ],
  ),
  FocusArea(
    id: 'move',
    label: 'Move',
    blurb: 'Feel good in your body',
    icon: Icons.directions_walk_rounded,
    color: AppColors.categoryFitness,
    category: 'fitness',
    habits: [
      ('Move your body', 'Any movement counts'),
      ('Stretch for 10 minutes', 'Loosen up'),
    ],
  ),
  FocusArea(
    id: 'health',
    label: 'Health',
    blurb: 'Small daily care',
    icon: Icons.favorite_rounded,
    color: AppColors.categoryHealth,
    category: 'health',
    habits: [
      ('Drink enough water', 'A glass at a time'),
      ('Rest properly tonight', 'Sleep is self-care'),
    ],
  ),
  FocusArea(
    id: 'learn',
    label: 'Learn',
    blurb: 'Grow your mind',
    icon: Icons.menu_book_rounded,
    color: AppColors.categoryLearning,
    category: 'learning',
    habits: [
      ('Read for 20 minutes', 'A few pages is plenty'),
    ],
  ),
  FocusArea(
    id: 'connect',
    label: 'Connect',
    blurb: 'Stay close to people',
    icon: Icons.people_alt_rounded,
    color: AppColors.categorySocial,
    category: 'social',
    habits: [
      ('Reach out to someone', 'A message is enough'),
    ],
  ),
  FocusArea(
    id: 'create',
    label: 'Create',
    blurb: 'Make something',
    icon: Icons.brush_rounded,
    color: AppColors.categoryCreative,
    category: 'creative',
    habits: [
      ('Make something small', 'Progress over polish'),
    ],
  ),
];

/// Tracks the three first-run stages: the pre-auth intro, the post-auth
/// personalisation, and the Home walkthrough.
class OnboardingState {
  const OnboardingState({
    this.loaded = false,
    this.introSeen = false,
    this.setupComplete = false,
    this.coachMarksSeen = false,
    this.setupDay,
  });

  final bool loaded;
  final bool introSeen;
  final bool setupComplete;
  final bool coachMarksSeen;

  /// The day key setup was finished on, when known.
  final String? setupDay;

  OnboardingState copyWith({
    bool? loaded,
    bool? introSeen,
    bool? setupComplete,
    bool? coachMarksSeen,
    String? setupDay,
  }) {
    return OnboardingState(
      loaded: loaded ?? this.loaded,
      introSeen: introSeen ?? this.introSeen,
      setupComplete: setupComplete ?? this.setupComplete,
      coachMarksSeen: coachMarksSeen ?? this.coachMarksSeen,
      setupDay: setupDay ?? this.setupDay,
    );
  }
}

/// Whether an account was created well before now (so this is a sign-in to an
/// existing account, not a fresh signup).
bool isReturningAccount(DateTime createdAt, {DateTime? now}) =>
    (now ?? DateTime.now()).difference(createdAt) > const Duration(minutes: 30);

class OnboardingController extends Notifier<OnboardingState> {
  @override
  OnboardingState build() {
    _load();
    // Start over for whoever signs in (or out), re-reading the prefs that
    // logout just cleared. A listener rather than a watch, so a failing auth
    // provider can't take onboarding down with it.
    ref.listen(authProvider.select((s) => s.user?.id), (previous, next) {
      if (previous == next) return;
      state = const OnboardingState();
      _load();
    });
    // An account that already existed before this sign-in (a new phone, a
    // reinstall) has been set up already: skip setup rather than add a second
    // set of starter habits that sync would then duplicate.
    ref.listen(authProvider.select((s) => s.user), (_, user) {
      if (user != null && isReturningAccount(user.createdAt)) {
        _markSetupDone();
      }
    }, fireImmediately: true);
    return const OnboardingState();
  }

  Future<void> _markSetupDone() async {
    final prefs = await SharedPreferences.getInstance();
    if (prefs.getBool(_kSetupComplete) ?? false) return;
    await prefs.setBool(_kSetupComplete, true);
    state = state.copyWith(setupComplete: true);
  }

  Future<void> _load() async {
    final prefs = await SharedPreferences.getInstance();
    state = OnboardingState(
      loaded: true,
      introSeen: prefs.getBool(_kIntroSeen) ?? false,
      setupComplete: prefs.getBool(_kSetupComplete) ?? false,
      coachMarksSeen: prefs.getBool(_kCoachMarksSeen) ?? false,
      setupDay: prefs.getString(_kSetupDay),
    );
  }

  /// The pre-auth pitch has been read; the sign-in screens can take over.
  Future<void> markIntroSeen() async {
    if (state.introSeen) return;
    state = state.copyWith(introSeen: true);
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_kIntroSeen, true);
  }

  /// Finish setup, seeding habits for each chosen focus area. Everything is
  /// written to Drift first (offline-first) and marked dirty for later sync.
  /// Everyone also gets one small thing for right now ([kFirstStepTitle]), a
  /// one-off that is gone once it's done.
  ///
  /// The Home tour doesn't follow: people find their own way around, and it
  /// stood between them and their first tend. It stays under "Replay the tour".
  Future<void> completeSetup({Set<String> focusIds = const {}}) async {
    final userId = ref.read(currentUserIdProvider);
    final today = DateTime.now();
    await ref.read(taskActionsProvider).createFirstStep(
          userId: userId,
          title: kFirstStepTitle,
          category: 'mindfulness',
        );
    if (focusIds.isNotEmpty) {
      final habits = ref.read(habitActionsProvider);
      for (final area in kFocusAreas.where((a) => focusIds.contains(a.id))) {
        for (final (title, note) in area.habits) {
          await habits.create(
            userId: userId,
            title: title,
            note: note,
            category: area.category,
          );
        }
      }
    }
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_kSetupComplete, true);
    await prefs.setBool(_kCoachMarksSeen, true);
    await prefs.setString(_kSetupDay, dayKey(today));
    state = state.copyWith(
      loaded: true,
      setupComplete: true,
      coachMarksSeen: true,
      setupDay: dayKey(today),
    );
  }

  /// Remember that the Home coach marks have been shown.
  Future<void> markCoachMarksSeen() async {
    if (state.coachMarksSeen) return;
    state = state.copyWith(coachMarksSeen: true);
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_kCoachMarksSeen, true);
  }

  /// Arm the Home walkthrough again, without touching the intro or the
  /// personalisation the user has already been through. This is what the
  /// "Replay the tour" row in Settings calls.
  Future<void> replayCoachMarks() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_kCoachMarksSeen, false);
    state = state.copyWith(coachMarksSeen: false);
  }

  /// Replay the whole first run: intro, personalisation and walkthrough. Used
  /// when local data is erased, which puts the account back at day one.
  Future<void> reset() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_kIntroSeen, false);
    await prefs.setBool(_kSetupComplete, false);
    await prefs.setBool(_kCoachMarksSeen, false);
    state = state.copyWith(
      introSeen: false,
      setupComplete: false,
      coachMarksSeen: false,
    );
  }
}

final onboardingProvider =
    NotifierProvider<OnboardingController, OnboardingState>(
  OnboardingController.new,
);
