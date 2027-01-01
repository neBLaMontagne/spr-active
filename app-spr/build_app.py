# Genere index.html (appli SPR Active, un seul fichier) a partir de data.json, frames.json, logo.json
import json,re,html
ICI="C:/local/business/ESSAN_SPR/maquette"
DATA=json.load(open("data.json",encoding="utf-8")); FR=json.load(open("frames.json"))
for p in DATA:
    if p["id"]=="h": p["nom"]="100 % active"
LG=json.load(open(ICI+"/logo.json",encoding="utf-8"))
SLUG={"Barre EZ au front, banc incliné":"skull-crusher","Crunch au sol":"crunch","Crunch banc décliné":"decline-sit-up","Curl marteau haltères":"hammer-curl",
"Curl pupitre EZ":"preacher-curl","Curl spider barre EZ":"spider-curl","Dips":"dip","Dips buste en avant":"chest-dip","Développé couché haltères":"dumbbell-bench-press",
"Développé haltères assis":"seated-dumbbell-press","Développé incliné barre":"incline-bench-press","Développé incliné, Smith ou haltères":"incline-dumbbell-press",
"Développé militaire Smith":"overhead-press","Extension triceps poulie, barre":"tricep-pushdown","Fentes haltères (par jambe)":"forward-lunge","Fentes marchées (par jambe)":"walking-lunge",
"Gainage":"plank","Gainage latéral (par côté)":"side-plank","Leg curl":"lying-leg-curl","Leg extension":"leg-extension","Mollets assis machine":"seated-calf-raise",
"Mollets debout machine":"standing-calf-raise","Mollets une jambe, sur marche":"single-leg-calf-raise","Montées sur banc (par jambe)":"step-up","Oiseau banc incliné":"bent-over-rear-delt-raise",
"Oiseau machine":"reverse-pec-deck","Pompes classiques":"push-up","Pompes larges":"wide-push-up","Pompes piquées":"pike-push-up","Pompes serrées":"diamond-push-up",
"Presse à cuisses":"leg-press","Relevés de genoux suspendu":"hanging-knee-raise","Rowing australien":"inverted-row","Rowing barre":"barbell-row","Squat":"bodyweight-squat",
"Squat barre ou Smith":"smith-machine-squat","Squat bulgare (par jambe)":"bulgarian-split-squat","Tirage horizontal poulie":"seated-row","Tirage vertical large":"wide-grip-lat-pulldown",
"Tirage vertical un bras (par bras)":"lat-pulldown","Tractions":"assisted-pull-up","Tractions pronation":"pull-up","Tractions supination":"chin-up","Triceps poulie corde":"rope-tricep-pushdown",
"Élévation latérale":"lateral-raise","Élévation latérale haltères":"lateral-raise",
"Hip thrust (barre ou machine)":"hip-thrust","Presse à cuisses, pieds hauts":"leg-press","Squat à la Smith, pieds devant":"smith-machine-squat","Kickback fessiers à la poulie (par jambe)":"cable-kickback","Mollets debout machine":"standing-calf-raise",
"Tirage vertical":"lat-pulldown","Rowing inversé (barre basse)":"inverted-row","Développé épaules haltères":"seated-dumbbell-press","Extension triceps au-dessus de la tête":"overhead-tricep-extension",
"Soulevé de terre roumain":"none","Presse inclinée, pieds bas":"leg-press","Abduction de hanche à la machine":"none","Cardio : tapis incliné":"treadmill-incline-walk","Cardio : escalier":"stair-climber","Cardio : rameur":"rowing",
"Tractions assistées":"assisted-pull-up","Leg curl assis":"seated-leg-curl","Tirage vertical prise large":"wide-grip-lat-pulldown","Rowing buste penché haltères":"barbell-row","Oiseau buste penché":"bent-over-rear-delt-raise","Curl pupitre haltère":"preacher-curl",
"Élévations latérales légères":"lateral-raise"}
used={e["n"] for p in DATA for s in p["S"] for e in s["ex"]}
assert used<=set(SLUG),used-set(SLUG)
for p in DATA:
    for s in p["S"]:
        for e in s["ex"]: e["d"]=SLUG[e["n"]]; e["xd"]=[SLUG.get(x) for x in e["x"]]
slugs=sorted({SLUG[n] for n in used}-{"none","cardio"}); assert set(slugs)<=set(FR),set(slugs)-set(FR)
rnd=lambda d:re.sub(r'(\d+\.\d)\d+',r'\1',d)
sprite="".join(f'<symbol id="f-{s}-{i+1}" viewBox="0 0 512 512"><path d="{rnd(FR[s][i])}" fill-rule="evenodd"/></symbol>' for s in slugs for i in range(3))
# jump-lunge : compose a partir de forward-lunge (fente, saut, fente miroir = jambe opposee)
_p=lambda i:rnd(FR["forward-lunge"][i])
sprite+=(f'<symbol id="f-jump-lunge-1" viewBox="0 0 512 512"><path d="{_p(0)}" fill-rule="evenodd"/></symbol>'
 f'<symbol id="f-jump-lunge-2" viewBox="0 0 512 512"><path transform="translate(0 -28)" d="{_p(2)}" fill-rule="evenodd"/></symbol>'
 f'<symbol id="f-jump-lunge-3" viewBox="0 0 512 512"><path transform="translate(512 0) scale(-1 1)" d="{_p(0)}" fill-rule="evenodd"/></symbol>')
# logo (version fond sombre)
def sym(id):
    o=""
    for p in LG:
        x,y,w,h=p["b"]; spr=440<x<600 and 280<y<290
        c="#A8183A" if (y>380 and p["r"]) else "#FFFFFF" if y>280 and (spr or y>380) else "#EAD8DA" if (y>260 or not p["r"]) else "#BE4857"
        o+=f'<path fill="{c}" d="{p["d"]}"/>'
    return f'<symbol id="{id}" viewBox="10 20 744 452">{o}</symbol>'
# logo D de l'en-tête : lockup d'origine sans illustration, A et E rouges (le symbole "logo" reste utilisé pour les icônes de l'app installée)
def sym_d(id):
    o=""
    for i in (19,20,21,26,27,28,29,30,31):
        t=' transform="translate(0 18)"' if i in (19,20,21) else ""
        f_=' style="fill:var(--acc,#D2284A)"' if i in (26,31) else ' fill="#FFFFFF"'
        o+=f'<path{f_}{t} d="{LG[i]["d"]}"/>'
    return f'<symbol id="{id}" viewBox="176 296 420 176">{o}</symbol>'
SYM=f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{sym("logo")}{sym_d("logo-d")}{sprite}</svg>'
T=open("template.html",encoding="utf-8").read()
import os
DICT=json.load(open("dict.json",encoding="utf-8")) if os.path.exists("dict.json") else {}
if os.path.exists("dict_extra.json"):
    for k,v in json.load(open("dict_extra.json",encoding="utf-8")).items(): DICT.setdefault("en",{})[k]=v
out=T.replace("/*ACT_URL*/''",json.dumps(os.environ.get("SPR_ACT_URL","")).replace(chr(34),"'")).replace("/*SYMBOLS*/",SYM).replace("/*DATA*/","const DATA="+json.dumps(DATA,ensure_ascii=False,separators=(",",":"))+";\nconst DICT="+json.dumps(DICT,ensure_ascii=False,separators=(",",":"))+";")
open("index.html","w",encoding="utf-8").write(out); print(len(out)//1024,"Ko")
