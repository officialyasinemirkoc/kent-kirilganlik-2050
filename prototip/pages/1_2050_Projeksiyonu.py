"""2050'ye iklim projeksiyonu ve toplam kırılganlık analizi.

Ana uygulamanın yanında ikinci sayfa olarak açılır (streamlit run prototip/app.py).
Veri: data/iklim_model_donem.csv (Open-Meteo Climate API, CMIP6 HighResMIP, 2 model, dönem ortalamaları)
ve data/tuik_tum_gostergeler.csv.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

KOK = Path(__file__).resolve().parents[2]
BAZ = "2016-2025"
DONEMLER = ["2031-2040", "2041-2050"]
IKLIM = {
    "tmax": "Ortalama günlük en yüksek sıcaklık (°C)",
    "sicak_gun": "Aşırı sıcak gün (35 °C ve üzeri, gün/yıl)",
    "tropik_gece": "Sıcak gece (20 °C ve üzeri, gün/yıl)",
    "yagis_mm": "Yıllık toplam yağış (mm)",
    "asiri_yagis_gun": "Aşırı yağışlı gün (20 mm ve üzeri, gün/yıl)",
    "max_gunluk_mm": "Yılın en yağışlı günü (mm)",
}

st.set_page_config(page_title="2050 Projeksiyonu", layout="wide")


@st.cache_data
def oku():
    m = pd.read_csv(KOK / "data" / "iklim_model_donem.csv")
    t = pd.read_csv(KOK / "data" / "tuik_tum_gostergeler.csv").dropna(subset=["deger"])
    son = t.sort_values("yil").groupby(["il", "gosterge_kodu"]).deger.last().unstack()
    return m, son


def donem_ort(m, donem):
    """Her model ve il için dönem ortalaması."""
    return m[m.donem == donem].set_index(["model", "il"])[list(IKLIM)]


def olcek(x, alt, ust):
    return ((x - alt) / (ust - alt) * 100).clip(0, 100) if ust > alt else x * 0


m, son = oku()
baz_m = donem_ort(m, BAZ)
baz = baz_m.groupby("il").mean()

st.title("2050'ye Doğru: Sıcaklık, Yağış ve Kırılganlık")
st.caption("İki iklim modelinin ortalaması. Modeller yüksek emisyon senaryosuna (RCP8.5'e yakın) "
           "göre çalışır; bu kötümser bir gidişattır, kesin tahmin değildir.")

with st.sidebar:
    donem = st.radio("Gelecek dönem", DONEMLER, index=1)
    st.header("Ne olurdu?")
    s_yatak = st.slider("Hastane yatağını artır (%)", 0, 50, 0, 5)
    s_atiksu = st.slider("Atıksu arıtma açığını kapat (%)", 0, 100, 0, 10)
    s_kanal = st.slider("Kanalizasyon açığını kapat (%)", 0, 100, 0, 10)

gel_m = donem_ort(m, donem)
gel = gel_m.groupby("il").mean()
fark_m = gel_m - baz_m

senaryo = son.copy()
senaryo["yatak"] *= 1 + s_yatak / 100
senaryo["atiksu_aritma"] += (100 - senaryo.atiksu_aritma) * s_atiksu / 100
senaryo["kanalizasyon"] += (100 - senaryo.kanalizasyon) * s_kanal / 100

# ------------------------------------------------ kırılganlık
TUM = [baz] + [donem_ort(m, d).groupby("il").mean() for d in DONEMLER]
SINIR = {k: (min(d[k].min() for d in TUM), max(d[k].max() for d in TUM))
         for k in ["sicak_gun", "tropik_gece", "asiri_yagis_gun"]}


def bilesenler(iklim, sosyal):
    """Tehlike, maruziyet ve uyum kapasitesi (hepsi 0-100)."""
    b = pd.DataFrame(index=iklim.index)
    b["Tehlike"] = sum(olcek(iklim[k], *SINIR[k]) for k in SINIR) / len(SINIR)
    yog = np.log(son.yogunluk)
    b["Maruziyet"] = (olcek(yog, yog.min(), yog.max())
                      + olcek(son.yasli_oran, son.yasli_oran.min(), son.yasli_oran.max())) / 2
    yatak = olcek(sosyal.yatak, son.yatak.min(), son.yatak.max())
    b["Uyum kapasitesi"] = (yatak + sosyal.atiksu_aritma + sosyal.kanalizasyon) / 3
    b["Kırılganlık"] = 0.4 * b.Tehlike + 0.3 * b.Maruziyet + 0.3 * (100 - b["Uyum kapasitesi"])
    return b


k0 = bilesenler(baz, son)
k1 = bilesenler(gel, senaryo)

st.subheader(f"Toplam kırılganlık: bugün → {donem}")
tablo = pd.DataFrame({
    "Bugün": k0["Kırılganlık"], donem: k1["Kırılganlık"],
    "Değişim": k1["Kırılganlık"] - k0["Kırılganlık"],
    "Tehlike": k1.Tehlike, "Maruziyet": k1.Maruziyet,
    "Uyum kapasitesi (dirençlilik)": k1["Uyum kapasitesi"],
}).sort_values(donem, ascending=False)
st.dataframe(tablo.round(1), width="stretch")
st.bar_chart(tablo[["Bugün", donem]], stack=False)

il = st.selectbox("İl", list(tablo.index))

st.subheader(f"{il}: iklim nasıl değişiyor?")
satirlar = []
for kod, ad in IKLIM.items():
    d = fark_m.xs(il, level="il")[kod]
    satirlar.append({"Gösterge": ad, "Bugün (2016-2025)": baz.loc[il, kod], donem: gel.loc[il, kod],
                     "Değişim": d.mean(), "En düşük model": d.min(), "En yüksek model": d.max()})
st.dataframe(pd.DataFrame(satirlar).set_index("Gösterge").round(1), width="stretch")
st.caption("En düşük ve en yüksek model sütunlarının işareti farklıysa modeller artış mı azalış mı "
           "olacağı konusunda anlaşamıyor demektir.")

seri = m[m.il == il].groupby("donem")[list(IKLIM)].mean()
a, b, c = st.columns(3)
for kutu, kod in [(a, "sicak_gun"), (b, "yagis_mm"), (c, "asiri_yagis_gun")]:
    kutu.caption(IKLIM[kod])
    kutu.bar_chart(seri[kod])

st.subheader(f"{il}: bu değişim ne anlama geliyor?")
s, y = senaryo.loc[il], gel.loc[il]
d_sicak = y.sicak_gun - baz.loc[il, "sicak_gun"]
d_gece = y.tropik_gece - baz.loc[il, "tropik_gece"]
d_sel = y.asiri_yagis_gun - baz.loc[il, "asiri_yagis_gun"]

yon = lambda x, birim: (f"{abs(x):.1f} {birim} artıyor" if x >= 0.5 else
                        f"{abs(x):.1f} {birim} azalıyor" if x <= -0.5 else "belirgin değişmiyor")

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("**Sıcak ve yaşlılar**")
    st.write(f"Aşırı sıcak gün sayısı {yon(d_sicak, 'gün')}, sıcak gece sayısı {yon(d_gece, 'gün')}. "
             f"Yaşlı bağımlılık oranı %{s.yasli_oran:.1f} (çalışma çağındaki 100 kişiye düşen 65+ kişi).")
    if d_sicak >= 0.5 or d_gece >= 0.5:
        st.info("Yaşlılar için sıcak uyarı hattı, serinleme merkezleri ve evde takip planlayın.")
with c2:
    st.markdown("**Sel ve taşkın**")
    st.write(f"Aşırı yağışlı gün sayısı {yon(d_sel, 'gün')}. Atıksu arıtma %{s.atiksu_aritma:.0f}, "
             f"kanalizasyon %{s.kanalizasyon:.0f}.")
    if d_sel >= 0.5 or s.atiksu_aritma < 80:
        st.info("Yağmur suyu hattını ayırın, geçirgen zemin ve yeşil alanla beton yüzeyi azaltın.")
with c3:
    st.markdown("**Hastane kapasitesi**")
    ort = son.yatak.mean()
    st.write(f"100 bin kişiye {s.yatak:.0f} yatak. 6 il ortalaması {ort:.0f}.")
    if s.yatak < ort and d_sicak >= 0.5:
        st.warning("Kapasite ortalamanın altında ve sıcak günler artıyor: yeterliliği incelenmeli.")
    else:
        st.info("Yeterlilik için yatak doluluk ve acil başvuru verisi gerekir; bu veri projede yok.")

with st.expander("Yöntem ve sınırlılıklar"):
    st.markdown("""
- **İklim:** Open-Meteo Climate API (CC BY 4.0), CMIP6 HighResMIP: EC_Earth3P_HR ve MRI_AGCM3_2_S (EC_Earth'te 2050 yılı eksik). İl merkezindeki tek nokta. "Bugün" de aynı modellerden hesaplanır; böylece model sapması değişime daha az yansır. Mutlak sıcak gün sayıları ölçümlerden farklı olabilir.
- **Kırılganlık:** 0,4 × tehlike + 0,3 × maruziyet + 0,3 × (100 − uyum kapasitesi). Ağırlıkları takım belirlemiştir.
- **Tehlike:** aşırı sıcak gün, sıcak gece, aşırı yağışlı gün. **Maruziyet:** nüfus yoğunluğu, yaşlı bağımlılık oranı. **Uyum kapasitesi:** hastane yatağı, atıksu arıtma, kanalizasyon.
- Maruziyet ve kapasite TÜİK'in son değerleridir; geleceğe taşınmaz. Skorlar yalnızca bu 6 il arasında görelidir.
- Sel için arazi yüksekliği ve drenaj verisi yoktur; bu bir taşkın haritası değildir.
""")
