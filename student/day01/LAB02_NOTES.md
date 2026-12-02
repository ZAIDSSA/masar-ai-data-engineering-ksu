# Day 1 - Lab 02

المشارك: **زايد عبد الرحمن الدوسري**

تستند الملاحظة إلى تقارير تشغيل هذا الدفتر.

## التفسير

المقارنة تقرأ تعداد الأعمال نفسه من CSV ومن نسخة Delta الأولى. زمن القراءة محلي وعلى عينة صغيرة؛ لا يعمم على أداء سحابي أو إنتاجي. وحدات التكلفة تعليمية افتراضية.

## دليل التشغيل الفعلي

```json
{
  "lab01_bronze": {
    "path": "reports/bronze.json",
    "scope": "DAY01_BRONZE_ENGINE",
    "checks": {
      "base_csv_columns_are_strings": true,
      "business_trip_count_unchanged": true,
      "expected_totals": true,
      "initial_snapshot_retained": true,
      "payloads_and_source_hashes_preserved": true,
      "real_delta_files_present": true,
      "two_trip_deliveries": true
    }
  },
  "lab02_scan": {
    "path": "reports/benchmark.json",
    "scope": "DAY01_SPARK_LOCAL_BENCHMARK",
    "checks": {
      "equal_source_populations": true,
      "positive_measured_samples": true,
      "query_plans_saved": true,
      "query_results_match_oracle": true
    }
  }
}
```

## هوية التنفيذ والنتيجة

المشارك: **زايد عبد الرحمن الدوسري**. التشغيل: Google Colab hosted runtime، Python 3.12.13، المصدر `158728244de392d27144dfc90bdb51c5dae494b4`، البداية UTC `2026-12-02T16:08:46.105636+00:00`، تجزئة مجموعة البيانات `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

شُغلت خلايا دفتر `day01/STUDENT.ipynb` وعددها 8 خلية كود دون تخطي.

```json
{
  "dataset": "MASAR_SMALL_V1",
  "day": 1,
  "metrics": {
    "bronze_trip_receipts": 144,
    "drivers": 6,
    "gps_events": 216,
    "unique_trips": 72
  },
  "schema_version": "1.0"
}
```

## الإعادة والاستكمال

تُفحص مساواة محتوى الأعمال في تقارير المراحل، مع السماح بتغير وقت التشغيل ومعرفه. استُعيد ملف تسليم اليوم السابق في مجلد جديد للأيام 2-5، وتحقق كل ملف في الأرشيف بتجزئته قبل الاستكمال. الأداء مقاس على بيانات تدريبية صغيرة؛ لا يمثل اختبار حمل إنتاجي.
