# ملاحظات القياس

المقارنة تقرأ تعداد الأعمال نفسه من CSV ومن نسخة Delta الأولى. زمن القراءة محلي وعلى عينة صغيرة؛ لا يعمم على أداء سحابي أو إنتاجي. وحدات التكلفة تعليمية افتراضية.

قياس فعلي من هذه المحاولة:

```json
{
  "cache_condition": "no explicit Spark cache; repeated local reads; OS/JVM/metadata caches not controlled",
  "checks": {
    "equal_source_populations": true,
    "positive_measured_samples": true,
    "query_plans_saved": true,
    "query_results_match_oracle": true
  },
  "dataset_manifest_sha256": "20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3",
  "engine_executed": true,
  "execution_order": [
    [
      "csv",
      "delta_v0"
    ],
    [
      "delta_v0",
      "csv"
    ],
    [
      "csv",
      "delta_v0"
    ],
    [
      "delta_v0",
      "csv"
    ]
  ],
  "expected_and_observed_aggregate": {
    "fare_total": "1794.60",
    "nonnull_fares": 72,
    "rows": 72
  },
  "limitations": [
    "Tiny synthetic fixture",
    "Local CPU and storage only",
    "No guaranteed ranking or speed-up",
    "Not cloud pricing or distributed scalability evidence"
  ],
  "measurements": {
    "csv": {
      "max_s": 0.21116761600001155,
      "median_s": 0.19506141650003883,
      "min_s": 0.17910104099996715,
      "samples_s": [
        0.2016698360000646,
        0.18845299700001306,
        0.21116761600001155,
        0.17910104099996715
      ]
    },
    "delta_v0": {
      "max_s": 1.5645275939998555,
      "median_s": 1.5208384164999416,
      "min_s": 1.4263018189999457,
      "samples_s": [
        1.5645275939998555,
        1.521400758000027,
        1.520276074999856,
        1.4263018189999457
      ]
    }
  },
  "payload_hashes": {
    "csv": "7257378390b1239dd31bb94fb9f8277f0bba15044b797f639cd31a094dd966ba",
    "delta_v0": "7257378390b1239dd31bb94fb9f8277f0bba15044b797f639cd31a094dd966ba"
  },
  "plans": {
    "csv": "reports/plans/csv.txt",
    "delta_v0": "reports/plans/delta_v0.txt"
  },
  "population_rows": 72,
  "repetitions_per_variant": 4,
  "scope": "DAY01_SPARK_LOCAL_BENCHMARK",
  "snapshot_version": 0,
  "spark_version": "3.5.8",
  "timing_scope": "query construction, planning, Spark action and collect; excludes session startup and ingestion",
  "warmups_per_variant": 1
}
```

## افتراضات التكلفة والمثال المضاد

كل القيم TU تعليمية وليست ريالًا أو أسعار مزود. يشمل الحساب زمن البدء والتخزين والمصاريف الإضافية؛ عند اقتراب العمل من اليوم الكامل قد يصبح التشغيل المجدول أعلى تكلفة. الحالات والافتراضات المحسوبة:

```json
{
  "assumptions": {
    "always_on_extra_monthly": "0",
    "cores": "4",
    "days": "30",
    "hours_per_day": "24",
    "price_per_core_hour": "0.50",
    "scheduled_extra_monthly": "30",
    "startup_hours_per_day": "0.25",
    "storage_gib": "100",
    "storage_price_per_gib_month": "0.20",
    "work_hours_per_day": "2"
  },
  "base": {
    "always_on_compute": "1440.00",
    "always_on_hours": "720",
    "always_on_total": "1460.00",
    "break_even_work_hours_per_day": "23.25",
    "difference": "1275.0000",
    "reduction_fraction": "0.8732876712328767123287671233",
    "scheduled_compute": "135.0000",
    "scheduled_hours": "67.50",
    "scheduled_total": "185.0000",
    "storage_each": "20.00",
    "unit": "TU (hypothetical teaching units; not currency)"
  },
  "exclusions": [
    "provider prices",
    "tax",
    "egress",
    "request fees",
    "latency SLA",
    "real Spark benchmark",
    "production sizing"
  ],
  "scope": "ILLUSTRATIVE_COST_ARITHMETIC_ONLY",
  "sensitivity": [
    {
      "always_on_total": "1460.00",
      "difference": "1410.00",
      "scheduled_total": "50.00",
      "work_hours_per_day": "0"
    },
    {
      "always_on_total": "1460.00",
      "difference": "1335.0000",
      "scheduled_total": "125.0000",
      "work_hours_per_day": "1"
    },
    {
      "always_on_total": "1460.00",
      "difference": "1275.0000",
      "scheduled_total": "185.0000",
      "work_hours_per_day": "2"
    },
    {
      "always_on_total": "1460.00",
      "difference": "1155.0000",
      "scheduled_total": "305.0000",
      "work_hours_per_day": "4"
    },
    {
      "always_on_total": "1460.00",
      "difference": "915.0000",
      "scheduled_total": "545.0000",
      "work_hours_per_day": "8"
    },
    {
      "always_on_total": "1460.00",
      "difference": "675.0000",
      "scheduled_total": "785.0000",
      "work_hours_per_day": "12"
    },
    {
      "always_on_total": "1460.00",
      "difference": "315.0000",
      "scheduled_total": "1145.0000",
      "work_hours_per_day": "18"
    },
    {
      "always_on_total": "1460.00",
      "difference": "15.0000",
      "scheduled_total": "1445.0000",
      "work_hours_per_day": "23"
    },
    {
      "always_on_total": "1460.00",
      "difference": "0.0000",
      "scheduled_total": "1460.0000",
      "work_hours_per_day": "23.25"
    },
    {
      "always_on_total": "1460.00",
      "difference": "-30.0000",
      "scheduled_total": "1490.0000",
      "work_hours_per_day": "23.75"
    }
  ],
  "spark_benchmark_executed": false
}
```
