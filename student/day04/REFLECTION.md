# Day 4 reflection

## Question

A candidate contains 82 rows and fails validation because seven rows are invalid. What must happen before the remaining 75 rows can be approved?

## Implementation answer

نرفض المرشح الكامل الفاشل، ونعزل السجلات السبعة مع أسباب الرفض، ثم نعيد التحقق من مرشح جديد يضم 75 سجلًا. إزالة السجلات وحدها لا تمنح موافقة الجودة.

## Evidence from my run

```json
{
  "approved_rows": 75,
  "candidate_rows": 82,
  "quarantined_rows": 7,
  "total_fare_sar": "1880.60",
  "transport_receipts": 219,
  "unique_events": 217
}
```

المصدر: reports/day04_stream_latest.json, reports/day04_quality_latest.json.

## Review of the generated explanation

لم تُسجّل مناقشة صفية أو محاولة شخصية سابقة. راجع الإجابة مع تقارير التنفيذ؛ 
