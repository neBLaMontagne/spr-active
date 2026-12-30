# Extrait PROG et TECH de build_complet.py (source des PDF) vers data.json
import sys,json,re
ICI="C:/local/business/ESSAN_SPR/maquette"; sys.argv=["x","."]
src=open(ICI+"/build_complet.py",encoding="utf-8").read()
D={"__file__":ICI+"/build_complet.py","__name__":"x"}
exec(src[:src.index("pages=[]; nums={}")],D)
CUE={n:c for _,_,l in D["TECH"] for n,c in l}; CUE["Élévation latérale haltères"]=CUE["Élévation latérale"]
def num(s): return float(s.replace(",","."))
out=[]
for p in D["PROG"]:
    seances=[]
    for i,(t,k,ex) in enumerate(p["S"]):
        E=[]
        for e in ex:
            nom,s,a,b,rep,mus,wk=e[:7]; extra=list(e[7:])
            E.append(dict(n=nom,s=s,a=a,b=b,rest=rep,m=mus,wk=wk,x=extra,cue=CUE.get(nom,"")))
        seances.append(dict(t=p["titres"][i],jour=p["jours"][i],k=k,ex=E))
    out.append(dict(id=p["id"],nom=p["nom"],k=p["k"],S=seances))
json.dump(out,open("data.json","w",encoding="utf-8"),ensure_ascii=False)
for p in out:
    print(p["id"],p["nom"],[ (s["t"],s["k"],len(s["ex"])) for s in p["S"]])
print(json.dumps(out[2]["S"][0]["ex"][0],ensure_ascii=False))
print(json.dumps(out[0]["S"][0]["ex"][0],ensure_ascii=False))
