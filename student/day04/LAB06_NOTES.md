# Day 4 - Lab 06

المشارك: **زايد عبد الرحمن الدوسري**

تستند الملاحظة إلى تقارير تشغيل هذا الدفتر.

## التفسير

تمنع بوابة الجودة ترقية المرشح المختلط الفاشل. تُعزل السجلات المعيبة مع أسباب قابلة للمراجعة، ثم يُفحص المرشح الجديد قبل الموافقة. يراقَب عدد المرفوضات وتغير المخطط وتأخر الوصول.

## دليل التشغيل الفعلي

```json
{
  "lab05_streaming": {
    "path": "reports/day04_stream_latest.json",
    "scope": "DAY04_NATIVE_STREAMING",
    "checks": {
      "actual_checkpoint_files_present": true,
      "all_events_link_to_trusted_trips": true,
      "checkpoint_same_for_all_phases": true,
      "event_content_matches_source": true,
      "late_event_retained": true,
      "phase_event_counts": true,
      "phase_transport_counts": true,
      "producer_consumer_offsets_reconcile": true,
      "restart_new_execution_ids": true,
      "restart_same_query_identity": true,
      "source_json_text_preserved": true,
      "transport_keys_always_unique": true,
      "unique_events_delta_readback": true
    }
  },
  "lab06_quality": {
    "path": "reports/day04_quality_latest.json",
    "scope": "DAY04_NATIVE_QUALITY",
    "checks": {
      "approved_readback_same_business_contents": true,
      "data_docs_exist_for_all_three_cases": true,
      "failed_candidate_not_promoted": true,
      "mixed_candidate_fails_gx": true,
      "native_mixed_counts": true,
      "native_reasons_match_reference": true,
      "quarantine_delta_readback": true,
      "source_silver_untouched": true,
      "trusted_and_rechecked_pass_gx": true
    }
  }
}
```

## هوية التنفيذ والنتيجة

المشارك: **زايد عبد الرحمن الدوسري**. التشغيل: Google Colab hosted runtime، Python 3.12.13، المصدر `158728244de392d27144dfc90bdb51c5dae494b4`، البداية UTC `2026-12-02T16:08:46.105636+00:00`، تجزئة مجموعة البيانات `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

شُغلت خلايا دفتر `day04/STUDENT.ipynb` وعددها 7 خلية كود دون تخطي.

```json
{
  "dataset": "MASAR_SMALL_V1",
  "day": 4,
  "metrics": {
    "approved_rows": 75,
    "candidate_rows": 82,
    "quarantined_rows": 7,
    "total_fare_sar": "1880.60",
    "transport_receipts": 219,
    "unique_events": 217
  },
  "schema_version": "1.0"
}
```

## الإعادة والاستكمال

تُفحص مساواة محتوى الأعمال في تقارير المراحل، مع السماح بتغير وقت التشغيل ومعرفه. استُعيد ملف تسليم اليوم السابق في مجلد جديد للأيام 2-5، وتحقق كل ملف في الأرشيف بتجزئته قبل الاستكمال. الأداء مقاس على بيانات تدريبية صغيرة؛ لا يمثل اختبار حمل إنتاجي.

## مثال رفض مرصود ومراقبته

قواعد العمل تشمل إيجابية الأجرة ووجود السائق وسلامة التوقيت. مثال فعلي من سجل العزل:

```json
{
  "candidate_row": 1,
  "reason_codes": [
    "MISSING_TRIP_ID"
  ],
  "row": {
    "city": "Riyadh",
    "distance_km": "3.50",
    "driver_id": "SYN_D001",
    "driver_rating": "4.3",
    "duration_seconds": 480,
    "end_utc": "2026-06-01T03:08:00Z",
    "fare_sar": "18.00",
    "source_revision": 1,
    "start_utc": "2026-06-01T03:00:00Z",
    "trip_date_local": "2026-06-01",
    "trip_id": null,
    "vehicle_type": "sedan"
  },
  "trip_id": null
}
```

إشارة المراقبة: عدد المرفوضات ونسبتها 7/82، مع عدّ أسباب الرفض. يُمنع نشر المرشح الفاشل؛ يُفحص مرشح جديد قبل الموافقة.
