import json, re, sys, difflib
inp=json.load(open(sys.argv[1])); out=json.load(open(sys.argv[2]))
ps=out['paragraphs']
tok=re.compile(r"[A-Za-zА-Яа-яЁёѣ0-9\-]+")
# parse output into (word, state, inserted, page)
words=[]; state=None; ins=False; page=None; errs=[]; markers=[]
for pi,p in enumerate(ps):
    for m in re.finditer(r"@@(\d+)@@|</?([vlu])>|([^<@]+)", p):
        if m.group(1): page=int(m.group(1)); markers.append(page)
        elif m.group(2):
            tag=m.group(0)
            if tag=='<v>':
                if ins: errs.append(f'вложено <v> в абзац {pi}')
                ins=True
            elif tag=='</v>':
                if not ins: errs.append(f'излишно </v> в абзац {pi}')
                ins=False
            elif tag in('<l>','<u>'):
                if state: errs.append(f'вложен {tag} в абзац {pi}')
                state=tag[1]
            else:
                if state!=tag[2]: errs.append(f'несъответстващ {tag} в абзац {pi}')
                state=None
        elif m.group(3):
            for w in tok.findall(m.group(3)):
                words.append((w.lower(),state,ins,page))
    if ins: errs.append(f'незатворен <v> в абзац {pi}'); ins=False
    if state: errs.append(f'незатворен таг в абзац {pi}'); state=None
if markers!=[p['n'] for p in inp]: errs.append(f'маркери: {markers}')
def sim(a,b):
    if a==b: return True
    k=min(len(a),len(b),5)
    if k>=4 and a[:k]==b[:k]: return True
    return len(a)>=4 and len(b)>=4 and difflib.SequenceMatcher(None,a,b).ratio()>=0.78
src=[]
for p in inp:
    for fi,f in enumerate(p['frags']):
        for w in tok.findall(f['bg']):
            src.append((w.lower(),f['cert'],p['n'],fi))
noins=[w for w in words if not w[2]]
used=[False]*len(noins)
miss=[]
for sw,c,n,fi in src:
    if len(sw)<=3: continue
    ok=False
    for i,(w,st,ins,pg) in enumerate(noins):
        if sim(sw,w): ok=True; used[i]=True
    if not ok: miss.append((sw,n,fi))
extra=[(noins[i][0],noins[i][3]) for i in range(len(noins)) if not used[i] and len(noins[i][0])>3]
srcw=[s[0] for s in src]
extra=[e for e in extra if not any(sim(e[0],s) for s in srcw)]
print('грешки в таговете:',errs or 'няма')
print('изходни думи (>3 букви) без съответствие в изхода:',len(miss)); print(miss[:60])
print('думи в изхода (>3 букви) без съответствие в изходния превод и извън <v>:',len(extra)); print(extra[:60])
nv=sum(1 for w in words if w[2]); print('вмъкнати думи:',nv,'от',len(words))
# certainty check
bad=[]
for sw,c,n,fi in src:
    if len(sw)<5: continue
    for w,st,ins,pg in noins:
        if sim(sw,w):
            exp={'sure':None,'likely':'l','unsure':'u'}[c]
            if st==exp: break
    else: continue
    # found at least one with right state
# simpler: per certainty class, fraction of matched words with state
from collections import Counter
cnt=Counter()
for sw,c,n,fi in src:
    if len(sw)<5: continue
    sts=[st for w,st,ins,pg in noins if sim(sw,w)]
    if not sts: continue
    exp={'sure':None,'likely':'l','unsure':'u'}[c]
    cnt[(c,exp in sts)]+=1
print('сигурност (съвпадение на състоянието):',dict(cnt))
