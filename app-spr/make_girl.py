import json
DATA=json.load(open("data.json",encoding="utf-8"))
DATA=[p for p in DATA if p["id"]!="g"]
def rnk(x): return round(x*2)/2 if x<10 else round(x) if x<25 else round(x/2.5)*2.5
def fm(x): return str(int(x)) if x==int(x) else str(x).replace(".",",")
def wk_kg(kg,a,b):
    inc=1 if kg<10 else 2 if kg<25 else 2.5
    r=[min(b,round(a+1+i*(b-a-1)/4)) for i in range(5)]
    c=[f"{fm(kg)}×{r[i]}" for i in range(5)]
    c+= [f"{fm(rnk(kg+inc))}×{a+1}",f"{fm(rnk(kg+inc))}×{a+2}",f"{fm(rnk(kg*.85))}×{a+1}"]
    return c
def wk_pdc(a,b):
    r=[min(b,round(a+1+i*(b-a-1)/4)) for i in range(5)]
    return [f"PDC×{x}" for x in r]+[f"PDC×{b}",f"PDC×{b}",f"PDC×{a+1}"]
def wk_aide(aid,a,b):
    r=[min(b,round(a+1+i*(b-a-1)/4)) for i in range(5)]
    c=[f"aide {fm(aid)}×{r[i]}" for i in range(5)]
    return c+[f"aide {fm(aid-5)}×{a+1}",f"aide {fm(aid-5)}×{a+2}",f"aide {fm(aid+5)}×{a+1}"]
def E(n,s,a,b,rest,m,wk,x,cue,d=None,dn=0):
    e={"n":n,"s":s,"a":a,"b":b,"rest":rest,"m":m,"wk":wk,"x":x,"cue":cue}
    if dn: e["dn"]=1
    return e
