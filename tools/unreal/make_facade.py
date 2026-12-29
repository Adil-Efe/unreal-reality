"""Taş plak cephe, sürme doğrama ve perde üretir (OBJ); ölçüler dosyadan gelir.

Kullanım: python make_facade.py <cephe.json> <çıktı klasörü>

cephe.json (cm; duvar yüzü x = 0, dışarısı -x, y duvar boyunca, z yukarı):
{"ad": "On", "en": 1200, "boy": 1040, "plak_en": 60, "plak_boy": 115,
 "aciklik": [{"y": 150, "z": 90, "en": 165, "boy": 160, "denizlik": true, "perde": true}]}
y ve z açıklığın sol alt köşesidir.

Kural: hiçbir plak 45 cm'den dar ve kısa kesilmez. Açıklık düzeni buna izin vermiyorsa o
yerde yazılır ve parça bütün bırakılır; plak küçültülmez, düzeni kullanıcı onaylar.
Yazar: SM_UR_<ad>_Tas, SM_UR_<ad>_Arka (derzden ışık sızdırmayan katman), SM_UR_<ad>_Dog<n>_*, SM_UR_<ad>_Perde<n>, yerlesim.json.
Çıkış kodu: 0 = yazıldı, 1 = yazıldı ama dar plak var, 2 = yapılamadı.
"""
import json
import math
import os
import sys

import numpy as np

# Üretici çekirdeği deneme sahnesinden olduğu gibi alındı (kısa adlar oradan).
C = ""
R = np.random.default_rng(1204)
A = lambda *q: np.array(q, float)
EN_AZ = 45.

class Ag:
    def __init__(s): s.v=[];s.t=[];s.n=[];s.f=[]
    def dort(s,p,uv=None,n=None):   # p: sag el kuralina gore disari bakan 4 kose
        p=[np.asarray(q,float) for q in p]; k=np.cross(p[1]-p[0],p[2]-p[1]); k/=np.linalg.norm(k)+1e-12; b=len(s.v); s.v+=p; s.t+=list(uv or [(0,0)]*4); s.n+=[k]*4; s.f.append(tuple(b+i for i in range(4)))
    def kutu(s,a,b):
        a,b=A(*a),A(*b)
        for e in range(3):
            i,j=(e+1)%3,(e+2)%3
            for y in(0,1):
                q=[]
                for u,w in((0,0),(1,0),(1,1),(0,1)): p=np.zeros(3); p[e]=b[e] if y else a[e]; p[i]=b[i] if u else a[i]; p[j]=b[j] if w else a[j]; q.append(p)
                s.dort(q if y else q[::-1])
    def yaz(s,ad):   # Unreal y'yi ters cevirir: y ve yon ters yazilir, V = 1 - vt
        with open(C+"/SM_UR_"+ad+".obj","w") as o:
            o.write("o %s\n"%ad); o.writelines("v %.4f %.4f %.4f\n"%(p[0],-p[1],p[2]) for p in s.v); o.writelines("vt %.5f %.5f\n"%(u,1-w) for u,w in s.t); o.writelines("vn %.5f %.5f %.5f\n"%(p[0],-p[1],p[2]) for p in s.n)
            o.writelines("f "+" ".join("%d/%d/%d"%(i+1,i+1,i+1) for i in q[::-1])+"\n" for q in s.f)
        a=np.array(s.v); print(ad,len(s.f),a.min(0).round(1),a.max(0).round(1))
