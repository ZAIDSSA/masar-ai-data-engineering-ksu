# Day 5 - Lab 08

المشارك: **زايد عبد الرحمن الدوسري**

تستند الملاحظة إلى تقارير تشغيل هذا الدفتر.

## التفسير

تختلف حبة البيانات بين حقيقة الرحلة وميزات المدينة. تُجمع أحداث GPS قبل ضمها إلى الأجور لمنع تضخيم الإيراد. تُستخدم المعلومات المتاحة عند وقت القرار فقط، وتبقى النتائج المستقبلية غير المرصودة NULL.

## دليل التشغيل الفعلي

```json
{
  "lab07_gold_recovery": {
    "path": "reports/day05_recovery.json",
    "scope": "DAY05_NATIVE_RECOVERY",
    "checks": {
      "content_equal": true,
      "injected_failure_observed": true,
      "previous_release_preserved": true,
      "rebuild_has_new_identity": true
    }
  },
  "lab08_serving": {
    "path": "reports/day05_serving_latest.json",
    "scope": "DAY05_NATIVE_SERVING",
    "checks": {
      "ai.zone_hourly_features_schema_and_keys": true,
      "ai.zone_hourly_labels_schema_and_keys": true,
      "bi.dim_date_schema_and_keys": true,
      "bi.dim_driver_schema_and_keys": true,
      "bi.dim_zone_schema_and_keys": true,
      "bi.fact_trips_schema_and_keys": true,
      "events_aggregated_before_join": true,
      "fact_grain_75": true,
      "feature_availability_checked": true,
      "feature_label_keys_aligned": true,
      "foreign_keys_valid": true,
      "gold.driver_daily_schema_and_keys": true,
      "gold.zone_hourly_demand_schema_and_keys": true,
      "gold_fact_totals_match": true,
      "group_grains_reconcile": true,
      "labels_not_fabricated": true
    }
  }
}
```

## هوية التنفيذ والنتيجة

المشارك: **زايد عبد الرحمن الدوسري**. التشغيل: Google Colab hosted runtime، Python 3.12.13، المصدر `158728244de392d27144dfc90bdb51c5dae494b4`، البداية UTC `2026-12-02T16:08:46.105636+00:00`، تجزئة مجموعة البيانات `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

شُغلت خلايا دفتر `day05/STUDENT.ipynb` وعددها 6 خلية كود دون تخطي.

```json
{
  "dataset": "MASAR_SMALL_V1",
  "day": 5,
  "metrics": {
    "gps_events": 217,
    "table_counts": {
      "ai.zone_hourly_features": 3,
      "ai.zone_hourly_labels": 3,
      "bi.dim_date": 3,
      "bi.dim_driver": 6,
      "bi.dim_zone": 3,
      "bi.fact_trips": 75,
      "gold.driver_daily": 18,
      "gold.zone_hourly_demand": 75
    },
    "total_fare_sar": "1880.60",
    "trip_count": 75,
    "unobserved_labels": 3
  },
  "schema_version": "1.0"
}
```

## الإعادة والاستكمال

تُفحص مساواة محتوى الأعمال في تقارير المراحل، مع السماح بتغير وقت التشغيل ومعرفه. استُعيد ملف تسليم اليوم السابق في مجلد جديد للأيام 2-5، وتحقق كل ملف في الأرشيف بتجزئته قبل الاستكمال. الأداء مقاس على بيانات تدريبية صغيرة؛ لا يمثل اختبار حمل إنتاجي.
