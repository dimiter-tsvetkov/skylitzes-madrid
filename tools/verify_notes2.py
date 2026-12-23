import json,sys,re
from flowplain import plain
TYPES={'термин','шев','надпис','пропуск','несъгласуваност','спорен избор','вмъкване'}
REF=re.compile(r'предишн(а|ата|ите) партид|по-горе|по-долу|вж\. (и )?бележк|както в |както на л|както е при|вече е казано|споменат[оа] (по-)?горе|същото като|аналогично|\bв (тази|същата) партида',re.I)
E=json.load(open(sys.argv[1],encoding='utf-8'))['entries']
bad=0; warn=0; cov={}; seen=set(); P={}
for n,e in enumerate(E):
    f=e['file']
    if f not in P:
        d=json.load(open(f'flow_{f}.json',encoding='utf-8')); P[f]=([plain(x) for x in d['paragraphs']],len(d['decisions']))
    pl,nd=P[f]
    if e.get('type') not in TYPES: print('ВИД?',n,e.get('type')); bad+=1
    if not e.get('text','').strip(): print('ПРАЗЕН ТЕКСТ',n); bad+=1
    for i in e.get('src',[]):
        if not 0<=i<nd: print('ПЛОХ src',n,i); bad+=1
        cov.setdefault(f,set()).add(i)
    p,s=e.get('p'),e.get('s')
    if (p is None)!=(s is None): print('p/s несъответствие',n); bad+=1
    elif p is not None:
        if not(0<=p<len(pl)): print('ПЛОХ АБЗАЦ',n,p); bad+=1
        elif pl[p].count(s)==0: print('НЕ СЕ НАМИРА',n,f,'P%d'%p,repr(s)); bad+=1
        else:
            if (f,p,s) in seen: print('ДУБЛИРАНО МЯСТО',n,f,p,repr(s)); warn+=1
            seen.add((f,p,s))
    if REF.search(e.get('text','')): print('ПРЕПРАТКА КЪМ ДРУГА БЕЛЕЖКА?',n,f,e['text'][:110]); warn+=1
    if len(e.get('text',''))>700: print('ДЪЛЪГ ТЕКСТ',n,len(e['text'])); warn+=1
for f,(pl,nd) in P.items():
    miss=[i for i in range(nd) if i not in cov.get(f,set())]
    if miss: print('НЕПОКРИТИ оригинални бележки',f,miss); bad+=len(miss)
print('нови бележки:',len(E),'без място:',sum(1 for e in E if e.get('p') is None),'проблеми:',bad,'предупреждения:',warn)
