"""Execute five actual course notebooks in fresh kernels on this Colab host."""
from pathlib import Path
from datetime import datetime, timezone
import json, os, platform, shutil, subprocess, sys, time, traceback, zipfile, hashlib
import nbformat
from nbclient import NotebookClient

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from masar.colab import inspect_handoff, restore_handoff
from masar.native_contracts import read_stage_report
from masar.workspace import completed_bronze_workspace, DATASET_MANIFEST_SHA256
from masar.kafka_local import stop_kafka

STAGES={1:['lab01_bronze','lab02_scan'],2:['lab03a_staging','lab03b_silver'],3:['lab04a_transactions','lab04b_maintenance'],4:['lab05_streaming','lab06_quality'],5:['lab07_gold_recovery','lab08_serving']}
IGNORE=shutil.ignore_patterns('.git','.venv','node_modules','dist','outputs','evidence','student','__pycache__','.pytest_cache','site','.runtime','.openai','target','logs','dbt_packages')
OUT=ROOT/'outputs/zaid_all_days'
PUBLISH=OUT/'publish'
STATE=OUT/'execution_summary.json'

def write_json(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,default=str)+'\n',encoding='utf-8')

def unzip_checked(archive,dest):
    with zipfile.ZipFile(archive) as z:
        for member in z.infolist():
            path=(dest/member.filename).resolve()
            if not path.is_relative_to(dest.resolve()) or '\\' in member.filename:
                raise ValueError('Unsafe archive member')
        z.extractall(dest)

def copy_project(destination):
    """Start a new run with code, without importing published run evidence."""
    shutil.copytree(ROOT,destination,ignore=IGNORE)
    helpers=destination/'student'
    helpers.mkdir()
    for path in (ROOT/'student').glob('*.py'):
        shutil.copy2(path,helpers/path.name)

def main():
    if not os.environ.get('COLAB_RELEASE_TAG'):
        raise RuntimeError('This runner is intended to run on the actual Google Colab host.')
    assert sys.version_info[:2]==(3,12),'Select Python 3.12 in Colab before running.'
    OUT.mkdir(parents=True,exist_ok=True)
    if STATE.exists(): raise FileExistsError('Preserve the previous attempt; use a new checkout for another full run.')
    kernel_dir=OUT/'jupyter/kernels/masar-zaid'
    write_json(kernel_dir/'kernel.json',{'argv':[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],'display_name':'Masar Zaid Python 3.12','language':'python'})
    os.environ['JUPYTER_PATH']=str(OUT/'jupyter')+os.pathsep+os.environ.get('JUPYTER_PATH','')
    os.environ['MASAR_NONINTERACTIVE']='1'
    revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    summary={'participant_name':'زايد عبد الرحمن الدوسري','repository_url':'https://github.com/ZAIDSSA/masar-ai-data-engineering-ksu','source_revision':revision,'host':'Google Colab hosted runtime','colab_host_tested':True,'python':platform.python_version(),'started_at_utc':datetime.now(timezone.utc).isoformat(),'dataset_manifest_sha256':DATASET_MANIFEST_SHA256,'status':'RUNNING','days':[],'assistance':'Outputs produced by actual engines.'}
    previous=None; source=None
    try:
        for day,stages in STAGES.items():
            print(f'START DAY {day}: real notebook and engines',flush=True)
            started=time.monotonic()
            source=OUT/f'work/day{day:02}'
            copy_project(source)
            if previous:
                # Only this run's verified handoff supplies earlier notes and evidence.
                restored=restore_handoff(source,previous,expected_day=day-1)
            else: restored=None
            notebook=nbformat.read(source/f'day{day:02}/STUDENT.ipynb',as_version=4)
            for cell in notebook.cells:
                if cell.cell_type=='code': cell.outputs=[];cell.execution_count=None
            nbpath=PUBLISH/f'day{day:02}/STUDENT.ipynb';nbpath.parent.mkdir(parents=True,exist_ok=True)
            try:
                def cell_finished(cell,cell_index,execute_reply):
                    if cell.cell_type=='code' and cell.source.strip():
                        print(f'CELL DAY {day}: completed notebook cell {cell_index + 1}',flush=True)
                NotebookClient(notebook,timeout=1800,kernel_name='masar-zaid',resources={'metadata':{'path':str(source)}},allow_errors=False,on_cell_executed=cell_finished).execute()
            finally: nbformat.write(notebook,nbpath)
            cells=[c for c in notebook.cells if c.cell_type=='code' and c.source.strip()]
            assert all(c.execution_count is not None for c in cells),'Unexecuted code cell'
            assert not any(o.output_type=='error' for c in cells for o in c.outputs),'Notebook has an error'
            work=completed_bronze_workspace(source)
            reports={s:read_stage_report(work,s) for s in stages}
            metrics=json.loads((source/f'outputs/day{day:02}_metrics.json').read_text())
            expected=json.loads((ROOT/f'expected/day{day:02}.json').read_text())
            assert metrics==expected,f'Day {day}: observed business metrics do not satisfy the contract'
            archive=source/f'outputs/day{day:02}_handoff.zip'
            manifest=inspect_handoff(archive,expected_day=day)
            destination=OUT/f'handoffs/day{day:02}_handoff.zip';destination.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(archive,destination);previous=destination
            unzip_checked(source/f'outputs/day{day:02}_github.zip',PUBLISH)
            result={'day':day,'status':'PASSED','code_cells_executed':len(cells),'checks':{s:r['checks'] for s,r in reports.items()},'metrics':metrics,'restored_previous_day':restored,'handoff_files':len(manifest['files']),'handoff_sha256':hashlib.sha256(destination.read_bytes()).hexdigest(),'elapsed_seconds':round(time.monotonic()-started,2)}
            summary['days'].append(result)
            write_json(STATE,summary)
            print(f'PASSED DAY {day}: {result["elapsed_seconds"]} seconds; {sum(len(r["checks"]) for r in reports.values())} checks',flush=True)
            if day==2:
                dbt_paths=list((source/'outputs').glob('*/reports/dbt_attempt.json'))
                assert len(dbt_paths)==1
                dbt=json.loads(dbt_paths[0].read_text())
                assert dbt['status']=='PASSED_DBT_NATIVE' and dbt['dbt_executed'] is True
                summary['dbt_phases']=[{'phase':p['phase'],'rows':p['rows'],'total_fare_sar':p['total_fare_sar']} for p in dbt['phases']]
            if day==4: stop_kafka(source)
        summary.update(status='PASSED',completed_at_utc=datetime.now(timezone.utc).isoformat(),days_completed=5,labs_completed=8,all_code_cells_executed=True)
    except Exception as exc:
        summary.update(status='FAILED',error_type=type(exc).__name__,error=str(exc),traceback=traceback.format_exc())
        print('FAILED: '+type(exc).__name__+': '+str(exc),flush=True)
        raise
    finally:
        if source and source.name=='day04':
            try:stop_kafka(source)
            except Exception:pass
        write_json(STATE,summary)
        write_json(PUBLISH/'student/execution_summary.json',summary)
        archive=ROOT/'outputs/Masar_Zaid_All_Days.zip'
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
            for folder in (PUBLISH,OUT/'handoffs'):
                if folder.exists():
                    for p in sorted(folder.rglob('*')):
                        if p.is_file():z.write(p,p.relative_to(OUT).as_posix())
            z.write(STATE,'execution_summary.json')
        print('RESULT_ARCHIVE: '+str(archive),flush=True)
    print('ALL FIVE DAYS PASSED',flush=True)

if __name__=='__main__': main()

