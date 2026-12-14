"""İklime Dirençli Şehirler: karar destek prototipi.
Çalıştırma (depo ana klasöründe):  streamlit run prototip/app.py
"""
from pathlib import Path
import folium
import pandas as pd
import streamlit as st
from folium.plugins import HeatMap
from streamlit_folium import st_folium

KOK = Path(__file__).resolve().parents[1]
KONUM = {"İstanbul": (41.01, 28.98), "Ankara": (39.93, 32.86), "İzmir": (38.42, 27.14),
         "Erzurum": (39.90, 41.27), "Yozgat": (39.82, 34.81), "Kilis": (36.72, 37.12)}

# Skor bileşenleri: ad -> (açıklama, varsayılan ağırlık, öneri)
BILESEN = {
    "isinma": ("Isınma (°C)", 20, "Gölgeli yürüme yolları, ağaçlandırma ve serinleme noktaları planlayın."),
    "asiri_yagis": ("Aşırı yağışlı gün", 15, "Yağmur suyu hattını kontrol edin; yağmur bahçesi ve geçirgen zemin uygulayın."),
    "yogunluk": ("Nüfus yoğunluğu", 15, "Yoğun mahallelerde açık alanı koruyun ve afet toplanma alanlarını gözden geçirin."),
    "yasli": ("Yaşlı bağımlılığı", 10, "Sıcak dalgası için yaşlılara yönelik erken uyarı ve destek hattı kurun."),
    "atiksu_eksik": ("Atıksu arıtma açığı", 20, "Atıksu arıtma kapasitesini öncelikli yatırıma alın."),
    "su_eksik": ("İçme suyu arıtma açığı", 10, "İçme suyu arıtma kapsamını genişletin."),
    "yatak_eksik": ("Hastane yatağı açığı", 10, "Sıcak ve sel dönemleri için sağlık kapasitesi planı hazırlayın."),
}


@st.cache_data
def veri_oku():
    t = pd.read_csv(KOK / "data" / "tuik_tum_gostergeler.csv")
    iklim = pd.read_csv(KOK / "data" / "iklim_il_yillik.csv")
    son = t.sort_values("yil").groupby(["il", "gosterge_kodu"]).deger.last().unstack()
    ilk = iklim[iklim.yil.between(1996, 2005)].groupby("il")[["sicaklik_c"]].mean()
    yeni = iklim[iklim.yil.between(2016, 2025)].groupby("il")[["sicaklik_c", "yagis_mm", "asiri_yagis_gun"]].mean()
    d = son.join(yeni)
    d["isinma"] = yeni.sicaklik_c - ilk.sicaklik_c
    d["asiri_yagis"] = d.asiri_yagis_gun
    d["yasli"] = d.yasli_oran
    d["atiksu_eksik"] = 100 - d.atiksu_aritma
    d["su_eksik"] = 100 - d.su_aritma
    return d.loc[list(KONUM)], iklim


def puanla(d, taban, agirlik):
    """Her bileşeni 0-100'e çevirir, ağırlıklı ortalama alır.
    Ölçek sınırları her zaman mevcut durumdan (taban) alınır; senaryo skoru bu yüzden karşılaştırılabilir."""
    p = pd.DataFrame(index=d.index)
    for k in ["isinma", "asiri_yagis", "yogunluk", "yasli"]:
        x, t = d[k], taban[k]
        if k == "yogunluk":
            import numpy as np
            x, t = np.log(x), np.log(t)
        p[k] = (100 * (x - t.min()) / (t.max() - t.min())).clip(0, 100)
    p["atiksu_eksik"] = d.atiksu_eksik  # zaten 0-100 arası yüzde
    p["su_eksik"] = d.su_eksik
    enaz, encok = taban.yatak.min(), taban.yatak.max()
    p["yatak_eksik"] = (100 * (encok - d.yatak) / (encok - enaz)).clip(0, 100)
    w = pd.Series(agirlik)
    katki = p[w.index] * w / max(w.sum(), 1)
    return katki.sum(axis=1), p, katki


def renk(s):
    return "#c0392b" if s >= 50 else "#e67e22" if s >= 35 else "#27ae60"


st.set_page_config(page_title="İklim Karar Destek", layout="wide")
st.title("İklime Dirençli Şehirler: Karar Destek Prototipi")
st.caption("6 il. TÜİK il göstergeleri ve Open-Meteo (ERA5) iklim verisi. Skor bir ölçüm değil, "
           "seçilen ağırlıklara göre göreli bir öncelik puanıdır.")

taban, iklim = veri_oku()

