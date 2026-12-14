"""İklime Dirençli Şehirler: gelecek kırılganlık simülasyonu.

Simülasyon yalnızca depodaki verileri kullanır (data/tuik_tum_gostergeler.csv ve
data/iklim_il_yillik.csv). Kullanıcı veri girmez; her göstergenin gelecekteki değeri
kendi zaman serisinin eğiliminden hesaplanır.

Çalıştırma (depo ana klasöründe): streamlit run prototip/app.py
"""
from pathlib import Path

import folium
import numpy as np
import pandas as pd
import streamlit as st
from folium.plugins import HeatMap
from streamlit_folium import st_folium

KOK = Path(__file__).resolve().parents[1]
KONUM = {"İstanbul": (41.01, 28.98), "Ankara": (39.93, 32.86), "İzmir": (38.42, 27.14),
         "Erzurum": (39.90, 41.27), "Yozgat": (39.82, 34.81), "Kilis": (36.72, 37.12)}
ILLER = list(KONUM)
BAZ_YIL = 2025
SON_YIL = 2050
EGILIM_PENCERESI = 8  # eğilim, her göstergenin son 8 yıllık verisinden hesaplanır (eski sıçramalar eğilimi bozmasın)

# Projeksiyonu yapılan TÜİK göstergeleri ve geçerli aralıkları
YUZDE = ["atik_hizmeti", "atiksu_aritma", "kanalizasyon", "su_aritma", "yasli_oran"]
POZITIF = ["nufus", "yogunluk", "yatak", "otomobil", "tarim_alani", "elektrik_kisi"]

# Skor bileşenleri: ad -> (açıklama, varsayılan ağırlık, öneri)
BILESEN = {
    "isinma": ("Isınma (°C)", 15, "Gölgeli yürüme yolları, ağaçlandırma ve serinleme noktaları planlayın."),
    "asiri_yagis": ("Aşırı yağışlı gün", 10, "Yağmur suyu hattını kontrol edin; yağmur bahçesi ve geçirgen zemin uygulayın."),
    "yogunluk": ("Nüfus yoğunluğu", 10, "Yoğun mahallelerde açık alanı koruyun ve afet toplanma alanlarını gözden geçirin."),
    "yasli": ("Yaşlı oranı", 10, "Sıcak dalgası için yaşlılara yönelik erken uyarı ve destek hattı kurun."),
    "atiksu_eksik": ("Atıksu arıtma açığı", 10, "Atıksu arıtma kapasitesini öncelikli yatırıma alın."),
    "su_eksik": ("İçme suyu arıtma açığı", 5, "İçme suyu arıtma kapsamını genişletin."),
    "yatak_eksik": ("Hastane yatağı açığı", 10, "Sıcak ve sel dönemleri için sağlık kapasitesi planı hazırlayın."),
    "sel_kirlilik": ("Yağış × atık altyapısı (etkileşim)", 15,
                     "Aşırı yağışta taşan atıksu ve toplanmayan atık için kanalizasyon ve atık toplamayı birlikte güçlendirin."),
    "su_stresi": ("Kişi başı yağış azlığı (etkileşim)", 15,
                  "Su kayıplarını azaltın, yağmur suyu hasadı ve atıksu geri kazanımı planlayın."),
}