# --- plak: dokudaki tek bir tasin icine oturur (basili derz gorunmez); tam sayi kismi plaga ozel ton kimligi
XX=(.029,.214,.400,.589,.749,.897,1.029); YY=(0,.334,.649,1); TILE=250.; pay=.009; olcu=[]
def plak(g,o,U,W,N,w,h,th=3.,c=.16,ara=.6,say=True):
    """o: sol ust kose (derz ortasi), U enine, W asagi, N disari; on yuz o duzleminde"""
    o,U,W,N=map(lambda q:np.asarray(q,float),(o,U,W,N)); o=o+U*ara/2+W*ara/2+N*R.normal(0,.035); w-=ara; h-=ara
    i,j=int(R.integers(6)),int(R.integers(3)); a0,a1,b0,b1=XX[i]+pay,XX[i+1]-pay,YY[j]+pay,YY[j+1]-pay; k=max(1.,w/((a1-a0)*TILE),h/((b1-b0)*TILE)); du,dv=w/TILE/k,h/TILE/k; u0=a0+R.uniform(0,max(0,a1-a0-du))+int(R.integers(16)); v0=b0+R.uniform(0,max(0,b1-b0-dv))+int(R.integers(16)); T=lambda x,y:(u0+x/TILE/k,v0+y/TILE/k)
    P=lambda x,y,d: o+U*x+W*y-N*d; on=[(c,c),(c,h-c),(w-c,h-c),(w-c,c)]; dis=[(0,0),(0,h),(w,h),(w,0)]
    def d4(q,t):
        n=np.cross(q[1]-q[0],q[2]-q[1]); return (q,t)
    def koy(q,t,yon):
        n=np.cross(q[1]-q[0],q[2]-q[1]); (g.dort(q,t) if n@yon>0 else g.dort(q[::-1],t[::-1]))
    koy([P(x,y,0) for x,y in on],[T(x,y) for x,y in on],N); m=o+U*w/2+W*h/2
    for a in range(4):
        b=(a+1)%4; e=(P(*dis[a],0)+P(*dis[b],0))/2-m; koy([P(*on[a],0),P(*dis[a],c),P(*dis[b],c),P(*on[b],0)],[T(*on[a]),T(*dis[a]),T(*dis[b]),T(*on[b])],e/np.linalg.norm(e)+N); koy([P(*dis[a],c),P(*dis[a],th),P(*dis[b],th),P(*dis[b],c)],[T(*dis[a])]*2+[T(*dis[b])]*2,e)
    if say: olcu.append((round(w+ara,1),round(h+ara,1)))


def halka(g,y0,y1,z0,z1,pr):
    """pr: [(ice girinti, derinlik)] acik kesit; kose 45 derece"""
    for (a,p),(b,q) in zip(pr[:-1],pr[1:]):
        K=lambda i,d:[(d,y0+i,z0+i),(d,y1-i,z0+i),(d,y1-i,z1-i),(d,y0+i,z1-i)]; s,t=K(a,p),K(b,q); m=np.array(((y0+y1)/2,(z0+z1)/2))
        for i in range(4):
            j=(i+1)%4; q4=[A(*s[i]),A(*s[j]),A(*t[j]),A(*t[i])]; n=np.cross(q4[1]-q4[0],q4[2]-q4[1])
            c=(q4[0]+q4[1])/2; ic=np.array([0,m[0]-c[1],m[1]-c[2]]); ic[1 if i%2==0 else 2]=0; ic/=np.linalg.norm(ic); yon=np.array([-abs(b-a),0,0])+ic*(q-p); g.dort(q4 if n@yon>=0 else q4[::-1])
