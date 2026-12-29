"""Tek tek yapraklı çim karoları ve sivri mazı üretir; alan çokgenlerine göre yerleşimi hesaplar.

Kullanım: python make_plants.py <alanlar.json> <çıktı klasörü>

alanlar.json (Unreal koordinatı, cm):
{"cim": [{"kose": [[x, y], ...], "delik": [[[x, y], ...]], "z": 0}],
 "mazi": [{"yer": [x, y, z], "tip": 0, "donus": 0, "olcek": 1.0}]}
mazi tipleri (boy cm): 0 = 196, 1 = 172, 2 = 212, 3 = 150.

Yazar: SM_UR_*.obj modelleri ve yerlesim.json. Modeller import_models.py ile alınır,
yerleşimi inside/place_plants.py kurar. Yoğunluk: m2'ye yaklaşık 35 karo; önce küçük alanda dene.
Çıkış kodu: 0 = yazıldı, 2 = yapılamadı.
"""
import json
import math
import os
import sys

import numpy as np

# Üretici çekirdeği deneme sahnesinden olduğu gibi alındı (kısa adlar oradan).
C = ""
R = np.random.default_rng(1212)


def karo(ad,n,yay,boy,en,egim,kivrim,kesik,kilif=0.,tut=3,nb=5):
    """n yaprak; yay cm karo yari genisligi; boy(ort,sapma); en(ort,sapma) cm; kesik = bicilmis uc orani; tut = bir kardesten cikan yaprak"""
    k=n//tut; bx,by=R.uniform(-yay,yay,(2,k)); v=[]; uv=[]; f=[]
    for i in range(n):
        j=i%k; a=R.uniform(0,2*math.pi); L=max(1.6,R.normal(*boy)); w=max(.13,R.normal(*en)); e=abs(R.normal(0,egim))+.05; kv=max(0.,R.normal(kivrim,kivrim*.6)); don=R.uniform(-.9,.9)
        kes=R.random()<kesik; kim=int(R.integers(32)); x,y=bx[j]+R.normal(0,.35),by[j]+R.normal(0,.35); z=-.6; b=len(v); s=np.linspace(0,1,nb+1); dl=L/nb; c,d=math.cos(a),math.sin(a)
        for t in s:
            g=(.62+.55*math.sin(min(1.,t*1.5)*math.pi/2)-.17)*(1. if kes else (1-t**3.2)); g=max(g,.03)*w/2; q=a+math.pi/2+don*t; p,r=math.cos(q)*g,math.sin(q)*g; ka=.22*w*(1-t*.6)   # V kesit: ortasi cukur
            for m,u in((-1,.05),(0,.5),(1,.95)): v.append((x+m*p+(0 if m else c*-ka),y+m*r+(0 if m else d*-ka),z+(0 if m else -ka*.4))); uv.append((kim+u,.02+t*(.80 if kes else .96)))
            eg=min(e+kv*t*1.35,2.3); x+=c*math.sin(eg)*dl; y+=d*math.sin(eg)*dl; z=max(z+math.cos(eg)*dl,-.5)
        for h in range(nb):
            o=b+h*3; f+=[(o,o+1,o+4,o+3),(o+1,o+2,o+5,o+4)]
    with open(C+"/SM_UR_"+ad+".obj","w") as o:   # Unreal y'yi ters cevirir: ters yazilir
        o.write("o %s\n"%ad); o.writelines("v %.3f %.3f %.3f\n"%(p[0],-p[1],p[2]) for p in v); o.writelines("vt %.4f %.4f\n"%q for q in uv); o.writelines("f "+" ".join("%d/%d"%(i+1,i+1) for i in t[::-1])+"\n" for t in f)
    zz=[p[2] for p in v]; print(ad,"yaprak",n,"yuz",len(f),"z %.1f..%.1f"%(min(zz),max(zz)))


def cim_modelleri():
    # bicilmis cim: cayir salkim otu + ingiliz cimi karisimi, 24 cm karo, cm2'ye ~1.3 yaprak
    for i in range(5): karo("Cim_%d"%i,900,13.,(5.1,1.1),(.30,.06),.30,.62,.55)
    for i in range(2): karo("CimGur_%d"%i,620,9.,(7.2,1.4),(.36,.07),.34,.85,.12)          # koyu, gur topaklar
    for i in range(2): karo("CimKenar_%d"%i,330,7.,(6.6,1.7),(.32,.06),.62,1.05,.08)       # kenardan tasan, yatik
    for i in range(2): karo("CimKuru_%d"%i,130,12.,(3.4,.9),(.24,.05),1.05,.7,.2,nb=4)      # dipteki sararmis yapraklar