KG=lambda n,s,a,b,rest,m,kg,x,cue,**k:E(n,s,a,b,rest,m,wk_kg(kg,a,b),x,cue,**k)
PD=lambda n,s,a,b,rest,m,x,cue,**k:E(n,s,a,b,rest,m,wk_pdc(a,b),x,cue,**k)
HIP=KG("Hip thrust (barre ou machine)",4,8,12,"2 min","Fessiers",40,["Pont fessier au sol, une barre sur les hanches"],"Haut du dos sur le banc, pieds à plat. Pousse avec les talons, serre les fessiers 1 seconde en haut, menton rentré.")
PRESSE_H=KG("Presse à cuisses, pieds hauts",3,10,12,"2 min","Fessiers",80,["Squat gobelet haltère"],"Pieds hauts et écartés sur la plateforme pour travailler les fessiers. Descends jusqu'à ce que le bas du dos reste collé au dossier.")
GOB=KG("Squat gobelet",3,10,12,"1 min 30","Quadriceps",12,[],"Haltère contre la poitrine. Descends en gardant le buste droit, genoux dans l'axe des pieds.",dn=1)
LEXT=KG("Leg extension",3,12,15,"1 min 30","Quadriceps",25,["Squat gobelet haltère"],"Dos calé, monte jusqu'à tendre la jambe sans claquer, redescends en 3 secondes.")
MOLD=KG("Mollets debout machine",3,12,15,"1 min","Mollets",30,["Mollets debout, haltères, sur une marche"],"Monte sur la pointe des pieds, marque 1 seconde en haut, descends complètement.")
TIRV=KG("Tirage vertical",3,10,12,"1 min 30","Dos",30,["Tirage à la poulie haute, prise neutre"],"Poitrine sortie, tire la barre vers le haut de la poitrine en menant avec les coudes.")
ROWI=PD("Rowing inversé (barre basse)",3,8,12,"1 min 30","Dos",["Rowing à la poulie, prise neutre"],"Allongée sous la barre, corps gainé. Tire la poitrine vers la barre. Plie les genoux pour faciliter.")
lun=("Jambes + dos","Lundi",[HIP,PRESSE_H,GOB,LEXT,MOLD,TIRV,ROWI])
DEV=KG("Développé épaules haltères",3,10,12,"1 min 30","Épaules",8,["Développé épaules à la machine"],"Assise, dos contre le dossier. Pousse sans cambrer, coudes légèrement devant.")
ELAT=KG("Élévation latérale haltères",3,12,15,"1 min","Épaules",4,[],"Monte les bras sur les côtés jusqu'à l'horizontale, sans balancer le buste.")
MARTO=KG("Curl marteau haltères",3,10,12,"1 min","Biceps",8,[],"Coudes collés au corps, poignets neutres.")
TRIC=KG("Triceps poulie corde",3,10,12,"1 min","Triceps",15,[],"Coudes fixes le long du corps, écarte la corde en bas.")
TRIH=KG("Extension triceps au-dessus de la tête",3,10,12,"1 min","Triceps",6,["Triceps poulie corde, une série en plus"],"Un haltère tenu à deux mains derrière la tête, coudes serrés.")
mer=("Épaules, biceps, triceps","Mercredi",[DEV,ELAT,MARTO,TRIC,TRIH])
RDL=KG("Soulevé de terre roumain",3,8,10,"2 min","Ischios",30,["Soulevé de terre haltères"],"Genoux à peine fléchis, pousse les fesses vers l'arrière, barre contre les jambes. Dos plat.")
PRESSE_I=KG("Presse inclinée, pieds bas",3,10,12,"2 min","Quadriceps",70,["Squat gobelet haltère"],"Pieds bas et serrés sur la plateforme : ça cible plus les cuisses. Descends profond, sans décoller le bas du dos.",dn=1)
FENTES=KG("Fentes marchées (par jambe)",3,10,10,"1 min 30","Fessiers",8,["Fentes sur place"],"Grand pas, buste légèrement penché pour cibler les fessiers. Pousse dans le talon avant.")
CURL=KG("Leg curl",3,10,12,"1 min 30","Ischios",25,[],"Hanches collées au banc, descends lentement en 3 secondes.")
ABD=PD("Crunch au sol",3,12,15,"1 min","Abdos",["Crunch, jambes sur un banc"],"Dos au sol, genoux fléchis. Enroule le haut du corps en soufflant, sans tirer sur la nuque, redescends lentement.")
MOLA=KG("Mollets assis machine",3,15,15,"1 min","Mollets",20,[],"Pointe des pieds, amplitude complète, pause en haut.")
CARD=E("Cardio : tapis incliné ou rameur",1,10,15,"0 s","Cardio",["PDC×10","PDC×11","PDC×12","PDC×12","PDC×13","PDC×14","PDC×15","PDC×10"],["Rameur, 10 minutes à allure régulière"],"Après la musculation, allure modérée : tu peux encore parler. Tapis : marche inclinée, pente 8 à 10 %, 5 à 6 km/h. Rameur : 10 minutes, allure régulière. La durée est en minutes.")
CARD["cardio"]=1
jeu=("Jambes + cardio","Jeudi",[RDL,PRESSE_I,FENTES,CURL,ABD,MOLA,CARD])
TRAC=E("Tractions assistées",3,6,10,"2 min","Dos",wk_aide(30,6,10),["Tirage vertical prise serrée"],"Genou sur le coussin, tire la poitrine vers la barre. Réduis l'aide quand tu fais 10 reps propres.")
ROWB=KG("Rowing buste penché haltères",3,10,12,"1 min 30","Dos",10,[],"Dos plat, tire les haltères vers les hanches.",dn=1)
OIS=KG("Oiseau buste penché",3,12,15,"1 min","Arrière d'épaule",4,[],"Buste penché, ouvre les bras sans monter les épaules.")
CPUP=KG("Curl pupitre haltère",3,10,12,"1 min","Biceps",10,[],"Bras posés sur le pupitre, descends lentement.")
ELA2=KG("Élévations latérales légères",2,15,15,"1 min","Épaules",4,[],"Légères, contrôlées, sans élan.")
sam=("Dos, biceps, épaules","Samedi",[TRAC,ROWB,OIS,CPUP,ELA2])
ABD["nm"]=1;ROWI["nm"]=1
g={"id":"g","nom":"100 % girl","k":"g","S":[{"t":t,"jour":j,"k":"g","ex":ex} for t,j,ex in (lun,mer,jeu,sam)]}
DATA.append(g)
json.dump(DATA,open("data.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
print([ (s["t"],len(s["ex"])) for s in g["S"]])
