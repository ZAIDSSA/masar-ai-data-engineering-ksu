"""Evidence-based notes prepared with assistance; never fabricate learner history."""
from pathlib import Path
import json

NAME = 'زايد عبد الرحمن الدوسري'
LABS = {1:(1,2),2:(3,),3:(4,),4:(5,6),5:(7,8)}
INTERPRETATIONS = {
1:'البرونز يحفظ الاستلامات كما وصلت مع بيانات المصدر. المفتاح trip_id يميز الرحلة، بينما driver_id يمكن أن يتكرر لرحلات مختلفة. لا يُستخدم مجموع أجرة الاستلامات المكررة كإيراد أعمال.',
2:'المقارنة تقرأ تعداد الأعمال نفسه من CSV ومن نسخة Delta الأولى. زمن القراءة محلي وعلى عينة صغيرة؛ لا يعمم على أداء سحابي أو إنتاجي. وحدات التكلفة تعليمية افتراضية.',
3:'تُضبط الأنواع وأسماء المدن ثم يُدمج سجل واحد لكل trip_id. وصول الرحلات المتأخرة يزيد الأعمال، أما إعادة الملف نفسه فلا تزيدها. تُفحص مراحل dbt الفعلية مع نماذجها واختباراتها.',
4:'التصحيح يعين قيمة الأجرة ورقم المراجعة المعتمدين مرة واحدة. تُرفض المراجعة القديمة أو المتعارضة. تمارين الحذف والاسترجاع وتطور المخطط تستخدم نسخًا معزولة وVACUUM تجريبيًا غير حاذف.',
5:'رسالة Kafka هي واقعة نقل، والحدث التجاري يميزه event_id. استئناف الاستعلام بنفس checkpoint يمنع إعادة استلام الرسائل السابقة، لكن إزالة تكرار الأحداث تبقى قاعدة أعمال مستقلة. الحدث المتأخر يُحفظ.',
6:'تمنع بوابة الجودة ترقية المرشح المختلط الفاشل. تُعزل السجلات المعيبة مع أسباب قابلة للمراجعة، ثم يُفحص المرشح الجديد قبل الموافقة. يراقَب عدد المرفوضات وتغير المخطط وتأخر الوصول.',
7:'تنشر منتجات Gold بعد الفحص والمصالحة. فشل مرشح جديد لا يغير مؤشر الإصدار السليم. تُثبت تجربة التعافي مساواة محتوى الأعمال بعد الاسترجاع.',
8:'تختلف حبة البيانات بين حقيقة الرحلة وميزات المدينة. تُجمع أحداث GPS قبل ضمها إلى الأجور لمنع تضخيم الإيراد. تُستخدم المعلومات المتاحة عند وقت القرار فقط، وتبقى النتائج المستقبلية غير المرصودة NULL.'}

