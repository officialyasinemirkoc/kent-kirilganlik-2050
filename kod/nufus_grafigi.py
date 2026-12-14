import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter
df=pd.read_csv("data/tuik_tum_gostergeler.csv")
p=df[df.gosterge_kodu=="nufus"].pivot(index="yil",columns="il",values="deger")
col={"İstanbul":"#2a78d6","Ankara":"#eb6834","İzmir":"#1baa7a","Erzurum":"#7b5cd6","Yozgat":"#c79200","Kilis":"#d6456f"}
def f(v): return f"{v/1e6:.2f} milyon".replace(".",",") if v>=1e6 else f"{v/1e3:.0f} bin"
fig,ax=plt.subplots(figsize=(12,6.75),dpi=160)
for il,c in col.items():
    ax.plot(p.index,p[il],color=c,lw=2.4,marker="o",ms=3.5)
    ax.annotate(f"{il}  {f(p[il].iloc[-1])}",(p.index[-1],p[il].iloc[-1]),xytext=(10,0),textcoords="offset points",va="center",color=c,fontsize=11,fontweight="bold")
ax.set_yscale("log"); ax.set_ylim(1e5,2.2e7)
ax.yaxis.set_major_locator(FixedLocator([1e5,2.5e5,5e5,1e6,2.5e6,5e6,1e7,2e7]))
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_: f"{v/1e6:g} mn".replace(".",",") if v>=1e6 else f"{v/1e3:g} bin"))
ax.yaxis.set_minor_formatter(NullFormatter())
ax.set_xticks(range(2007,2026,2)); ax.grid(axis="y",alpha=.3); ax.spines[["top","right"]].set_visible(False)
ax.set_title("Toplam nüfus, 2007–2025 (logaritmik ölçek)",loc="left",fontsize=16,fontweight="bold")
fig.text(.01,.012,"Kaynak: TÜİK İl Göstergeleri, erişim 14.12.2026",fontsize=9,color="#555")
fig.subplots_adjust(left=.075,right=.81,top=.92,bottom=.09)
fig.savefig("grafikler/nufus_cizgi_grafigi.png")