def dograma(ad,en,z1,z0=0.,deniz=True):
    k,f,s=Ag(),Ag(),Ag(); h=en/2; KA,KN=3.6,4.4   # kasa ve kanat gorunen eni
    halka(f,-h-.02,h+.02,z0-.02,z1+.02,[(0,13.6),(.7,13.6)])                                                        # silikon dolgu, tasla kasa arasi
    halka(k,-h+.6,h-.6,z0+(.6 if deniz else 0),z1-.6,[(0,15.5),(0,13.2),(.25,13.),(KA-.25,13.),(KA,13.2),(KA,24.)])     # kasa
    halka(k,-h+1.9,h-1.9,z0+1.9,z1-1.9,[(0,12.99),(.12,12.99)])
    y0,y1,za,zb=-h+.6+KA-.8,h-.6-KA+.8,z0+.6+KA-.8,z1-.6-KA+.8; bi=KN/2+.3
    for (a,b,d) in((y0,bi,14.6),(-bi,y1,18.7)):     # on kanat solda, arka kanat sagda: ortada ust uste biner
        halka(k,a,b,za,zb,[(0,d+3.4),(0,d+.2),(.2,d),(KN-1.35,d),(KN-1.2,d+.22),(KN-1.2,d+.5),(KN-.1,d+.75),(KN,d+.95),(KN,d+1.5)])   # kanat + cam citasi kademesi
        halka(f,a+KN,b-KN,za+KN,zb-KN,[(-.02,d+1.),(.42,d+1.12),(.45,d+1.6)])                                          # EPDM fitil
        halka(s,a+KN+.1,b-KN-.1,za+KN+.1,zb-KN-.1,[(0,d+2.),(1.15,d+2.),(1.15,d+3.2)])                                 # cam arasi cita
    for y in(-h*.55,h*.55): k.kutu((12.75,y-1.6,z0+1.6),(13.02,y+1.6,z0+2.5))                                       # su tahliye kapaklari
    k.kutu((13.3,-bi+.9,z0+z1*0+ (z1-z0)*.40+z0*0),(14.65,-bi+2.3,(z1-z0)*.40+z0+15.))                              # cekme kolu
    k.yaz(ad+"_Kasa"); f.yaz(ad+"_Fitil"); s.yaz(ad+"_Cita")
    if deniz:   # bukme sac denizlik: egimli yuz, damlalikli on alin, yan kapaklar
        d=Ag(); w=h+2.4; o=-4.2; p=[(14.,1.),(o,-.45),(o,-3.4),(o+.9,-3.75),(o+.9,-3.45),(o+.3,-3.2),(o+.3,-.7),(13.9,.75)]
        for (a,b),(c,e) in zip(p[:-1],p[1:]): d.dort([(a,-w,b),(c,-w,e),(c,w,e),(a,w,b)][::-1])
        for y in(-1,1): d.kutu((o-.05,min(y*w,y*(w+.3)),-3.4),(2.9,max(y*w,y*(w+.3)),1.5))
        d.yaz(ad+"_Denizlik")


def kumas(ad,en,boy,pili,der,duz=.0):
    """en: kapali genislik, pili: ort. pili araligi, der: pili derinligi"""
    n=max(2,round(en/pili)); w=R.lognormal(0,.34,n).clip(.5,1.9); w*=en/w.sum(); kn=np.concatenate([[0],np.cumsum(w)]); K=16; J=44; dr=R.uniform(.45,1.25,n+1); ka=R.normal(0,1.5,(n+1,3)); fz=R.uniform(0,6.28,(n+1,2)); V=[];T=[];F=[]
    us=np.linspace(0,n,n*K+1); zs=1-np.linspace(0,1,J)**1.0
    for z in zs:
        a=1-z; gev=.62+.55*a**.8                                   # asagi indikce pili derinlesir
        i=np.minimum(us.astype(int),n-1); f=us-i; y=kn[i]+(kn[i+1]-kn[i])*f; d=dr[i]*(1-f)+dr[i+1]*f
        sal=lambda q:(ka[q,0]*np.sin(a*3.1+fz[q,0])+ka[q,1]*np.sin(a*6.7+fz[q,1])*.5)*a; s=sal(i)*(1-f)+sal(i+1)*f
        ph=2*math.pi*us; x=der/2*d*gev*np.sin(ph)+der*.10*np.sin(2*ph+a*2+fz[i,0]); y=y+pili*.17*gev*np.sin(2*ph)+s*.8; x=x+s*.5
        if a<.045: x*=.72+.28*(a/.045)                            # ust bant
        y=np.clip(y,-1.2,en+1.2); zz=z*boy+(.35*np.sin(ph*.5+fz[i,1]) if a>.985 else 0)
        L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(x),np.diff(y)))])/10.
        V+=list(zip(x,y,np.broadcast_to(zz,x.shape))); T+=[(l,z) for l in L]
    m=len(us)
    for j in range(J-1):
        for i in range(m-1): p=j*m+i; F.append((p,p+1,p+m+1,p+m))
    P=np.array(V).reshape(J,m,3); du=np.gradient(P,axis=1); dv=np.gradient(P,axis=0); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9; N=N.reshape(-1,3)
    with open(C+"/SM_UR_"+ad+".obj","w") as o:
        o.write("o %s\n"%ad); o.writelines("v %.3f %.3f %.3f\n"%(p[0],-p[1],p[2]) for p in V); o.writelines("vt %.4f %.4f\n"%(t[0],t[1]) for t in T); o.writelines("vn %.4f %.4f %.4f\n"%(q[0],-q[1],q[2]) for q in N)
        o.writelines("f "+" ".join("%d/%d/%d"%(i+1,)*3 if 0 else "%d/%d/%d"%(i+1,i+1,i+1) for i in f[::-1])+"\n" for f in F)
    print(ad,"yuz",len(F),"pili",n)


