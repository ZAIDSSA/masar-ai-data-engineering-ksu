"""Package observed lab results and complete the published project requirements."""
from pathlib import Path
from datetime import datetime, timezone
import json, shutil, hashlib, zipfile, sys, re

def complete(root):
    root=Path(root).resolve()
    sys.path.insert(0,str(root/'src'))
    from masar.workspace import completed_bronze_workspace
    from masar.native_contracts import STAGES, read_stage_report
    from masar.colab import save_day, inspect_handoff
    out=root/'outputs/zaid_all_days'
    summary=json.loads((out/'execution_summary.json').read_text())
    assert summary['status']=='PASSED' and len(summary['days'])==5
    review=out/'review_publish'
    if review.exists():
        record=review/'student/execution_summary.json'
        archives=[root/'outputs/Masar_Project_Review.zip',root/'outputs/Masar_Project_Complete.zip']
        if record.is_file() and all(p.is_file() for p in archives):
            existing=json.loads(record.read_text(encoding='utf-8'))
            if existing.get('status')=='PASSED' and existing.get('source_revision')==summary['source_revision']:
                for package in archives:
                    with zipfile.ZipFile(package) as archive:
                        assert archive.testzip() is None, 'An existing package is corrupt.'
                for day in existing['days']:
                    archive=out/f'handoffs/day{day["day"]:02}_handoff.zip'
                    inspect_handoff(archive,expected_day=day['day'])
                    assert hashlib.sha256(archive.read_bytes()).hexdigest()==day['handoff_sha256']
                print('REUSED VERIFIED PACKAGE: all five handoffs checked.',flush=True)
                return
        raise FileExistsError('The earlier package is incomplete or belongs to another run. Preserve it and use Run all for a fresh project.')
    review.mkdir()
    carried={}
    stamp=datetime.now(timezone.utc).isoformat()
    identity=f"المشارك: **زايد عبد الرحمن الدوسري**. التشغيل: {summary['host']}، Python {summary['python']}، المصدر `{summary['source_revision']}`، البداية UTC `{summary['started_at_utc']}`، تجزئة مجموعة البيانات `{summary['dataset_manifest_sha256']}`."
    labdays={1:[1,2],2:[3],3:[4],4:[5,6],5:[7,8]}
    allmetrics={f'day{d["day"]:02}':d['metrics']['metrics'] for d in summary['days']}
    evidence_links={}
    for day in summary['days']:
        number=day['day'];label=f'day{number:02}'
        source=out/f'work/{label}'
        work=completed_bronze_workspace(source)
        for relative,text in carried.items():
            p=source/relative;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
        small=review/f'student/evidence/{label}';small.mkdir(parents=True)
        reports={stage:read_stage_report(work,stage) for stage in day['checks']}
        evidence_links[number]=[]
        for stage,report in reports.items():
            rel=STAGES[stage][0];p=work/rel
            shutil.copy2(p,small/p.name)
            evidence_links[number].append(f'[التقرير {stage}](evidence/{label}/{p.name})')
        metrics=source/f'outputs/{label}_metrics.json'
        shutil.copy2(metrics,review/f'student/{label}_metrics.json')
        folder=source/f'student/{label}'
        for lab in labdays[number]:
            note=folder/f'LAB{lab:02}_NOTES.md'
            note.write_text(note.read_text(encoding='utf-8')+f'\n## هوية التنفيذ والنتيجة\n\n{identity}\n\nشُغلت خلايا دفتر `{label}/STUDENT.ipynb` وعددها {day["code_cells_executed"]} خلية كود دون تخطي.\n\n```json\n'+json.dumps(day['metrics'],ensure_ascii=False,indent=2)+'\n```\n\n## الإعادة والاستكمال\n\nتُفحص مساواة محتوى الأعمال في تقارير المراحل، مع السماح بتغير وقت التشغيل ومعرفه. استُعيد ملف تسليم اليوم السابق في مجلد جديد للأيام 2-5، وتحقق كل ملف في الأرشيف بتجزئته قبل الاستكمال. الأداء مقاس على بيانات تدريبية صغيرة؛ لا يمثل اختبار حمل إنتاجي.\n',encoding='utf-8')
        reflection=folder/'REFLECTION.md'
        text=reflection.read_text(encoding='utf-8')
        observed='```json\n'+json.dumps(day['metrics']['metrics'],ensure_ascii=False,indent=2)+'\n```\n\nالمصدر: '+', '.join(STAGES[s][0] for s in reports)+'.'
        text=re.sub(r'(## Evidence from my run\n\n).*?(\n## )',lambda m:m.group(1)+observed+'\n'+m.group(2),text,flags=re.S)
        reflection.write_text(text,encoding='utf-8')
        if number==1:
            p=folder/'LAB01_NOTES.md'
            with p.open('a',encoding='utf-8') as f:f.write('\n## مخاطر الجودة\n\nتكرار التسليمات ملاحظ في 144 استلامًا مقابل 72 رحلة، وتباين كتابة المدن يحتاج توحيدًا في الفضة. نراقب أيضًا مخاطر المراجع إلى سائق غير موجود والأجرة غير الموجبة؛ هذان خطران نفحصهما، ولا ندعي وجودهما في جدول البرونز النظيف.\n')
            cost=json.loads((work/'reports/cost_model_result.json').read_text())
            shutil.copy2(work/'reports/cost_model_result.json',small/'cost_model_result.json')
            with (source/'student/BENCHMARKS.md').open('a',encoding='utf-8') as f:f.write('\n## افتراضات التكلفة والمثال المضاد\n\nكل القيم TU تعليمية وليست ريالًا أو أسعار مزود. يشمل الحساب زمن البدء والتخزين والمصاريف الإضافية؛ عند اقتراب العمل من اليوم الكامل قد يصبح التشغيل المجدول أعلى تكلفة. الحالات والافتراضات المحسوبة:\n\n```json\n'+json.dumps(cost,ensure_ascii=False,indent=2)+'\n```\n')
        if number==2:
            dbt=list((source/'outputs').glob('*/reports/dbt_attempt.json'))
            assert len(dbt)==1
            report=json.loads(dbt[0].read_text());assert report['status']=='PASSED_DBT_NATIVE'
            shutil.copy2(dbt[0],small/'dbt_attempt.json')
            for p in dbt[0].parent.glob('dbt_*_business_rows.json'):shutil.copy2(p,small/p.name)
        if number==4:
            quality=reports['lab06_quality']
            policy=work/quality['reports']/'mixed_policy.json'
            data=json.loads(policy.read_text());assert data['rejected_rows']==7
            shutil.copy2(policy,small/'mixed_policy.json')
            example=data['quarantine'][0]
            with (folder/'LAB06_NOTES.md').open('a',encoding='utf-8') as f:f.write('\n## مثال رفض مرصود ومراقبته\n\nقواعد العمل تشمل إيجابية الأجرة ووجود السائق وسلامة التوقيت. مثال فعلي من سجل العزل:\n\n```json\n'+json.dumps(example,ensure_ascii=False,indent=2)+'\n```\n\nإشارة المراقبة: عدد المرفوضات ونسبتها 7/82، مع عدّ أسباب الرفض. يُمنع نشر المرشح الفاشل؛ يُفحص مرشح جديد قبل الموافقة.\n')
            stream=reports['lab05_streaming']
            with (folder/'LAB05_NOTES.md').open('a',encoding='utf-8') as f:f.write('\n## مراحل الحدث والنقل\n\nالاستلامات المرصودة 216، 216، 218، 219؛ الأحداث المميزة 216، 216، 216، 217. الاستئناف يستخدم هوية الاستعلام وcheckpoint نفسه مع معرف تنفيذ جديد؛ إعادة الرسائل لها offsets مختلفة دون أحداث أعمال جديدة. يحفظ الحدث المتأخر المحتوى والتوقيت الأصليين.\n')
        if number==5:
            serving=reports['lab08_serving']
            for name,facts in serving['exports'].items():
                original=work/facts['path']
                assert hashlib.sha256(original.read_bytes()).hexdigest()==facts['sha256']
                shutil.copy2(original,small/original.name)
        student=source/'student'
        carried={p.relative_to(source).as_posix():p.read_text(encoding='utf-8') for p in student.rglob('*.md') if 'results' not in p.relative_to(student).parts}
        saved=save_day(source,number)
        archive=Path(saved['handoff']);inspect_handoff(archive,expected_day=number)
        dest=out/f'handoffs/{label}_handoff.zip';shutil.copy2(archive,dest)
        day['engine_handoff_sha256']=day['handoff_sha256']
        day['handoff_sha256']=hashlib.sha256(dest.read_bytes()).hexdigest()
        nb=out/f'publish/{label}/STUDENT.ipynb'
        target=review/f'{label}/STUDENT.ipynb';target.parent.mkdir(parents=True);shutil.copy2(nb,target)
    for relative,text in carried.items():
        path=review/relative;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text,encoding='utf-8')
    project='''# مشروع مسار | زايد عبد الرحمن الدوسري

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

الحوسبة في جلسة Google Colab CPU باستخدام Spark، والتخزين النشط Delta محلي داخل الجلسة. تتولى Delta المعاملات والتاريخ، ويعمل dbt على التحويلات والاختبارات، وتفصل Kafka نقل الأحداث عن هوية الحدث. نسخ الاستكمال محفوظة في جلسة كولاب والحزمة المحلية بعد توقف الكتابة؛ تحفظ GitHub الدفاتر المنفذة والتقارير الصغيرة. لا تُرفع أرشيفات إلى Drive تلقائيًا.

مقارنة البدائل: CSV وحده بسيط لكنه يحتاج إدارة مخصصة للمعاملات والتكرار. مستودع تقليدي مناسب للتقارير لكنه يضيف خدمة منفصلة لحفظ مصادر خام وميزات متنوعة. اختير Mini-Lakehouse لهذا التمرين لربط أثر المصدر وتصحيحات Delta بالتقارير والميزات. [قرارات التصميم](DECISIONS.md) · [افتراضات التكلفة والقياس الفعلي](BENCHMARKS.md).

## التشغيل والنتائج

'''+identity+'\n\n'
    project+='| اليوم | اللابات | النتيجة المرصودة | الأدلة |\n|---|---|---|---|\n'
    descriptions={1:'144 استلامًا، 72 رحلة، 6 سائقين، 216 حدثًا',2:'75 رحلة و1875.60 ريال؛ dbt: 72،72،75،75',3:'75 رحلة و1880.60 ريال؛ الأجرة المصححة 23.00',4:'219 استلامًا و217 حدثًا؛ عزل 7 وإجازة مرشح جديد 75',5:'8 منتجات؛ 75 رحلة و1880.60 ريال و217 حدثًا؛ 3 ميزات و3 تسميات NULL'}
    for d,labs in labdays.items():project+=f'| [اليوم {d}](../day{d:02}/STUDENT.ipynb) | {", ".join(str(x) for x in labs)} | {descriptions[d]} | '+ '، '.join(evidence_links[d])+' |\n'
    project+='\nابدأ بمشغّل الأيام `RUN_ALL_DAYS.ipynb` أو دفاتر الأيام الخمسة بالترتيب. الإصدارات المثبتة في [runtime-target.json](../runtime-target.json). يتم استكمال كل يوم من أرشيف اليوم السابق المتحقق؛ لا تُعاد مرحلة قديمة على بيانات عدلتها مرحلة لاحقة.\n\n## الإجابات اليومية\n\n'+ ' · '.join(f'[اليوم {d}](day{d:02}/REFLECTION.md)' for d in range(1,6))
    project+='\n\n## الحوكمة والحدود\n\n[الغرض والملكية والتسلسل والوصول والاحتفاظ](GOVERNANCE.md). البيانات اصطناعية. نُفّذت بوابة الجودة والعزل والمصالحة واختبارات المعاملات؛ سياسات صلاحيات المستخدمين والاحتفاظ قرارات تصميم لم تُختبر كخدمة منشورة. لا تتضمن التجربة اختبار حمل إنتاجي أو تدريب نموذج أو دقة تنبؤ أو اتصال Power BI. فشل الكتابة والمرشح الملوث والمرشح غير السليم حالات اختبار مقصودة وحُفظ دليل منعها.\n\n## النسخة النهائية\n\nالمستودع: https://github.com/ZAIDSSA/masar-ai-data-engineering-ksu\n\nالفرع: `main`. سجل التشغيل [execution_summary.json](execution_summary.json) يحدد نسخة كود المحركات. معرّف حفظ التسليم النهائي يرفق في رسالة التسليم المنفصلة بعد نشر الملفات. [مطابقة المتطلبات](REQUIREMENTS.md).\n'
    (review/'student/PROJECT_README.md').write_text(project,encoding='utf-8')
    requirements='''# مطابقة متطلبات مشروع مسار

| المتطلب | التنفيذ والدليل |
|---|---|
| المشروع المتكامل وذكر البرنامج والمشارك وأكاديمية سدايا | PROJECT_README.md وREADME.md |
| خمسة دفاتر منفذة وثمانية لابات | day01 إلى day05؛ execution_summary.json |
| المعمارية والمشكلة ومقارنة التكلفة | PROJECT_README.md وDECISIONS.md وBENCHMARKS.md |
| Bronze وSilver وdbt | evidence/day01 وevidence/day02 |
| معاملات وتصحيح Delta ورفض الكتابة والتعافي | evidence/day03 |
| Kafka وcheckpoint والأحداث المتأخرة | evidence/day04/day04_stream_latest.json |
| الجودة والعزل وإعادة التحقق والحوكمة | evidence/day04 وGOVERNANCE.md |
| ثمانية منتجات Gold/BI/AI مع المصالحة | evidence/day05؛ ثمانية CSV |
| خمس إجابات قائمة على المخرجات وملاحظات ثمانية لابات | student/dayNN/REFLECTION.md وLABxx_NOTES.md |
| استكمال موثق لكل يوم | خمسة handoff ZIP متحقق منها بالتجزئات |
| الحفظ والتعريف بالنسخة النهائية | رابط المستودع والفرع ومعرّف آخر commit في رسالة التسليم |

الحضور والتقييم الرسمي يثبتهما منظم الدورة. نجاح الفحوص لا يمنح درجة أو شهادة ولا يرسل التسليم للمدرب تلقائيًا. تعليمات الحضور والحصول على 70/100 كما في سياسة الدورة تُراجع مع المنظم.
'''
    (review/'student/REQUIREMENTS.md').write_text(requirements,encoding='utf-8')
    # Refresh the final cumulative archive with the same reviewed documentation.
    final_source=out/'work/day05'
    for p in (review/'student').rglob('*.md'):
        dest=final_source/'student'/p.relative_to(review/'student')
        dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
    saved=save_day(final_source,5)
    final_archive=out/'handoffs/day05_handoff.zip'
    shutil.copy2(saved['handoff'],final_archive)
    inspect_handoff(final_archive,expected_day=5)
    summary['days'][-1]['handoff_sha256']=hashlib.sha256(final_archive.read_bytes()).hexdigest()
    summary['packaging']={'completed_at_utc':stamp,'notes_enriched_from_actual_reports':True,'engine_outputs_recomputed':False,'handoff_hashes_updated_after_documentation':True}
    (review/'student/execution_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    (out/'execution_summary_reviewed.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    for name,folders in [('Masar_Project_Review.zip',[review]),('Masar_Project_Complete.zip',[review,out/'handoffs'])]:
        target=root/'outputs'/name
        with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as archive:
            for folder in folders:
                for p in sorted(folder.rglob('*')):
                    if p.is_file():archive.write(p,p.relative_to(folder if folder==review else out).as_posix())
        print(name,target.stat().st_size,flush=True)
    print('REQUIREMENTS PACKAGED: 5 days; 8 labs; 76 native checks.',flush=True)

if __name__=='__main__':complete(sys.argv[1])

