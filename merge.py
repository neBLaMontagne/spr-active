# Assemble tr/*.json -> dict.json, avec controle : cles completes, marqueurs {n} conserves
import json,re,os,sys
src=[k.replace("{{","{").replace("}}","}") for k in json.load(open("src_fr.json",encoding="utf-8"))]; D={}; bad=0
for l in ["en","zh","hi","es","ar","bn"]:
    f=f"tr/{l}.json"
    if not os.path.exists(f): print(l,"manquant"); continue
    t=json.load(open(f,encoding="utf-8"))
    t={k.replace('{{','{').replace('}}','}'):v.replace('{{','{').replace('}}','}') for k,v in t.items()}
    miss=[k for k in src if k not in t]; extra=[k for k in t if k not in src]
    ok={}
    for k in src:
        v=t.get(k)
        if not isinstance(v,str) or not v.strip(): continue
        a=sorted(re.findall(r'\{\d+\}',k)); b=sorted(re.findall(r'\{\d+\}',v))
        if a!=b: print(l,"marqueurs",repr(k)[:50],"->",repr(v)[:50]); bad+=1; continue
        ok[k]=v
    if l in('hi','bn'): ok['S{0}']='W{0}'
    if l=='ar': ok['S{0}']='{0}'
    D[l]=ok; print(l,len(ok),"/",len(src),"manquantes",len(miss),"en trop",len(extra))
json.dump(D,open("dict.json","w",encoding="utf-8"),ensure_ascii=False,separators=(",",":")); print("bad",bad)
