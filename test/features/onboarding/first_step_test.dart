import 'package:drift/native.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:atlas_flutter_app/core/gamification/days.dart';
import 'package:atlas_flutter_app/data/database/atlas_database.dart';
import 'package:atlas_flutter_app/features/notifications/widgets/notification_primer.dart';
import 'package:atlas_flutter_app/features/onboarding/providers/onboarding_provider.dart';
import 'package:atlas_flutter_app/features/auth/providers/auth_provider.dart';
import 'package:atlas_flutter_app/features/tasks/providers/task_providers.dart';
import 'package:atlas_flutter_app/shared/providers/core_providers.dart';

class _SignedOut extends AuthNotifier {
  @override
  AuthState build() => const AuthState(isInitializing: false);
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('finishing setup', () {
    late AtlasDatabase db;
    late ProviderContainer container;
    setUp(() {
      SharedPreferences.setMockInitialValues({});
      db = AtlasDatabase.forTesting(NativeDatabase.memory());
      container = ProviderContainer(overrides: [
        databaseProvider.overrideWithValue(db),
        authProvider.overrideWith(_SignedOut.new),
        currentUserIdProvider.overrideWithValue('u'),
      ]);
    });
    tearDown(() async {
      container.dispose();
      await db.close();
    });

    for (final focus in [<String>{}, {'calm', 'move'}]) {
      test('gives one thing to do right now (${focus.length} focus areas)', () async {
        await container.read(onboardingProvider.notifier).completeSetup(focusIds: focus);

        final task = (await db.select(db.tasks).get()).single;
        expect(task.title, kFirstStepTitle);
        // A one-off, due today with no time: on Home now, no reminder, and
        // gone once it's done.
        expect(task.type, 'longTerm');
        expect(task.dueDate, dateOnly(DateTime.now()));
        expect(await db.select(db.habits).get(), hasLength(focus.length * 2));
      });
    }

    test('lands on Home without the tour, and remembers the day', () async {
      await container.read(onboardingProvider.notifier).completeSetup();
      final state = container.read(onboardingProvider);
      expect(state.setupComplete, isTrue);
      expect(state.coachMarksSeen, isTrue);
      expect(state.setupDay, dayKey(DateTime.now()));
      final prefs = await SharedPreferences.getInstance();
      expect(prefs.getBool('atlas_coach_marks_seen'), isTrue);
    });
  });

  group('the notification ask', () {
    final now = DateTime(2026, 12, 26, 21);
    test('waits on setup day until something is tended', () {
      expect(notificationAskEarned(tended: false, setupDay: '2026-12-26', now: now), isFalse);
      expect(notificationAskEarned(tended: true, setupDay: '2026-12-26', now: now), isTrue);
    });
    test('comes on a later day either way', () {
      expect(notificationAskEarned(tended: false, setupDay: '2026-12-25', now: now), isTrue);
      expect(notificationAskEarned(tended: false, setupDay: null, now: now), isTrue);
    });
  });
}
