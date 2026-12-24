import sys,json,re
nn=sys.argv[1]
def pages(t):
    p=re.split(r'\[PDF (\d+)\]',t); return {p[i]:p[i+1] for i in range(1,len(p),2)}
g=pages(open(f'gr_{nn}.txt',encoding='utf-8').read()); b=pages(open(f'bg_{nn}.md',encoding='utf-8').read())
a=json.load(open(f'al_{nn}.json',encoding='utf-8')); ok=True
ws=lambda s:re.sub(r'\s+',' ',s).strip()
for k in g:
    nb=len([x for x in re.split(r'\n\s*\n',b[k]) if x.strip()]); seg=a.get(k)
    if seg is None: print(k,'липсва'); ok=False; continue
    if len(seg)!=nb: print(k,'брой сегменти',len(seg),'а абзаците са',nb); ok=False
    if ws(' '.join(seg))!=ws(g[k]):
        x,y=ws(' '.join(seg)),ws(g[k]); i=next((i for i in range(min(len(x),len(y))) if x[i]!=y[i]),min(len(x),len(y)))
        print(k,'текстът се различава при знак',i,'| твой:',x[max(0,i-30):i+30],'| вход:',y[max(0,i-30):i+30]); ok=False
print('OK' if ok else 'ГРЕШКИ')