# ---------------------------------------------------------------- veri ve eğilim
def theil_sen(x, y):
    """Aykırı değerlere dayanıklı doğrusal eğilim: (eğim, kesişim)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 2:
        return 0.0, float(y[-1]) if len(y) else np.nan
    i, j = np.triu_indices(len(x), 1)
    dx = x[j] - x[i]
    egim = float(np.median((y[j] - y[i])[dx != 0] / dx[dx != 0]))
    return egim, float(np.median(y - egim * x))


@st.cache_data
def veri_oku():
    t = pd.read_csv(KOK / "data" / "tuik_tum_gostergeler.csv").dropna(subset=["gosterge_kodu", "deger"])
    iklim = pd.read_csv(KOK / "data" / "iklim_il_yillik.csv")
    return t, iklim


@st.cache_data
def egilimler(t, iklim):
    """Her il ve gösterge için son değer, son yıl ve yıllık eğim."""
    kayit = []
    for (il, kod), g in t.groupby(["il", "gosterge_kodu"]):
        g = g.sort_values("yil")
        g = g[g.yil > g.yil.max() - EGILIM_PENCERESI]
        egim, _ = theil_sen(g.yil, g.deger)
        kayit.append({"il": il, "kod": kod, "son_yil": int(g.yil.max()),
                      "son_deger": float(g.deger.iloc[-1]), "egim": egim, "n": len(g)})
    # İklim: 1996-2025 serisinin tamamından eğilim (30 yıl)
    for il, g in iklim.groupby("il"):
        for kod in ["sicaklik_c", "yagis_mm", "asiri_yagis_gun"]:
            egim, _ = theil_sen(g.yil, g[kod])
            kayit.append({"il": il, "kod": kod, "son_yil": 2020.5,  # 2016-2025 ortalamasının ortası
                          "son_deger": float(g[g.yil.between(2016, 2025)][kod].mean()),
                          "egim": egim, "n": len(g)})
    e = pd.DataFrame(kayit).set_index(["il", "kod"])
    ilk = iklim[iklim.yil.between(1996, 2005)].groupby("il").sicaklik_c.mean()
    return e, ilk


def projeksiyon(e, ilk, yil):
    """Göstergelerin `yil` yılındaki eğilim değerleri."""
    d = pd.DataFrame(index=ILLER)
    for kod in YUZDE + POZITIF + ["sicaklik_c", "yagis_mm", "asiri_yagis_gun"]:
        r = e.xs(kod, level="kod").reindex(ILLER)
        # Son ölçümden sonraki yıllar eğilimle doldurulur (ör. 2022'de biten atıksu verisi 2025'e taşınır)
        deger = r.son_deger + r.egim * (yil - r.son_yil).clip(lower=0)
        if kod in YUZDE:
            deger = deger.clip(0, 100)
        else:
            deger = deger.clip(lower=0)
        d[kod] = deger
    d["yogunluk"] = d.yogunluk.clip(lower=1)
    return turet(d, ilk)


def turet(d, ilk):
    """Skor girdilerini ve iki etkileşim göstergesini türetir."""
    d["isinma"] = d.sicaklik_c - ilk.reindex(d.index)
    d["asiri_yagis"] = d.asiri_yagis_gun
    d["yasli"] = d.yasli_oran
    d["atiksu_eksik"] = 100 - d.atiksu_aritma
    d["su_eksik"] = 100 - d.su_aritma
    d["kanal_eksik"] = 100 - d.kanalizasyon
    d["atik_eksik"] = 100 - d.atik_hizmeti
    # Atık altyapısı açığı: atıksu arıtma, kanalizasyon ve atık toplama açıklarının ortalaması (0-100)
    d["atik_altyapi_acigi"] = d[["atiksu_eksik", "kanal_eksik", "atik_eksik"]].mean(axis=1)
    # Kişi başı yağış (m³/kişi/yıl) = yağış (mm) × il alanı / nüfus = yağış_mm × 1000 / yoğunluk
    d["kisi_basi_yagis"] = d.yagis_mm * 1000 / d.yogunluk
    return d


def olcekle(x, alt, ust):
    return (100 * (x - alt) / (ust - alt)).clip(0, 100) if ust > alt else x * 0


def puanla(d, sinir, agirlik):
    """Her bileşeni 0-100'e çevirir ve ağırlıklı ortalama alır.
    Ölçek sınırları bugünden SON_YIL'a kadar tüm yılların ortak min-maks değeridir;
    bu sayede farklı yılların skorları birbiriyle karşılaştırılabilir."""
    p = pd.DataFrame(index=d.index)
    for k in ["isinma", "asiri_yagis", "yasli"]:
        p[k] = olcekle(d[k], *sinir[k])
    p["yogunluk"] = olcekle(np.log(d.yogunluk), *sinir["log_yogunluk"])
    p["atiksu_eksik"] = d.atiksu_eksik
    p["su_eksik"] = d.su_eksik
    alt, ust = sinir["yatak"]
    p["yatak_eksik"] = (100 * (ust - d.yatak) / (ust - alt)).clip(0, 100)
    # Etkileşim 1: aşırı yağış ancak atık altyapısı eksikse kirlilik/taşkın riskine dönüşür
    p["sel_kirlilik"] = p.asiri_yagis * d.atik_altyapi_acigi / 100
    p["sel_kirlilik"] = olcekle(p.sel_kirlilik, *sinir["sel_kirlilik"])
    # Etkileşim 2: yağış azalır ve nüfus yoğunlaşırsa kişi başına düşen su azalır
    alt, ust = sinir["log_kisi_basi_yagis"]
    p["su_stresi"] = (100 * (ust - np.log(d.kisi_basi_yagis)) / (ust - alt)).clip(0, 100)
    w = pd.Series(agirlik)
    katki = p[w.index] * w / max(w.sum(), 1)
    return katki.sum(axis=1), p, katki


def sinirlar(tum):
    """Tüm yılların birleşik verisinden ölçek sınırları."""
    s = {k: (tum[k].min(), tum[k].max()) for k in ["isinma", "asiri_yagis", "yasli", "yatak"]}
    s["log_yogunluk"] = (np.log(tum.yogunluk).min(), np.log(tum.yogunluk).max())
    s["log_kisi_basi_yagis"] = (np.log(tum.kisi_basi_yagis).min(), np.log(tum.kisi_basi_yagis).max())
    ham = (olcekle(tum.asiri_yagis, *s["asiri_yagis"]) * tum.atik_altyapi_acigi / 100)
    s["sel_kirlilik"] = (ham.min(), ham.max())
    return s


def renk(s):
    return "#c0392b" if s >= 50 else "#e67e22" if s >= 35 else "#27ae60"


# ---------------------------------------------------------------- arayüz
st.set_page_config(page_title="İklim Kırılganlık Simülasyonu", layout="wide")
st.title("İklime Dirençli Şehirler: Gelecek Kırılganlık Simülasyonu")
st.caption("6 il. Yalnızca depodaki TÜİK il göstergeleri ve Open-Meteo (ERA5) iklim verisi kullanılır; "
           "dışarıdan veri girilmez. Gelecek değerler her göstergenin kendi eğiliminden hesaplanır. "
           "Skor bir ölçüm değil, göreli bir öncelik puanıdır.")

t, iklim = veri_oku()
e, ilk = egilimler(t, iklim)
yillar = list(range(BAZ_YIL, SON_YIL + 1))
proj = {y: projeksiyon(e, ilk, y) for y in yillar}
sinir = sinirlar(pd.concat(proj.values()))

with st.sidebar:
    st.header("Simülasyon")
    hedef = st.slider("Hedef yıl", BAZ_YIL + 1, SON_YIL, 2035)
    st.caption(f"Eğilim penceresi: her göstergenin son {EGILIM_PENCERESI} yıllık verisi "
               "(iklimde 1996-2025). Yöntem: Theil-Sen eğimi.")
    with st.expander("Skor ağırlıkları"):
        agirlik = {k: st.slider(v[0], 0, 40, v[1], 5) for k, v in BILESEN.items()}

skor0, puan0, katki0 = puanla(proj[BAZ_YIL], sinir, agirlik)
skor, puan, katki = puanla(proj[hedef], sinir, agirlik)
seri = pd.DataFrame({y: puanla(proj[y], sinir, agirlik)[0] for y in yillar}).T

sol, sag = st.columns([3, 2])
with sol:
    isi = st.radio("Isı katmanı", [f"{hedef} risk skoru", "Skor değişimi", "Isınma"], horizontal=True)
    deger = {f"{hedef} risk skoru": skor, "Skor değişimi": skor - skor0, "Isınma": proj[hedef].isinma}[isi]
    harita = folium.Map(location=[39.2, 34.0], zoom_start=6, tiles="OpenStreetMap")
    enbuyuk = max(float(deger.max()), 1e-9)
    HeatMap([[*KONUM[i], float(max(deger[i], 0) / enbuyuk)] for i in KONUM], radius=45, blur=35).add_to(harita)
    for il, xy in KONUM.items():
        folium.CircleMarker(xy, radius=14, color=renk(skor[il]), fill=True, fill_opacity=0.9,
                            tooltip=il).add_to(harita)
    tik = st_folium(harita, height=480, use_container_width=True, key="harita")
    st.caption(f"Renk {hedef} skoruna göredir: kırmızı 50+, turuncu 35-49, yeşil 35 altı. Konumlar il merkezidir.")

tiklanan = (tik or {}).get("last_object_clicked_tooltip")
with sag:
    if tiklanan in KONUM and tiklanan != st.session_state.get("son_tik"):
        st.session_state["son_tik"] = tiklanan
        st.session_state["il"] = tiklanan
    il = st.selectbox("İl", ILLER, key="il")
    st.metric(f"{il}: {hedef} risk skoru (0-100)", f"{skor[il]:.0f}",
              delta=f"{skor[il] - skor0[il]:+.1f} ({BAZ_YIL}'e göre)", delta_color="inverse")
    st.subheader(f"{hedef} için öncelikli eylemler")
    sirali = katki.loc[il].sort_values(ascending=False)
    uyarilar = [k for k in sirali.index if puan.loc[il, k] >= 50 and sirali[k] > 0]
    for k in uyarilar[:3]:
        st.warning(f"**{BILESEN[k][0]}** yüksek ({puan.loc[il, k]:.0f}/100). {BILESEN[k][2]}")
    if not uyarilar:
        st.success("Hiçbir bileşen uyarı eşiğini (50/100) aşmıyor.")
    st.caption("Skora katkı (puan)")
    st.bar_chart(sirali.rename(index=lambda k: BILESEN[k][0]), horizontal=True)

st.subheader(f"Kırılganlık sıralaması: {BAZ_YIL} → {hedef}")
sira0 = skor0.rank(ascending=False, method="first").astype(int)
sira = skor.rank(ascending=False, method="first").astype(int)
tablo = pd.DataFrame({
    f"{BAZ_YIL} skoru": skor0, f"{hedef} skoru": skor, "Değişim": skor - skor0,
    "Sıra değişimi": (sira0 - sira).map(lambda x: f"▲{x}" if x > 0 else f"▼{-x}" if x < 0 else "–"),
    "En hızlı kötüleşen": (katki - katki0).apply(lambda r: BILESEN[r.idxmax()][0] if r.max() > 0.5 else "–", axis=1),
    "En büyük sorun": katki.idxmax(axis=1).map(lambda k: BILESEN[k][0]),
}).sort_values(f"{hedef} skoru", ascending=False)
tablo.insert(0, "Sıra", range(1, len(tablo) + 1))
st.dataframe(tablo.round(1), width="stretch")

st.caption(f"Risk skorunun yıllara göre seyri ({BAZ_YIL}-{SON_YIL})")
st.line_chart(seri)

st.subheader(f"{il}: göstergeler birbirini nasıl etkiliyor?")
b, h = proj[BAZ_YIL].loc[il], proj[hedef].loc[il]
etk = pd.DataFrame({
    "Gösterge": ["Aşırı yağışlı gün (yıl)", "Yıllık yağış (mm)", "Nüfus yoğunluğu (kişi/km²)",
                 "Atıksu arıtma (%)", "Kanalizasyon (%)", "Atık hizmeti (%)",
                 "Atık altyapısı açığı (%)", "Kişi başı yağış (m³/yıl)"],
    str(BAZ_YIL): [b.asiri_yagis, b.yagis_mm, b.yogunluk, b.atiksu_aritma, b.kanalizasyon,
                   b.atik_hizmeti, b.atik_altyapi_acigi, b.kisi_basi_yagis],
    str(hedef): [h.asiri_yagis, h.yagis_mm, h.yogunluk, h.atiksu_aritma, h.kanalizasyon,
                 h.atik_hizmeti, h.atik_altyapi_acigi, h.kisi_basi_yagis],
}).set_index("Gösterge")
etk["Değişim"] = etk[str(hedef)] - etk[str(BAZ_YIL)]
a, c = st.columns([3, 2])
a.dataframe(etk.round(1), width="stretch")
with c:
    yon = lambda x: "artıyor" if x > 0.05 else "azalıyor" if x < -0.05 else "değişmiyor"
    st.markdown(
        f"- **Yağış × atık altyapısı:** Aşırı yağışlı gün sayısı {yon(h.asiri_yagis - b.asiri_yagis)}, "
        f"atık altyapısı açığı {yon(h.atik_altyapi_acigi - b.atik_altyapi_acigi)}. "
        f"Etkileşim puanı {puan0.loc[il, 'sel_kirlilik']:.0f} → {puan.loc[il, 'sel_kirlilik']:.0f}.\n"
        f"- **Yağış × nüfus:** Yıllık yağış {yon(h.yagis_mm - b.yagis_mm)}, yoğunluk "
        f"{yon(h.yogunluk - b.yogunluk)}; kişi başı yağış {b.kisi_basi_yagis:,.0f} → "
        f"{h.kisi_basi_yagis:,.0f} m³. Su stresi puanı {puan0.loc[il, 'su_stresi']:.0f} → "
        f"{puan.loc[il, 'su_stresi']:.0f}."
    )

st.subheader(f"{il}: 30 yıllık iklim ve eğilimin {hedef}'e uzatılması")
g = iklim[iklim.il == il].set_index("yil")
uzat = pd.Index(range(int(g.index.min()), hedef + 1), name="yil")
cizgi = {}
for kod in ["sicaklik_c", "yagis_mm"]:
    egim, kes = theil_sen(g.index, g[kod])
    cizgi[kod] = pd.DataFrame({"Gözlem": g[kod].reindex(uzat), "Eğilim": kes + egim * uzat.values}, index=uzat)
a, c = st.columns(2)
a.caption("Yıllık ortalama sıcaklık (°C)")
a.line_chart(cizgi["sicaklik_c"])
c.caption("Yıllık toplam yağış (mm)")
c.line_chart(cizgi["yagis_mm"])

with st.expander("Yöntem ve sınırlılıklar"):
    st.markdown(f"""
