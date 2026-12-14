import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
C=["İstanbul","Ankara","İzmir","Erzurum","Yozgat","Kilis"]
col=["#2a78d6","#eb6834","#1baa7a","#7b5cd6","#c79200","#d6456f"]
df=pd.read_csv("data/tuik_tum_gostergeler.csv")
keys=list(df.gosterge_kodu.unique())
def son(k):
    s=df[df.gosterge_kodu==k]; y=s.yil.max(); s=s[s.yil==y].set_index("il").deger.reindex(C)
    return s,y,df[df.gosterge_kodu==k].gosterge.iloc[0],df[df.gosterge_kodu==k].birim.iloc[0]
def tr(v):
    return f"{v:,.2f}".rstrip("0").rstrip(".").replace(",","#").replace(".",",").replace("#",".")
# 1) tum gostergeler, son yil
fig,axs=plt.subplots(5,3,figsize=(16,18),dpi=130)
for ax,k in zip(axs.flat,keys):
    s,y,ad,b=son(k); bars=ax.bar(C,s.values,color=col)
    ax.bar_label(bars,labels=[tr(v) for v in s.values],fontsize=8,padding=2)
    ax.set_title(f"{ad.strip()}\n({b}, {y})",fontsize=10,fontweight="bold")
    ax.set_yticks([]); ax.spines[["top","right","left"]].set_visible(False); ax.margins(y=.14); ax.tick_params(axis="x",labelsize=9)
    if s.min()<0: ax.axhline(0,color="#555",lw=.8)
for ax in axs.flat[len(keys):]: ax.axis("off")
fig.suptitle("6 ilin genel görünümü: her göstergenin son yılı (TÜİK İl Göstergeleri)",fontsize=17,fontweight="bold")
fig.tight_layout(rect=(0,0,1,.975),h_pad=2.5); fig.savefig("grafikler/genel_ozet.png"); plt.close(fig)
# 2) isi haritasi: her gostergede iller arasi goreli konum
M=[];L=[];T=[]
for k in keys:
    s,y,ad,b=son(k); r=s.max()-s.min(); M.append(((s-s.min())/r).fillna(0).values if r else [0.5]*6)
    L.append(f"{ad.strip()} ({y})"); T.append([tr(v) for v in s.values])
fig,ax=plt.subplots(figsize=(13.33,9),dpi=140)
ax.imshow(M,cmap="Blues",aspect="auto",vmin=0,vmax=1.25)
ax.set_xticks(range(6),C); ax.xaxis.tick_top(); ax.set_yticks(range(len(L)),L)
for i,row in enumerate(T):
    for j,t in enumerate(row): ax.text(j,i,t,ha="center",va="center",fontsize=9,color="white" if M[i][j]>.7 else "#111")
ax.tick_params(length=0); ax.spines[:].set_visible(False)
ax.set_title("Karşılaştırma tablosu (koyu renk: o göstergede daha yüksek değer, iyi ya da kötü anlamı taşımaz)",fontsize=12,pad=14)
fig.tight_layout(); fig.savefig("grafikler/genel_karsilastirma.png")
