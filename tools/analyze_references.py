import sys, json, glob, os
import numpy as np
from PIL import Image, ImageDraw
root, out = sys.argv[1], sys.argv[2]
def lin(c): return np.where(c<=0.04045, c/12.92, ((c+0.055)/1.055)**2.4)
def cct(rgb):
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
    X,Y,Z=M@rgb; s=X+Y+Z
    if s<=0: return None
    x,y=X/s,Y/s; n=(x-0.3320)/(0.1858-y)
    return float(449*n**3+3525*n**2+6823.3*n+5520.33)
res={}
for d in sorted(glob.glob(root+'/*/*/')):
    b=os.path.basename(os.path.dirname(d)); files=sorted(glob.glob(d+'*')); st=[]; thumbs=[]
    for f in files:
        im=Image.open(f).convert('RGB'); t=im.copy(); t.thumbnail((400,400))
        a=lin(np.asarray(t,dtype=np.float32)/255); L=a@np.array([0.2126,0.7152,0.0722])
        hsv=np.asarray(t.convert('HSV'),dtype=np.float32)/255
        p5,p50,p95=np.percentile(L,[5,50,95])
        hi=a[L>=np.percentile(L,85)].mean(0); lo=a[L<=np.percentile(L,25)].mean(0)
        st.append(dict(file=os.path.basename(f),mean=float(L.mean()),p5=float(p5),p50=float(p50),p95=float(p95),
            stops=float(np.log2(max(p95,1e-4)/max(p5,1e-4))),sat=float(hsv[...,1].mean()),
            cct_all=cct(a.reshape(-1,3).mean(0)),cct_hi=cct(hi),cct_lo=cct(lo),
            clip_hi=float((L>0.95).mean()),clip_lo=float((L<0.005).mean()),aspect=round(im.width/im.height,2)))
        th=im.copy(); th.thumbnail((300,420)); thumbs.append((os.path.basename(f),th))
    med=lambda k: float(np.median([s[k] for s in st if s[k] is not None]))
    res[b]=dict(n=len(st),median={k:round(med(k),3) for k in ['mean','p5','p50','p95','stops','sat','cct_all','cct_hi','cct_lo','clip_hi','clip_lo','aspect']},images=st)
    per=18
    for pi in range(0,len(thumbs),per):
        ch=thumbs[pi:pi+per]; cols=6; rows=(len(ch)+cols-1)//cols
        sh=Image.new('RGB',(cols*310,rows*450),(30,30,30)); dr=ImageDraw.Draw(sh)
        for i,(n,th) in enumerate(ch):
            x,y=(i%cols)*310+5,(i//cols)*450+5; sh.paste(th,(x,y)); dr.text((x,y+425),n,fill=(255,255,255))
        sh.save(f'{out}/sheets/{b}-{pi//per+1}.jpg',quality=80)
json.dump(res,open(out+'/stats.json','w'),indent=1)
for b,v in res.items(): print(b,v['n'],v['median'])
