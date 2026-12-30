# Telecharge les 3 images de chaque exercice utilise (Workout Guide, CC BY-SA 4.0) et garde le trace SVG.
import json,re,sys,urllib.request,concurrent.futures as cf
SL="""bodyweight-squat smith-machine-squat bulgarian-split-squat leg-press leg-extension lying-leg-curl seated-leg-curl standing-calf-raise seated-calf-raise single-leg-calf-raise walking-lunge forward-lunge step-up
incline-bench-press incline-dumbbell-press dumbbell-bench-press push-up wide-push-up pike-push-up diamond-push-up dip chest-dip
pull-up chin-up assisted-pull-up inverted-row barbell-row seated-row wide-grip-lat-pulldown lat-pulldown
overhead-press seated-dumbbell-press lateral-raise bent-over-rear-delt-raise reverse-pec-deck
preacher-curl hammer-curl spider-curl skull-crusher tricep-pushdown rope-tricep-pushdown
crunch decline-sit-up hanging-knee-raise plank side-plank""".split()
def get(s):
    out=[]
    for i in (1,2,3):
        u=f"https://raw.githubusercontent.com/bryllim/workout-guide/main/packages/workout-guide/assets/{s}/frame-{i}.svg"
        t=urllib.request.urlopen(u,timeout=30).read().decode()
        d="".join(re.findall(r'<path[^>]*? d="([^"]+)"',t)); out.append(d)
    return s,out
with cf.ThreadPoolExecutor(12) as ex: R=dict(ex.map(get,SL))
man={m["slug"]:m["name"] for m in json.load(open("man.json"))}
json.dump(R,open("frames.json","w"))
print(len(R),sum(len(x) for v in R.values() for x in v)//1024,"Ko",[s for s in SL if s not in man])