with st.sidebar:
    st.header("Ne olurdu?")
    secim = st.multiselect("Yatırım yapılacak iller", list(KONUM), default=list(KONUM))
    s_atiksu = st.slider("Atıksu arıtma açığını kapat (%)", 0, 100, 0, 10)
    s_su = st.slider("İçme suyu arıtma açığını kapat (%)", 0, 100, 0, 10)
    s_yatak = st.slider("Hastane yatağını artır (%)", 0, 50, 0, 5)
    with st.expander("Skor ağırlıkları"):
        agirlik = {k: st.slider(v[0], 0, 40, v[1], 5) for k, v in BILESEN.items()}

senaryo = taban.copy()
senaryo.loc[secim, "atiksu_eksik"] *= 1 - s_atiksu / 100
senaryo.loc[secim, "su_eksik"] *= 1 - s_su / 100
senaryo.loc[secim, "yatak"] *= 1 + s_yatak / 100

skor0, _, _ = puanla(taban, taban, agirlik)
skor, puan, katki = puanla(senaryo, taban, agirlik)

sol, sag = st.columns([3, 2])
with sol:
    isi = st.radio("Isı katmanı", ["Risk skoru", "Isınma", "Nüfus yoğunluğu"], horizontal=True)
    deger = {"Risk skoru": skor, "Isınma": taban.isinma, "Nüfus yoğunluğu": taban.yogunluk}[isi]
    harita = folium.Map(location=[39.2, 34.0], zoom_start=6, tiles="OpenStreetMap")
    HeatMap([[*KONUM[i], float(max(deger[i], 0) / deger.max())] for i in KONUM], radius=45, blur=35).add_to(harita)
    for il, xy in KONUM.items():
        folium.CircleMarker(xy, radius=14, color=renk(skor[il]), fill=True, fill_opacity=0.9,
                            tooltip=il).add_to(harita)
    tik = st_folium(harita, height=480, use_container_width=True, key="harita")
    st.caption("Noktaya tıklayın. Renk: kırmızı 50+, turuncu 35-49, yeşil 35 altı. Konumlar il merkezidir.")

tiklanan = (tik or {}).get("last_object_clicked_tooltip")
with sag:
    if tiklanan in KONUM and tiklanan != st.session_state.get("son_tik"):
        st.session_state["son_tik"] = tiklanan
        st.session_state["il"] = tiklanan
    il = st.selectbox("İl", list(KONUM), key="il")
    st.metric(f"{il} risk skoru (0-100)", f"{skor[il]:.0f}",
              delta=f"{skor[il] - skor0[il]:+.1f} senaryo etkisi", delta_color="inverse")
    st.subheader("Öncelikli eylemler")
    sirali = katki.loc[il].sort_values(ascending=False)
    uyarilar = [k for k in sirali.index if puan.loc[il, k] >= 50 and sirali[k] > 0]
    for k in uyarilar[:3]:
        st.warning(f"**{BILESEN[k][0]}** yüksek ({puan.loc[il, k]:.0f}/100). {BILESEN[k][2]}")
    if not uyarilar:
        st.success("Hiçbir bileşen uyarı eşiğini (50/100) aşmıyor.")
    st.caption("Skora katkı (puan)")
    st.bar_chart(sirali.rename(index=lambda k: BILESEN[k][0]), horizontal=True)

st.subheader("Müdahale önceliği")
tablo = pd.DataFrame({"Mevcut skor": skor0, "Senaryo skoru": skor, "Değişim": skor - skor0,
                      "En büyük sorun": katki.idxmax(axis=1).map(lambda k: BILESEN[k][0])})
tablo = tablo.sort_values("Senaryo skoru", ascending=False)
tablo.insert(0, "Sıra", range(1, len(tablo) + 1))
st.dataframe(tablo.round(1), width="stretch")

st.subheader(f"{il}: 30 yıllık iklim")
g = iklim[iklim.il == il].set_index("yil")
a, b = st.columns(2)
a.caption("Yıllık ortalama sıcaklık (°C)")
a.line_chart(g.sicaklik_c)
b.caption("Yıllık toplam yağış (mm)")
b.bar_chart(g.yagis_mm)

with st.expander("Yöntem ve sınırlılıklar"):
    st.markdown("""
- **Isınma:** 2016-2025 ortalaması eksi 1996-2005 ortalaması. **Aşırı yağışlı gün:** günlük 20 mm ve üzeri, 2016-2025 yıllık ortalaması.
- İklim verisi il merkezindeki tek noktanın yeniden analiz (model) verisidir; istasyon ölçümü değildir.
- Isınma, yağış, yoğunluk, yaşlı oranı ve yatak 6 il arasında göreli ölçeklenir. Ağırlıkları takım belirlemiştir.
- Senaryolar skor formülündeki girdileri değiştirir; sel riski, sıcaklık veya emisyon tahmini yapmaz.
- Sera gazı ve atık sahası konumu verisi yoktur, bu yüzden modele alınmamıştır.
""")
