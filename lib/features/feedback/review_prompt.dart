import 'dart:async';

import 'package:in_app_review/in_app_review.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:atlas_flutter_app/core/gamification/days.dart';
import 'package:atlas_flutter_app/core/logging/app_logger.dart';
import 'package:atlas_flutter_app/core/telemetry/telemetry.dart';

/// When to ask for a store rating with the native review sheet.
///
/// Only after a good moment, and only once the person has a real habit of
/// using Atlas: they tended something on at least [minDays] distinct days on
/// this device. Then at most once per app version, at most [maxAsks] times
/// ever, and never within [gap] of the last ask. The stores also throttle the
/// sheet on their side, so a "yes" here is a request, not a promise.
///
/// Tend days are counted here rather than read from the XP ledger, because
/// the optional example data writes weeks of history into the ledger that
/// the person never lived.
///
/// Keys are per device, not per account, and survive logout: a rating
/// belongs to the store account on the device, and guests can rate too.
class ReviewPrompt {
  ReviewPrompt(this._prefs, {DateTime Function()? now}) : _now = now ?? DateTime.now;

  final SharedPreferences _prefs;
  final DateTime Function() _now;

  static const minDays = 3;
  static const maxAsks = 3;
  static const gap = Duration(days: 30);

  static const _kTendDays = 'review_prompt_tend_days';
  static const _kLastTendDay = 'review_prompt_last_tend_day';
  static const _kAsks = 'review_prompt_asks';
  static const _kLastAskAt = 'review_prompt_last_ask_at';
  static const _kLastVersion = 'review_prompt_last_version';

  static final _log = AppLog('ReviewPrompt');

  /// Distinct days with at least one tend on this device.
  int get tendedDays => _prefs.getInt(_kTendDays) ?? 0;

  /// Note that something was tended now. Counts each local day once.
  Future<void> recordTend() async {
    final today = dayKey(_now());
    if (_prefs.getString(_kLastTendDay) == today) return;
    await _prefs.setString(_kLastTendDay, today);
    await _prefs.setInt(_kTendDays, tendedDays + 1);
  }

  /// Whether a good moment right now may become a review request.
  bool shouldAsk(String version) {
    if (tendedDays < minDays) return false;
    final asks = _prefs.getInt(_kAsks) ?? 0;
    if (asks >= maxAsks) return false;
    if (_prefs.getString(_kLastVersion) == version) return false;
    final last = _prefs.getInt(_kLastAskAt);
    if (last != null &&
        _now().difference(DateTime.fromMillisecondsSinceEpoch(last)) < gap) {
      return false;
    }
    return true;
  }

  /// Remember an ask, so the limits above hold.
  Future<void> markAsked(String version) async {
    await _prefs.setInt(_kAsks, (_prefs.getInt(_kAsks) ?? 0) + 1);
    await _prefs.setInt(_kLastAskAt, _now().millisecondsSinceEpoch);
    await _prefs.setString(_kLastVersion, version);
  }

  /// Fire and forget from a tend. Never throws.
  static void noteTended() {
    unawaited(() async {
      try {
        await ReviewPrompt(await SharedPreferences.getInstance()).recordTend();
      } catch (_) {/* a rating prompt must never get in the way */}
    }());
  }

  /// Call right after a good moment has finished playing. Shows the native
  /// review sheet if the rules above allow it. Never throws.
  static Future<void> maybeAsk() async {
    try {
      final prompt = ReviewPrompt(await SharedPreferences.getInstance());
      if (prompt.tendedDays < minDays) return;
      final version = (await PackageInfo.fromPlatform()).version;
      if (!prompt.shouldAsk(version)) return;
      final review = InAppReview.instance;
      if (!await review.isAvailable()) return;
      await prompt.markAsked(version);
      Telemetry.reviewPrompted();
      await review.requestReview();
    } catch (e) {
      _log.w('Review prompt skipped: $e');
    }
  }
}