def norm(v): return v/(np.linalg.norm(v)+1e-9)
def surgun(rng):
    """duzlemde yassi yelpaze: [(baslangic, uc, en)] cm; eksen +y"""
    s=[]; L=rng.uniform(7.5,11.5)
    def dal(p,a,l,w,k):
        n=max(2,int(l/1.1)); q=p.copy(); aa=a
        for i in range(n):
            aa+=rng.normal(0,.05)-(.03*np.sign(a-0)*(k>0)); r=q+np.array([math.sin(aa),math.cos(aa)])*l/n; s.append((q.copy(),r.copy(),w*(1-.35*i/n),i==n-1))
            if k<2 and i>=(1 if k==0 else 0):
                t=i/n; yan=(1 if i%2 else -1); b=l*(.62*(1-t)**.75+.10)*rng.uniform(.8,1.15)*(1 if k==0 else .62)
                for y in((yan,-yan) if k==0 else (yan,)):
                    if b>.55: dal(q+(r-q)*rng.uniform(.2,.9),aa+y*rng.uniform(.62,.86),b,w*.84,k+1)
            q=r
    dal(np.zeros(2),0.,L,.30,0); return s


YEL = []


def kume(ad,n,boy,cap):
    v=[]; uv=[]; f=[]
    for i in range(n):   # ana dal +x yonunde disari, hafif yukari kivrilir; surgunler dal boyunca, duzlemleri diklemesine
        t=min(1.,.12+.88*(i/n)**.8+R.normal(0,.04)); yc=np.array([boy*t,0,boy*.38*t*t]); a=R.uniform(0,2*math.pi); g=cap*(1-.72*t)*R.uniform(.1,.6); p=yc+np.array([0,math.cos(a)*g,math.sin(a)*g*1.15])
        yon=norm(np.array([.95+.4*t,math.cos(a)*.50*(1-.5*t),.18+math.sin(a)*.40])+R.normal(0,.15,3)); yz=norm(np.cross(yon,norm(np.array([R.normal(0,.5),1.,R.normal(0,.45)])))); e=norm(np.cross(yz,yon)); o=R.uniform(.78,1.22)*(1.05-.28*t); kim=int(R.integers(32)); kv=R.uniform(.004,.016)
        def nok(q,h=0.): return p+(e*q[0]+yon*q[1])*o+yz*(h-kv*q[1]**2*.6+.03*q[0]*abs(q[0])*.3)
        for q,r,w,son in YEL[int(R.integers(9))]:
            d=norm(r-q); k=np.array([d[1],-d[0]])*w/2; b=len(v); m=q+(r-q)*.55; h=w*.22; vt=min(.99,t*.72+.27*min(1,q[1]/11.))
            for s,g2,hh in((q,.62,0),(m,1.12,0),(r,.30 if son else .62,0)):   # bogumlu pul siluet, ortasi sirtli
                for y,u in((-1,.05),(0,.5),(1,.95)): v.append(nok(s+k*y*g2,h if y==0 else 0.)); uv.append((kim+u,vt))
            for j in(0,3): f+=[(b+j,b+j+1,b+j+4,b+j+3),(b+j+1,b+j+2,b+j+5,b+j+4)]
    with open(C+"/SM_UR_"+ad+".obj","w") as o:
        o.write("o %s\n"%ad); o.writelines("v %.3f %.3f %.3f\n"%(p[0],-p[1],p[2]) for p in v); o.writelines("vt %.3f %.3f\n"%q for q in uv); o.writelines("f "+" ".join("%d/%d"%(i+1,i+1) for i in t[::-1])+"\n" for t in f)
    print(ad,"yuz",len(f),"x",round(max(p[0] for p in v),1),"z",round(min(p[2] for p in v),1),round(max(p[2] for p in v),1))


# ic govde: seyrek yerlerden arkasi gorunmesin
def govde(ad,H,r0):
    v=[]; f=[]; n=14; zs=np.linspace(0,.70,16)
    for z in zs:
        for a in range(n): t=a/n*2*math.pi; r=max(1.2,r0*prof(z)*.46)*(1+.12*math.sin(3*t+z*9)); v.append((r*math.cos(t),r*math.sin(t),z*H))
    for i in range(len(zs)-1):
        for a in range(n): f.append((i*n+a,i*n+(a+1)%n,(i+1)*n+(a+1)%n,(i+1)*n+a))
    with open(C+"/SM_UR_"+ad+".obj","w") as o: o.write("o %s\n"%ad); o.writelines("v %.3f %.3f %.3f\n"%(p[0],-p[1],p[2]) for p in v); o.writelines("vt %.3f %.3f\n"%(.5,.0) for p in v); o.writelines("f "+" ".join("%d/%d"%(i+1,i+1) for i in t[::-1])+"\n" for t in f)
def prof(z): return (.80+.20*math.sin(min(1.,z/.22)*math.pi/2))*(1-max(0.,(z-.18)/.82)**1.75)+.015   # sivri mazi: dipte dolgun, ucta sivri


