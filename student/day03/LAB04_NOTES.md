# Day 3 - Lab 04

المشارك: **زايد عبد الرحمن الدوسري**

تستند الملاحظة إلى تقارير تشغيل هذا الدفتر.

## التفسير

التصحيح يعين قيمة الأجرة ورقم المراجعة المعتمدين مرة واحدة. تُرفض المراجعة القديمة أو المتعارضة. تمارين الحذف والاسترجاع وتطور المخطط تستخدم نسخًا معزولة وVACUUM تجريبيًا غير حاذف.

## دليل التشغيل الفعلي

```json
{
  "lab04a_transactions": {
    "path": "reports/day03_transactions.json",
    "scope": "DAY03_TRANSACTIONS_ENGINE",
    "checks": {
      "actual_prior_version_read": true,
      "business_rows_stay_75": true,
      "mixed_valid_invalid_batch_rejected_atomically": true,
      "native_correction_matches_source_expectation": true,
      "replay_and_stale_delivery_preserve_values": true,
      "same_revision_conflict_rejected": true
    }
  },
  "lab04b_maintenance": {
    "path": "reports/day03_maintenance_latest.json",
    "scope": "DAY03_MAINTENANCE_ENGINE",
    "checks": {
      "approved_evolution_preserves_business_values": true,
      "compaction_preserves_values": true,
      "delete_affects_copy_only": true,
      "restore_creates_new_commit": true,
      "trusted_silver_unchanged": true,
      "unexpected_column_rejected": true,
      "vacuum_is_non_destructive_dry_run": true
    }
  }
}
```

## هوية التنفيذ والنتيجة

المشارك: **زايد عبد الرحمن الدوسري**. التشغيل: Google Colab hosted runtime، Python 3.12.13، المصدر `41f518e304903e4a4099f0657d56e4df8fdbe8d3`، البداية UTC `2026-12-03T15:53:48.008731+00:00`، تجزئة مجموعة البيانات `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

شُغلت خلايا دفتر `day03/STUDENT.ipynb` وعددها 6 خلية كود دون تخطي.

```json
{
  "dataset": "MASAR_SMALL_V1",
  "day": 3,
  "metrics": {
    "corrected_fare_sar": "23.00",
    "silver_trips": 75,
    "total_fare_sar": "1880.60"
  },
  "schema_version": "1.0"
}
```

## الإعادة والاستكمال

تُفحص مساواة محتوى الأعمال في تقارير المراحل، مع السماح بتغير وقت التشغيل ومعرفه. استُعيد ملف تسليم اليوم السابق في مجلد جديد للأيام 2-5، وتحقق كل ملف في الأرشيف بتجزئته قبل الاستكمال. الأداء مقاس على بيانات تدريبية صغيرة؛ لا يمثل اختبار حمل إنتاجي.