def bol(a, b, hedef):
    """a-b aralığını hedefe yakın eşit parçalara böler; EN_AZ altına inmez."""
    L = b - a
    n = max(1, round(L / hedef))
    while n > 1 and L / n < EN_AZ:
        n -= 1
    return [(a + L * i / n, a + L * (i + 1) / n) for i in range(n)]


def arkalik(ad, en, boy, O):
    """Plakların arkasındaki koyu katman ve söve arkası: açık derzden içerinin ışığı sızmaz."""
    g, a, b = Ag(), 3.15, 4.4
    Yk = sorted({0., float(en)} | {float(q) for o in O for q in (o["y"], o["y"] + o["en"])})
    Zk = sorted({0., float(boy)} | {float(q) for o in O for q in (o["z"], o["z"] + o["boy"])})
    for y0, y1 in zip(Yk[:-1], Yk[1:]):
        for z0, z1 in zip(Zk[:-1], Zk[1:]):
            if not any(o["y"] <= y0 and o["y"] + o["en"] >= y1 and o["z"] <= z0 and o["z"] + o["boy"] >= z1 for o in O):
                g.kutu((a, y0, z0), (b, y1, z1))
    for o in O:
        y0, y1, z0, z1 = o["y"], o["y"] + o["en"], o["z"], o["z"] + o["boy"]
        for p, q in (((y0 - 1, z0), (y0, z1)), ((y1, z0), (y1 + 1, z1)), ((y0 - 1, z1), (y1 + 1, z1 + 1)), ((y0 - 1, z0 - 1), (y1 + 1, z0))):
            g.kutu((a, *p), (24., *q))
    g.yaz(ad + "_Arka")


