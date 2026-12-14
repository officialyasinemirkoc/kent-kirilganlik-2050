import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullFormatter, MaxNLocator, LogLocator
df=pd.read_csv("data/tuik_secili_11.csv")
col={"İstanbul":"#2a78d6","Ankara":"#eb6834","İzmir":"#1baa7a","Erzurum":"#7b5cd6","Yozgat":"#c79200","Kilis":"#d6456f"}
KEEP=["nufus","yogunluk","nufus_artis","elektrik_kisi","atik_hizmeti","atiksu_aritma","su_sebekesi","su_aritma","otomobil","tarim_alani","yatak"]
LOG={"nufus","yogunluk","tarim_alani"}
def tr(v,d=0):
    return f"{v:,.{d}f}".replace(",","#").replace(".",",").replace("#",".")
for n,k in enumerate(KEEP,1):
    s=df[df.gosterge_kodu==k]; name,unit=s.gosterge.iloc[0],s.birim.iloc[0]
    p=s.pivot(index="yil",columns="il",values="deger")
    dec=2 if k in ("yogunluk","nufus_artis") else 0
    fig,(a,b)=plt.subplots(1,2,figsize=(13.33,6),dpi=144,gridspec_kw={"width_ratios":[1.9,1]})
    for il,c in col.items(): a.plot(p.index,p[il],color=c,lw=2.2,marker="o",ms=3.5,label=il)
    last=p.iloc[-1]; y=p.index[-1]
    order=last[list(col)].sort_values()
    bars=b.barh(order.index,order.values,color=[col[i] for i in order.index])
    b.bar_label(bars,labels=[tr(v,dec) for v in order.values],padding=4,fontsize=10)
    for ax,axis in ((a,a.yaxis),(b,b.xaxis)):
        if k in LOG:
            (ax.set_yscale if ax is a else ax.set_xscale)("log")
            axis.set_minor_formatter(NullFormatter())
        axis.set_major_formatter(FuncFormatter(lambda v,_: tr(v,0)))
        ax.spines[["top","right"]].set_visible(False)
    if unit=="%": a.set_ylim(-3,105); b.set_xlim(0,118)
    elif k in LOG: b.set_xlim(order.min()/2,order.max()*6)
    elif k=="nufus_artis":
        a.axhline(0,color="#555",lw=.8); b.axvline(0,color="#555",lw=.8); lo,hi=order.min(),order.max(); b.set_xlim(lo-7,hi+4)
    else: b.set_xlim(0,order.max()*1.2)
    if k not in LOG: b.xaxis.set_major_locator(MaxNLocator(4))
    else: b.set_xticks([])
    a.xaxis.set_major_locator(MaxNLocator(8,integer=True)); a.grid(axis="y",alpha=.3)
    a.set_title("Yıllara göre"+(" (logaritmik ölçek)" if k in LOG else ""),loc="left",fontsize=12)
    b.set_title(f"Son yıl: {y}"+(" (logaritmik ölçek)" if k in LOG else ""),loc="left",fontsize=12)
    fig.suptitle(f"{name} ({unit})",x=.01,ha="left",fontsize=17,fontweight="bold")
    fig.legend(*a.get_legend_handles_labels(),loc="lower center",ncol=6,frameon=False,bbox_to_anchor=(.5,.035))
    fig.text(.01,.012,"Kaynak: TÜİK İl Göstergeleri, erişim 14.12.2026",fontsize=8.5,color="#555")
    fig.subplots_adjust(left=.07,right=.97,top=.86,bottom=.16,wspace=.22)
    fig.savefig(f"grafikler/{n:02d}_{k}.png"); plt.close(fig)
