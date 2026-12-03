import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:atlas_flutter_app/features/feedback/review_prompt.dart';

void main() {
  late DateTime now;
  late SharedPreferences prefs;
  ReviewPrompt prompt() => ReviewPrompt(prefs, now: () => now);

  /// Tends something on [days] distinct days, ending today.
  Future<void> tendOn(int days) async {
    final end = now;
    for (var i = days - 1; i >= 0; i--) {
      now = end.subtract(Duration(days: i));
      await prompt().recordTend();
    }
    now = end;
  }

  setUp(() async {
    SharedPreferences.setMockInitialValues({});
    prefs = await SharedPreferences.getInstance();
    now = DateTime(2026, 12, 3, 20);
  });

  test('nobody is asked before tending on three distinct days', () async {
    expect(prompt().shouldAsk('1.0.0'), isFalse);
    await tendOn(2);
    expect(prompt().tendedDays, 2);
    expect(prompt().shouldAsk('1.0.0'), isFalse);
  });

  test('several tends on one day count as one day', () async {
    for (var i = 0; i < 5; i++) {
      await prompt().recordTend();
      now = now.add(const Duration(minutes: 10));
    }
    expect(prompt().tendedDays, 1);
    expect(prompt().shouldAsk('1.0.0'), isFalse);
  });

  test('three distinct days make a good moment eligible', () async {
    await tendOn(3);
    expect(prompt().tendedDays, 3);
    expect(prompt().shouldAsk('1.0.0'), isTrue);
  });

  test('asks at most once per app version', () async {
    await tendOn(3);
    await prompt().markAsked('1.0.0');
    now = now.add(const Duration(days: 90));
    expect(prompt().shouldAsk('1.0.0'), isFalse);
    expect(prompt().shouldAsk('1.0.1'), isTrue);
  });

  test('waits at least 30 days between asks, even across versions', () async {
    await tendOn(3);
    await prompt().markAsked('1.0.0');
    now = now.add(const Duration(days: 29));
    expect(prompt().shouldAsk('1.0.1'), isFalse);
    now = now.add(const Duration(days: 1));
    expect(prompt().shouldAsk('1.0.1'), isTrue);
  });

  test('asks at most three times ever', () async {
    await tendOn(3);
    for (var i = 0; i < 3; i++) {
      expect(prompt().shouldAsk('1.0.$i'), isTrue);
      await prompt().markAsked('1.0.$i');
      now = now.add(const Duration(days: 31));
    }
    expect(prompt().shouldAsk('2.0.0'), isFalse);
  });
}