def cephe(v):
    ad, en, boy, D = v["ad"], v["en"], v["boy"], 2.
    O = v.get("aciklik", [])
    g, X, Y, Z, dar = Ag(), A(1, 0, 0), A(0, 1, 0), A(0, 0, 1), []
    kot = [0., float(boy)]  # yakın kotlar tek derzde birleşir; açıklık kenarındaki plak gerçek kota uzar
    for z in sorted({float(q) for o in O for q in (o["z"], o["z"] + o["boy"])}):
        if all(abs(z - k) >= EN_AZ for k in kot):
            kot.append(z)
    kot.sort()
    derz = lambda z: min(kot, key=lambda k: abs(k - z))
    for z0, z1 in zip(kot[:-1], kot[1:]):
        dolu = [(o["y"] + D, o["y"] + o["en"] - D) for o in O if derz(o["z"]) < z1 - 1 and derz(o["z"] + o["boy"]) > z0 + 1]
        cizgi = {0., float(en)}
        for o in O:  # dolu bantta sütun, açıklığın içine D kadar taşan yan donanımın önünde biter
            cizgi |= {o["y"] + (D if dolu else 0), o["y"] + o["en"] - (D if dolu else 0)}
        cizgi = sorted(cizgi)
        for y0, y1 in zip(cizgi[:-1], cizgi[1:]):
            if y1 - y0 < 1 or any(p <= y0 + .5 and q >= y1 - .5 for p, q in dolu):
                continue
            ustu = [o for o in O if o["y"] + D <= y0 + 2.5 and o["y"] + o["en"] - D >= y1 - 2.5]
            alt = next((o["z"] + o["boy"] - D for o in ustu if derz(o["z"] + o["boy"]) == z0), z0)
            ust = next((float(o["z"]) for o in ustu if derz(o["z"]) == z1), z1)
            for p, q in bol(y0, y1, v.get("plak_en", 60)):
                for c, d in bol(alt, ust, v.get("plak_boy", 115)):
                    plak(g, (0, p, d), Y, -Z, -X, q - p, d - c)
                    if q - p < EN_AZ - .1 or d - c < EN_AZ - .1:
                        dar.append((round(p), round(c), round(q - p), round(d - c)))
    for o in O:
        y0, y1, z0, z1 = o["y"], o["y"] + o["en"], o["z"], o["z"] + o["boy"]
        for c, d in bol(z0, z1, v.get("plak_boy", 115)):
            plak(g, (3, y0 + D, d), X, -Z, Y, 12., d - c, D, ara=.4, say=False)
            plak(g, (3, y1 - D, d), X, -Z, -Y, 12., d - c, D, ara=.4, say=False)
        for a, b in bol(y0 + D, y1 - D, v.get("plak_en", 60)):
            plak(g, (3, a, z1 - D), Y, X, -Z, b - a, 12., D, ara=.4, say=False)
    g.yaz(ad + "_Tas")
    arkalik(ad, en, boy, O)
    J, tip = [{"model": ad + "_Tas", "malzeme": "Plak", "yer": [0, 0, 0]}, {"model": ad + "_Arka", "malzeme": "Bitum", "yer": [0, 0, 0]}], {}
    for i, o in enumerate(O):
        k = (o["en"], o["boy"], bool(o.get("denizlik")))
        if k not in tip:
            tip[k] = "%s_Dog%d" % (ad, len(tip))
            dograma(tip[k], o["en"] - 2 * D, float(o["boy"]) - D, 0., k[2])
        orta = [0, o["y"] + o["en"] / 2, o["z"]]
        for parca, mal in (("Kasa", "Dograma"), ("Fitil", "Fitil"), ("Cita", "Cita")) + ((("Denizlik", "Sac"),) if k[2] else ()):
            J.append({"model": tip[k] + "_" + parca, "malzeme": mal, "yer": orta})
        h, t = o["en"] / 2 - D, o["boy"] - D  # cam: iki kanat ayrı düzlemde
        for kn, (a, b, x) in enumerate(((-h + 5, 0, 16.6), (0, h - 5, 20.7))):
            J.append({"kup": [1.0, b - a, t - 14], "malzeme": "Cam", "yer": [x, orta[1] + (a + b) / 2, o["z"] + t / 2], "ad": "%s_Cam%d_%d" % (ad, i, kn)})
        if o.get("perde"):
            kumas("%s_Perde%d" % (ad, i), o["en"] * float(R.uniform(.3, .55)), o["boy"] + 8, 8.2, 5.2)
            J.append({"model": "%s_Perde%d" % (ad, i), "malzeme": "Tul", "yer": [36, o["y"], o["z"] - 4]})
    return J, dar


def main():
    global C
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    try:
        v = json.load(open(sys.argv[1], encoding="utf-8"))
        C = sys.argv[2]
        os.makedirs(C, exist_ok=True)
        J, dar = cephe(v)
        json.dump(J, open(C + "/yerlesim.json", "w", encoding="utf-8"))
    except (OSError, ValueError, KeyError) as e:
        print(f"YAPILAMADI: {type(e).__name__}: {e}")
        return 2
    print("plak", len(olcu), "en küçük", min(o[0] for o in olcu), "x", min(o[1] for o in olcu))
    if dar:
        print("DAR PLAK (y, z, en, boy):", dar[:12])
    return 1 if dar else 0


if __name__ == "__main__":
    sys.exit(main())