def complete_notes(root, work, day):
    from masar.native_contracts import STAGES, read_stage_report
    root, work = Path(root), Path(work)
    stages = {1:['lab01_bronze','lab02_scan'],2:['lab03a_staging','lab03b_silver'],3:['lab04a_transactions','lab04b_maintenance'],4:['lab05_streaming','lab06_quality'],5:['lab07_gold_recovery','lab08_serving']}[day]
    reports = {s:read_stage_report(work,s) for s in stages}
    evidence = {s:{'path':STAGES[s][0], 'scope':v['scope'], 'checks':v['checks']} for s,v in reports.items()}
    folder=root/f'student/day{day:02}'; folder.mkdir(parents=True,exist_ok=True)
    for lab in LABS[day]:
        content=f'# Day {day} - Lab {lab:02}\n\nالمشارك: **{NAME}**\n\nأُعدّت الملاحظة بمساعدة Codex استنادًا إلى تشغيل هذا الدفتر؛ لا تسجل حضورًا أو مناقشة صفية.\n\n## التفسير\n\n{INTERPRETATIONS[lab]}\n\n## دليل التشغيل الفعلي\n\n```json\n{json.dumps(evidence,ensure_ascii=False,indent=2)}\n```\n'
        (folder/f'LAB{lab:02}_NOTES.md').write_text(content,encoding='utf-8')
    reflection=folder/'REFLECTION.md'
    if reflection.is_file():
        text=reflection.read_text(encoding='utf-8').replace('## My first answer','## Implementation answer prepared with Codex assistance').replace('## What I corrected after discussion','## Review of the generated explanation').replace('[Add a correction if needed, keeping your first answer.]','لم تُسجّل مناقشة صفية أو محاولة شخصية سابقة. راجع الإجابة مع تقارير التنفيذ؛ إعدادها تم بمساعدة Codex.')
        reflection.write_text(text,encoding='utf-8')
    student=root/'student'
    (student/'DECISIONS.md').write_text(f'''# قرارات التصميم

المشارك: {NAME}. أُعدّت هذه القرارات بمساعدة Codex.

اختير Mini-Lakehouse بطبقات Bronze وSilver وGold. يحفظ Bronze أثر التسليم؛ توفر Delta معاملات وتاريخًا؛ تحدد Silver حبة الرحلة بمفتاح trip_id ومراجعة معتمدة. تقدم Gold منتجات منفصلة للتقارير والميزات. البديل البسيط CSV مناسب للبيانات الصغيرة لكنه يحتاج آلية معاملات وتكرار وتصحيح منفصلة. تُستخدم بيانات الدورة الاصطناعية فقط، ولا يتطلب المشروع خدمات سحابية مدفوعة. وحدات التكلفة TU افتراضية، ولا تمثل فاتورة مزود.
''',encoding='utf-8')
    benchmark=work/'reports/benchmark.json'
    if benchmark.is_file():
        data=json.loads(benchmark.read_text())
        (student/'BENCHMARKS.md').write_text('# ملاحظات القياس\n\n'+INTERPRETATIONS[2]+'\n\nقياس فعلي من هذه المحاولة:\n\n```json\n'+json.dumps(data,ensure_ascii=False,indent=2)+'\n```\n',encoding='utf-8')
    if day>=4:
        (student/'GOVERNANCE.md').write_text(f'''# الحوكمة والجودة

المشارك: {NAME}. قرارات تدريبية أُعدّت بمساعدة Codex.

الغرض تحليل الطلب والإيراد وبناء ميزات تاريخية من بيانات نقل اصطناعية. مالك مجموعة البيانات التدريبية جهة تقديم الدورة؛ مسؤول تنفيذ هذه النسخة هو المشارك. يمتد التسلسل من ملف المصدر وتجزئته إلى سجل الاستلام ثم الرحلة الموثوقة ثم الإصدار وملف التصدير. يتاح العرض للقارئ على منتجات معتمدة؛ تُقصر الكتابة وإدارة التصحيحات على مسؤول البيانات. تُراجع المرفوضات وأسبابها قبل إنشاء مرشح جديد.

سياسة احتفاظ مقترحة لهذا التمرين: الاحتفاظ بمخرجات الاستكمال حتى انتهاء التقييم ثم مراجعة الحاجة مع منظم الدورة. لا تُقدَّم مدة احتفاظ قانونية أو موافقة تنظيمية. الأسرار وسجلات الحضور والبيانات الحقيقية لا تُضاف إلى المستودع. لا يُعامل NULL المستقبلية كصفر مرصود، ولا تُنشر دقة نموذج لم يُدرَّب.
''',encoding='utf-8')
    metrics={}
    for number in range(1,day+1):
        p=root/f'outputs/day{number:02}_metrics.json'
        if p.is_file(): metrics[f'day{number:02}']=json.loads(p.read_text())
    (student/'PROJECT_README.md').write_text(f'''# مشروع مسار | {NAME}

Modern Data Engineering for AI Systems (SDA-DSC-214). Course materials by **Meaad Al-Marri**, based on [Masar](https://github.com/almiyead-rgb/masar-modern-data-engineering). [@SDAIAAcademy](https://github.com/SDAIAAcademy) **#SDAIAAcademy**

أُعدّ تنفيذ هذه النسخة والملاحظات بمساعدة Codex. بُنيت طبقات Bronze ثم Silver ثم Gold من مجموعة نقل اصطناعية مجمدة؛ تشمل المعالجة التكرار والوصول المتأخر والتصحيح والجودة ومنتجات BI وAI. الترتيب: اليوم الأول ثم الثاني ثم الثالث ثم الرابع ثم الخامس، مع ملف استكمال متحقق لكل مرحلة.

اكتمل تشغيل الخلايا حتى اليوم **{day}** في هذه النسخة. التقارير التالية قياسات محفوظة من المحركات، وليست نسخًا من ملفات القيم المتوقعة. وجود نتيجة صحيحة لا يمنح درجة أو يثبت حضورًا. لا تشمل التجربة اختبار حمل إنتاجي أو تدريب نموذج أو اتصال Power BI.

## النتائج المحسوبة

```json
{json.dumps(metrics,ensure_ascii=False,indent=2)}
```

## الأدلة وإعادة التشغيل

دفاتر الأيام المنفذة في `day01` إلى `day05`؛ الملاحظات في `student/dayNN`؛ التقارير الصغيرة في `student/results`؛ سجل التشغيل الشامل في `student/execution_summary.json`. يحتفظ Drive بأرشيف الاستكمال عند توفره، ويمكن تنزيله من مشغّل كولاب. روابط الأيام ومشغّلها في صفحة المستودع الأساسية.
''',encoding='utf-8')
