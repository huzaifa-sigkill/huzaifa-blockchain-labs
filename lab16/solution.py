#!/usr/bin/env python3
"""Week 16: test nearby Week 15 project and create a machine-readable QA report."""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--project',type=Path)
p.add_argument('--report',type=Path,default=Path('week16_quality_report.json'))
a=p.parse_args()
project=a.project
if project is None:
    matches=sorted(Path(__file__).resolve().parent.parent.glob('Week_15_*/lab.py'))
    if not matches:raise SystemExit('Missing Week 15 lab.py; use --project /path/to/lab.py')
    project=matches[0]
checks=[]
for tag,command,expected in [
   ('built-in demo',[sys.executable,str(project),'demo'],'PASS:'),
   ('issuer decision',[sys.executable,str(project),'demo'],'ISSUED STATUS: ISSUED'),
   ('revocation',[sys.executable,str(project),'demo'],'REVOKED STATUS: REVOKED'),
   ('tamper detection',[sys.executable,str(project),'demo'],'AFTER TAMPERING: (False,')]:
    result=subprocess.run(command,text=True,capture_output=True,timeout=20)
    ok=result.returncode==0 and expected in result.stdout
    checks.append({'check':tag,'passed':ok,'evidence':expected})
    print(('PASS' if ok else 'FAIL')+': '+tag)
# New acceptance test: unknown synthetic certificate must not be found.
with tempfile.TemporaryDirectory(prefix='blockchain_week16_') as work:
    temp_file=Path(work)/'unknown_certificate_test.json'
    created=subprocess.run([sys.executable,str(project),'init','--file',str(temp_file)],text=True,capture_output=True,timeout=20)
    checked=subprocess.run([sys.executable,str(project),'verify','NO-SUCH-ID','--file',str(temp_file)],text=True,capture_output=True,timeout=20) if created.returncode==0 else None
    ok=(created.returncode==0 and checked is not None and checked.returncode==0 and 'NOT FOUND' in checked.stdout)
    checks.append({'check':'unknown certificate','passed':ok,'evidence':'NOT FOUND'})
    print(('PASS' if ok else 'FAIL')+': unknown certificate')
report={'project':str(project),'automated_checks':checks,
        'manual_review_required':['real identity verification','privacy','stakeholder requirements','design justification','accessibility']}
a.report.write_text(json.dumps(report,indent=2),encoding='utf-8')
print('REPORT:',a.report)
print('AUTOMATED PASS RATE:',sum(c['passed'] for c in checks),'/',len(checks))
if not all(c['passed'] for c in checks):raise SystemExit(1)
print('PASS: educational project checks passed; manual rubric review still required.')
