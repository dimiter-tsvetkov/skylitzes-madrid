import re, unicodedata, difflib, importlib.util, sys
def norm(w):
    w=unicodedata.normalize("NFD",w.lower()); w="".join(c for c in w if unicodedata.category(c)!="Mn")
    return w.replace("ς","σ")
def toks(s): return re.findall(r"[Ͱ-Ͽἀ-῿]+",s)
notes,files=sys.argv[1],sys.argv[2:]
raw={}
for m in re.finditer(r"## (\d+)[^\n]*\n(.*?)(?=\n## |\Z)",open(notes,encoding="utf-8").read(),re.S):
    raw.setdefault(int(m.group(1)),[]).extend(norm(t) for t in toks(m.group(2)))
for f in files:
    s=importlib.util.spec_from_file_location("d",f);d=importlib.util.module_from_spec(s);s.loader.exec_module(d)
    for p in [v for k,v in vars(d).items() if k.startswith("PAGES_")][0]:
        R=set(raw.get(p["n"],[]))|set(raw.get(p["n"]-1,[])[-40:])|set(raw.get(p["n"]+1,[])[:40])
        for i,(c,gr,bg,note) in enumerate(p["frags"]):
            bad=[t for t in toks(gr) if len(norm(t))>2 and norm(t) not in R and max((difflib.SequenceMatcher(None,norm(t),r).ratio() for r in R),default=0)<0.72]
            if bad: print(p["n"],i,c,bad)
        print(p["n"],"frags",len(p["frags"]))