- **Veri:** Yalnızca depodaki `data/tuik_tum_gostergeler.csv` ve `data/iklim_il_yillik.csv`. Kullanıcı veri girmez.
- **Gelecek değerler:** Her il ve gösterge için son {EGILIM_PENCERESI} yıllık verinin Theil-Sen eğimi (aykırı yıllara dayanıklı doğrusal eğilim) son ölçülen değere eklenir. Göstergelerin son yılı farklı olduğu için her biri kendi son yılından ileri taşınır. Yüzdeler 0-100 arasında sınırlanır.
- **İklim:** 1996-2025 eğilimi. Isınma: hedef yıl sıcaklığı eksi 1996-2005 ortalaması. Aşırı yağışlı gün: günlük 20 mm ve üzeri.
- **Etkileşim 1, yağış × atık altyapısı:** Aşırı yağış puanı × (atıksu arıtma, kanalizasyon ve atık hizmeti açıklarının ortalaması). Aşırı yağış, ancak atık altyapısı eksikse kirlilik ve taşkın riskine dönüşür.
- **Etkileşim 2, kişi başı yağış:** yağış (mm) × 1000 / nüfus yoğunluğu = kişi başına düşen yıllık yağış hacmi (m³). Yağış azalıp nüfus arttıkça düşer.
- **Ölçek:** Bileşenler {BAZ_YIL}-{SON_YIL} arasındaki tüm yılların 6 il içindeki min-maks değerine göre 0-100'e çevrilir; yıllar arası karşılaştırılabilir. Ağırlıkları takım belirlemiştir.
- **Sınırlılıklar:** Doğrusal eğilim bir tahmin değil, "bugünkü gidişat sürerse" senaryosudur. Yatırım kararları, iklim modelleri (SSP senaryoları) ve ani değişimler hesaba katılmaz. Ankara atıksu arıtmadaki 2020 sonrası düşüş doğrulanmadığı için Ankara'nın atıksu eğilimi temkinli okunmalıdır. Sadece 6 il olduğu için göstergeler arası ilişkiler nedensellik olarak yorumlanmamalıdır. İklim verisi il merkezindeki tek noktanın yeniden analiz verisidir.
""")

# ---------------------------------------------------------------- küresel hedefler
st.subheader("Küresel iklim hedefleriyle karşılaştırma: 2030 ve 2050")
st.markdown("""
- **Paris Anlaşması:** Küresel ısınmayı sanayi öncesine göre 2 °C'nin oldukça altında tutmak ve 1,5 °C ile sınırlamaya çalışmak.
- **IPCC (AR6):** 1,5 °C ile uyumlu yollarda küresel sera gazı emisyonları 2030'a kadar 2019'a göre %43 azalır; CO₂ emisyonları 2050 civarında net sıfıra iner.
- **BM Sürdürülebilir Kalkınma Amaçları (2030):** SKA 6.1 herkes için güvenli içme suyu; SKA 6.3 arıtılmamış atıksu oranını yarıya indirmek; SKA 11.6 kentlerin çevresel etkisini atık yönetimine özel önem vererek azaltmak.
- **Türkiye:** 2030'da referans senaryoya göre %41 emisyon azaltımı; 2035'te toplam emisyonu 643 Mt CO₂e ile sınırlamak (İkinci Ulusal Katkı Beyanı, Kasım 2025); 2053'te net sıfır (İklim Kanunu No. 7552, Temmuz 2025).
""")
a16 = t[(t.gosterge_kodu == "atiksu_aritma") & (t.yil == 2016)].set_index("il").deger.reindex(ILLER)
ska63 = 100 - (100 - a16) / 2  # 2016'daki arıtılmayan payın yarıya inmesi
isaret = lambda ok: "✓" if ok else "✗"
for yil in (2030, 2050):
    d = proj[yil]
    hedef_atiksu = ska63 if yil == 2030 else pd.Series(100.0, index=ILLER)
    st.caption(f"{yil} ({'SKA hedef yılı' if yil == 2030 else 'net sıfır ufku; SKA hedefi yok, %100 kapsama referans alındı'})")
    st.dataframe(pd.DataFrame({
        "Isınma (°C, 1996-2005'e göre)": d.isinma.round(2).astype(str) + " " + (d.isinma < 1.5).map(isaret),
        "Atıksu arıtma (%)": d.atiksu_aritma.round(1).astype(str) + " " + (d.atiksu_aritma >= hedef_atiksu - 1e-9).map(isaret),
        "Atıksu hedefi (%)": hedef_atiksu.round(1),
        "İçme suyu arıtma (%) / hedef 100": d.su_aritma.round(1).astype(str) + " " + (d.su_aritma >= 99.95).map(isaret),
        "Atık hizmeti (%) / hedef 100": d.atik_hizmeti.round(1).astype(str) + " " + (d.atik_hizmeti >= 99.95).map(isaret),
    }), width="stretch")
st.caption("✓ hedefi karşılıyor, ✗ karşılamıyor. Isınma, il merkezinin 1996-2005 ortalamasına göre yerel ısınmadır; Paris eşikleri ise "
           "sanayi öncesine göre küresel ortalamadır. Yerel ısınma 1996-2005'ten bu yana bile 1,5 °C'yi geçiyorsa, sanayi öncesine göre "
           "toplam ısınma daha da yüksektir. Atıksu oranı TÜİK'in belediye nüfusu kapsama oranıdır, SKA 6.3.1'in akış bazlı tanımı değildir; "
           "yaklaşık bir karşılaştırmadır. SKA 6.3 hedefi, her ilin 2016'daki arıtılmayan payının yarıya inmesi olarak hesaplandı. "
           "Verimizde emisyon olmadığı için emisyon hedefleri illerle doğrudan karşılaştırılamaz.")
