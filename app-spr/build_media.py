# Tire des vidéos 3D (../animations-finales/apercus) : la vidéo, une image fixe (pose A) et une 2e pose (B), même cadrage carré.
import cv2,numpy as np,os,shutil,json
from PIL import Image
SRC="../animations-finales/apercus"; OUT="anim"; os.makedirs(OUT,exist_ok=True)
SZ=360; res={}
for f in sorted(os.listdir(SRC)):
    if not f.endswith(".mp4"): continue
    n=f[:-4]; cap=cv2.VideoCapture(f"{SRC}/{f}"); fr=[]
    while True:
        ok,im=cap.read()
        if not ok: break
        fr.append(im)
    H,W=fr[0].shape[:2]; g=np.stack([cv2.cvtColor(x,cv2.COLOR_BGR2GRAY).astype(np.float32) for x in fr])
    mv=(g.std(0)>10); pass
    mv=cv2.morphologyEx(mv.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    ys,xs=np.where(mv>0)
    x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    cx,cy=(x0+x1)/2,(y0+y1)/2; side=max(x1-x0,y1-y0)*1.22; side=min(max(side,380),W)
    bx=int(min(max(cx-side/2,0),W-side)); by=int(min(max(cy-side/2,0),H-side)); s=int(side)
    crop=lambda im:im[by:by+s,bx:bx+s]
    a=crop(fr[0]).astype(np.float32); d=[np.abs(crop(x).astype(np.float32)-a).mean() for x in fr]; ib=int(np.argmax(d))
    for tag,i in(("a",0),("b",ib)):
        im=Image.fromarray(cv2.cvtColor(crop(fr[i]),cv2.COLOR_BGR2RGB)).resize((SZ,SZ),Image.LANCZOS)
        im.save(f"{OUT}/{n}_{tag}.webp",quality=82,method=6)
    shutil.copyfile(f"{SRC}/{f}",f"{OUT}/{f}"); res[n]=dict(box=[bx,by,s],b=ib,n=len(fr))
json.dump(res,open("media_info.json","w"),indent=0); print(len(res),"exercices"); print(sum(os.path.getsize(f"{OUT}/{x}") for x in os.listdir(OUT))//1024,"Ko dans anim/")