def mazi_modelleri():
    YEL[:] = [surgun(R) for _ in range(9)]
    for i in range(3): kume("MaziDal_%d"%i,46,21.,7.5)
    for i in range(2): kume("MaziUc_%d"%i,26,13.,4.5)
    govde("MaziIc",100.,18.)
    J=[]
    for H,r in((196,36),(172,33),(212,37),(150,30)):   # dort ayri agac
        T=[]; z=8.; faz=R.uniform(0,6)
        while z<H*.985:
            q=z/H; rr=r*prof(q)*(1+.07*math.sin(z*.11+faz)); n=max(5,int(2*math.pi*rr/7.2)); 
            for a in range(n):
                t=2*math.pi*(a+R.uniform(-.35,.35))/n+z*.7; uc=q>.80; b=(13. if uc else 21.); o=float(np.clip(rr*R.uniform(.92,1.12)/b,.42,1.25)); eg=float(np.clip(R.normal(57+18*q,7),35,86)); ic=max(0.,rr*R.uniform(.92,1.06)-b*o*(math.cos(math.radians(eg))+.16))
                T.append([1 if uc else 0,int(R.integers(2 if uc else 3)),round(ic*math.cos(t),2),round(ic*math.sin(t),2),round(z-b*o*.72+float(R.uniform(-3,3)),2),round(math.degrees(t)+float(R.uniform(-16,16)),1),round(eg,1),round(o,3)])
            z+=5.4*(1-.35*q)
        for i in range(30):   # sivri tepe: dik, kisa surgunler
            g=(i/30)**.8; rr=(1-g)*r*.30; a=i*2.4; T.append([1,i%2,round(rr*math.cos(a)*.6,2),round(rr*math.sin(a)*.6,2),round(H*(.80+.165*g),2),round(math.degrees(a),1),round(72+15*g,1),round(.95-.25*g,3)])
        J.append(dict(H=H,r=r,dal=T)); print("agac",H,len(T))
    return J


def icinde(p, x, y):
    k = False
    for (a, b), (c, d) in zip(p, p[1:] + p[:1]):
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a:
            k = not k
    return k


def gurluk(x, y):
    return .5 + .28 * math.sin(x * .011 + 1.3 * math.sin(y * .007)) + .22 * math.sin(y * .017 + x * .006)


def yerlestir(alanlar):
    J = {"cim": [], "gur": [], "kenar": [], "kuru": []}

    def ek(k, x, y, z, s, h):
        J[k].append((round(float(x), 1), round(float(y), 1), round(float(z), 1), round(float(R.uniform(0, 360)), 1), round(float(s), 3), round(float(h), 3)))
    for a in alanlar:
        p, delik, z = [tuple(q) for q in a["kose"]], [[tuple(q) for q in d] for d in a.get("delik", [])], a.get("z", 0)
        dolu = lambda x, y: icinde(p, x, y) and not any(icinde(d, x, y) for d in delik)
        X, Y = [q[0] for q in p], [q[1] for q in p]
        for y0 in np.arange(min(Y) + 6, max(Y), 17.):
            for x0 in np.arange(min(X) + 6, max(X), 17.):
                x, y = x0 + R.uniform(-4, 4), y0 + R.uniform(-4, 4)
                if not dolu(x, y):
                    continue
                g, iz = gurluk(x, y), 1. if int((x + 1e6) // 53) % 2 else -1.  # 53 cm biçme şeridi
                ek("cim", x, y, z, R.uniform(.94, 1.12), .93 + .16 * g + .03 * iz + R.uniform(-.06, .09))
                if R.random() < .30:
                    ek("kuru", x, y, z, R.uniform(.9, 1.2), 1.)
                if R.random() < .05 + .16 * max(0, g - .45):
                    ek("gur", x + R.uniform(-8, 8), y + R.uniform(-8, 8), z, R.uniform(.6, 1.05), R.uniform(.78, 1.05))
        for cizgi in [p] + delik:  # kenardan taşan yatık yapraklar
            for (x0, y0), (x1, y1) in zip(cizgi, cizgi[1:] + cizgi[:1]):
                L = math.hypot(x1 - x0, y1 - y0)
                for t in np.arange(4, L, 8.5):
                    ek("kenar", x0 + (x1 - x0) * t / L + R.uniform(-3, 3), y0 + (y1 - y0) * t / L + R.uniform(-3, 3), z, R.uniform(.75, 1.15), R.uniform(.7, 1.15))
    return J


def main():
    global C, R
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    try:
        alan = json.load(open(sys.argv[1], encoding="utf-8"))
        C = sys.argv[2]
        os.makedirs(C, exist_ok=True)
        son = {"cim": {}, "mazi": [], "agac": []}
        if alan.get("cim"):
            cim_modelleri()
            son["cim"] = yerlestir(alan["cim"])
        if alan.get("mazi"):
            R = np.random.default_rng(812)
            son["agac"], son["mazi"] = mazi_modelleri(), alan["mazi"]
        json.dump(son, open(C + "/yerlesim.json", "w", encoding="utf-8"))
    except (OSError, ValueError, KeyError) as e:
        print(f"YAPILAMADI: {type(e).__name__}: {e}")
        return 2
    print("yerlesim", {k: len(v) for k, v in son["cim"].items()}, "mazi", len(son["mazi"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
