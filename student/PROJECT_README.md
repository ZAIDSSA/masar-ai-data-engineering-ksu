# مشروع مسار | زايد عبد الرحمن الدوسري

**Modern Data Engineering for AI Systems (SDA-DSC-214)**. مواد الدورة من إعداد **Meaad Al-Marri**، بناءً على [مشروع مسار الأصلي](https://github.com/almiyead-rgb/masar-modern-data-engineering). [@SDAIAAcademy](https://github.com/SDAIAAcademy) **#SDAIAAcademy**

## مشكلة الأعمال

تستقبل شركة نقل افتراضية ملفات رحلات وسائقين وأحداث مواقع. تكرار التسليم يضاعف الإيراد إذا احتُسب كل استلام كرحلة، والوصول المتأخر والتصحيحات يغيّران التقرير. يوفر المشروع أثرًا للمصدر، وصفًا موثوقًا لكل رحلة، ومخرجات BI وميزات AI تراعي وقت توفر المعلومة.

## المعمارية

```mermaid
flowchart LR
  F[CSV and JSON sources] --> B[Bronze: raw Delta receipts]
  B --> S[Silver: typed trips and revisions]
  D[dbt models and tests] --> S
  K[Kafka location events] --> E[Delta event history]
  S --> Q[Great Expectations quality gate]
  Q --> G[Gold release]
  E --> G
  G --> BI[BI facts and dimensions]
  G --> AI[Time-aware AI features and labels]
  Q --> R[Quarantine with reasons]
```

الحوسبة في جلسة Google Colab CPU باستخدام Spark، والتخزين النشط Delta محلي داخل الجلسة. تتولى Delta المعاملات والتاريخ، ويعمل dbt على التحويلات والاختبارات، وتفصل Kafka نقل الأحداث عن هوية الحدث. نسخ الاستكمال الحالية محفوظة في جلسة كولاب وضمن الحزمة المحلية بعد توقف الكتابة؛ تحفظ GitHub الدفاتر المنفذة والتقارير الصغيرة. لم تُرفع نسخ الاستكمال إلى Drive بناءً على اختيار المشارك.

مقارنة البدائل: CSV وحده بسيط لكنه يحتاج إدارة مخصصة للمعاملات والتكرار. مستودع تقليدي مناسب للتقارير لكنه يضيف خدمة منفصلة لحفظ مصادر خام وميزات متنوعة. اختير Mini-Lakehouse لهذا التمرين لربط أثر المصدر وتصحيحات Delta بالتقارير والميزات. [قرارات التصميم](DECISIONS.md) · [افتراضات التكلفة والقياس الفعلي](BENCHMARKS.md).

## التشغيل والنتائج

المشارك: **زايد عبد الرحمن الدوسري**. التشغيل: Google Colab hosted runtime، Python 3.12.13، المصدر `158728244de392d27144dfc90bdb51c5dae494b4`، البداية UTC `2026-12-02T16:08:46.105636+00:00`، تجزئة مجموعة البيانات `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

| اليوم | اللابات | النتيجة المرصودة | الأدلة |
|---|---|---|---|
| [اليوم 1](../day01/STUDENT.ipynb) | 1, 2 | 144 استلامًا، 72 رحلة، 6 سائقين، 216 حدثًا | [التقرير lab01_bronze](evidence/day01/bronze.json)، [التقرير lab02_scan](evidence/day01/benchmark.json) |
| [اليوم 2](../day02/STUDENT.ipynb) | 3 | 75 رحلة و1875.60 ريال؛ dbt: 72،72،75،75 | [التقرير lab03a_staging](evidence/day02/day02_staging_latest.json)، [التقرير lab03b_silver](evidence/day02/day02_silver.json) |
| [اليوم 3](../day03/STUDENT.ipynb) | 4 | 75 رحلة و1880.60 ريال؛ الأجرة المصححة 23.00 | [التقرير lab04a_transactions](evidence/day03/day03_transactions.json)، [التقرير lab04b_maintenance](evidence/day03/day03_maintenance_latest.json) |
| [اليوم 4](../day04/STUDENT.ipynb) | 5, 6 | 219 استلامًا و217 حدثًا؛ عزل 7 وإجازة مرشح جديد 75 | [التقرير lab05_streaming](evidence/day04/day04_stream_latest.json)، [التقرير lab06_quality](evidence/day04/day04_quality_latest.json) |
| [اليوم 5](../day05/STUDENT.ipynb) | 7, 8 | 8 منتجات؛ 75 رحلة و1880.60 ريال و217 حدثًا؛ 3 ميزات و3 تسميات NULL | [التقرير lab07_gold_recovery](evidence/day05/day05_recovery.json)، [التقرير lab08_serving](evidence/day05/day05_serving_latest.json) |

ابدأ بمشغّل الأيام `RUN_ALL_DAYS.ipynb` أو دفاتر الأيام الخمسة بالترتيب. الإصدارات المثبتة في [runtime-target.json](../runtime-target.json). يتم استكمال كل يوم من أرشيف اليوم السابق المتحقق؛ لا تُعاد مرحلة قديمة على بيانات عدلتها مرحلة لاحقة.

## الإجابات اليومية

[اليوم 1](day01/REFLECTION.md) · [اليوم 2](day02/REFLECTION.md) · [اليوم 3](day03/REFLECTION.md) · [اليوم 4](day04/REFLECTION.md) · [اليوم 5](day05/REFLECTION.md)

## الحوكمة والحدود

[الغرض والملكية والتسلسل والوصول والاحتفاظ](GOVERNANCE.md). البيانات اصطناعية. نُفّذت بوابة الجودة والعزل والمصالحة واختبارات المعاملات؛ سياسات صلاحيات المستخدمين والاحتفاظ قرارات تصميم لم تُختبر كخدمة منشورة. لا تتضمن التجربة اختبار حمل إنتاجي أو تدريب نموذج أو دقة تنبؤ أو اتصال Power BI. فشل الكتابة والمرشح الملوث والمرشح غير السليم حالات اختبار مقصودة وحُفظ دليل منعها.

## النسخة النهائية

المستودع: https://github.com/ZAIDSSA/masar-ai-data-engineering-ksu

الفرع: `main`. سجل التشغيل [execution_summary.json](execution_summary.json) يحدد نسخة كود المحركات. معرّف حفظ التسليم النهائي يرفق في رسالة التسليم المنفصلة بعد نشر الملفات. [مطابقة المتطلبات](REQUIREMENTS.md).
