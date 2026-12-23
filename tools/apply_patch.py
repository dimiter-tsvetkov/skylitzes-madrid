# -*- coding: utf-8 -*-
"""apply_patch.py PATCH.json [--apply]
PATCH.json: [{"file":"notes_X.md"|"pages_data_X.py","old":"...","new":"..."}...]
Без --apply: прилага върху временни копия и пуска одита (проверка). С --apply: върху истинските файлове."""
import json,sys,os,shutil,subprocess,tempfile,re
pj=sys.argv[1]; real='--apply' in sys.argv
P=json.load(open(pj,encoding='utf-8'))
files=sorted(set(e['file'] for e in P))
for f in files: assert re.fullmatch(r'(notes|pages_data)_\d+_\d+\.(md|py)',f),f
txt={f:open(f,encoding='utf-8').read() for f in files}
bad=0
for i,e in enumerate(P):
    c=txt[e['file']].count(e['old'])
    if c!=1:
        print('ЗАПИС',i,'old се среща',c,'пъти (трябва 1):',e['old'][:80].replace('\n','\\n')); bad+=1; continue
    txt[e['file']]=txt[e['file']].replace(e['old'],e['new'])
if bad: print('НЕУСПЕХ:',bad,'записа'); sys.exit(1)
if real:
    for f in files: open(f,'w',encoding='utf-8').write(txt[f])
    print('приложени',len(P),'замени в',files)
else:
    d=tempfile.mkdtemp()
    names=set(files)
    # нужни са и двата файла за одита
    stem=re.search(r'_(\d+_\d+)\.',files[0]).group(1)
    for f in ('notes_%s.md'%stem,'pages_data_%s.py'%stem):
        open(os.path.join(d,f),'w',encoding='utf-8').write(txt.get(f) or open(f,encoding='utf-8').read())
    r=subprocess.run([sys.executable,os.path.abspath('audit_new.py'),os.path.join(d,'notes_%s.md'%stem),os.path.join(d,'pages_data_%s.py'%stem)],capture_output=True,text=True)
    print(r.stdout[-1500:],r.stderr[-800:]); print('ПРОВЕРКА OK (нищо не е записано)' if r.returncode==0 else 'ОДИТЪТ НЕ МИНАВА')
    shutil.rmtree(d)
