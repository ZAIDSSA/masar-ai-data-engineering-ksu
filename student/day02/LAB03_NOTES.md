# Day 2 - Lab 03

المشارك: **زايد عبد الرحمن الدوسري**

تستند الملاحظة إلى تقارير تشغيل هذا الدفتر.

## التفسير

تُضبط الأنواع وأسماء المدن ثم يُدمج سجل واحد لكل trip_id. وصول الرحلات المتأخرة يزيد الأعمال، أما إعادة الملف نفسه فلا تزيدها. تُفحص مراحل dbt الفعلية مع نماذجها واختباراتها.

## دليل التشغيل الفعلي

```json
{
  "lab03a_staging": {
    "path": "reports/day02_staging_latest.json",
    "scope": "DAY02_STAGING_ENGINE",
    "checks": {
      "counts_verified": true,
      "delta_readback": true,
      "drivers_unique_and_join_safe": true,
      "gps_valid": true,
      "typed_values_match_source_oracle": true
    }
  },
  "lab03b_silver": {
    "path": "reports/day02_silver.json",
    "scope": "DAY02_SILVER_ENGINE",
    "checks": {
      "actual_delta_files": true,
      "all_scenarios_match_independent_oracle": true,
      "business_keys_unique": true,
      "late_rows_retained": true,
      "replay_preserves_business_content": true
    }
  }
}
```

## هوية التنفيذ والنتيجة

المشارك: **زايد عبد الرحمن الدوسري**. التشغيل: Google Colab hosted runtime، Python 3.12.13، المصدر `41f518e304903e4a4099f0657d56e4df8fdbe8d3`، البداية UTC `2026-12-03T15:53:48.008731+00:00`، تجزئة مجموعة البيانات `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

شُغلت خلايا دفتر `day02/STUDENT.ipynb` وعددها 7 خلية كود دون تخطي.

```json
{
  "dataset": "MASAR_SMALL_V1",
  "day": 2,
  "metrics": {
    "bronze_trip_receipts": 150,
    "dbt_phase_rows": [
      72,
      72,
      75,
      75
    ],
    "silver_trips": 75,
    "total_fare_sar": "1875.60"
  },
  "schema_version": "1.0"
}
```

## الإعادة والاستكمال

تُفحص مساواة محتوى الأعمال في تقارير المراحل، مع السماح بتغير وقت التشغيل ومعرفه. استُعيد ملف تسليم اليوم السابق في مجلد جديد للأيام 2-5، وتحقق كل ملف في الأرشيف بتجزئته قبل الاستكمال. الأداء مقاس على بيانات تدريبية صغيرة؛ لا يمثل اختبار حمل إنتاجي.
