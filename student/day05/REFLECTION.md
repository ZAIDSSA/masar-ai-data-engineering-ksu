# Day 5 reflection

## Question

Your BI fact table has 75 rows, while the AI feature table has three. Does this show that 72 trips were lost? Explain what a row represents in each table.

## Implementation answer

لا تعني ثلاثة صفوف ميزات فقدان الرحلات. جدول الحقائق يمثل رحلة واحدة لكل صف، وصف الميزات يمثل مدينة ووقت قرار وأفق تنبؤ. تُجمع الرحلات المؤهلة تاريخيًا وتبقى التسميات المستقبلية غير المرصودة NULL.

## Evidence from my run

```json
{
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
}
```

المصدر: reports/day05_recovery.json, reports/day05_serving_latest.json.

## Review of the generated explanation

لم تُسجّل مناقشة صفية أو محاولة شخصية سابقة. راجع الإجابة مع تقارير التنفيذ؛ 
