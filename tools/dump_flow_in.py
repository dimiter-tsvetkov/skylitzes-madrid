import importlib.util, json, sys
S=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); files=sys.argv[4:-1]; out=sys.argv[-1]
P=[]
for f in files:
    sp=importlib.util.spec_from_file_location("m"+str(len(P)), S+"/"+f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    P+= [v for k,v in vars(m).items() if k.startswith("PAGES")][0]
P=[p for p in P if a<=p['n']<=b]
data=[]
for p in P:
    data.append({'n':p['n'],'title':p['title'],'cover':p['cover'],
      'frags':[{'cert':c,'greek':g,'bg':bg,'note':n} for c,g,bg,n in p['frags']],
      'notes':[{'h':h,'t':t} for h,t in p['notes']]})
json.dump(data,open(out,'w'),ensure_ascii=False,indent=1)
print(len(data),[d['n'] for d in data],sum(len(d['frags']) for d in data))
