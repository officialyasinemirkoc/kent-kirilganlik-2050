# Genç Klimatologlar: İklime Dirençli Şehirler

İklim Verisinden Akıllı Çözümlere Öğrenci Hackathonu (14 Aralık 2026). Tematik alan: TA-3.

İstanbul, Ankara, İzmir, Erzurum, Yozgat ve Kilis'i TÜİK il göstergeleri ve 30 yıllık iklim verisiyle karşılaştırıyoruz.

## Problem ve çözüm

**Araştırma sorusu:** Elimizde bulunan farklı veri setlerine bağlı olarak seçilen şehirlerin iklime karşı olan kırılganlıklarının  analizi

Alt sorular:
- Aşırı yağışlı gün sayısı artarken atık altyapısı açığı olan iller hangileri? (Aşırı yağış, ancak atıksu arıtma, kanalizasyon ve atık toplama eksikse kirlilik ve taşkın riskine dönüşür.)
- Yağış azalırken nüfus yoğunlaşan illerde kişi başına düşen yağış nasıl değişiyor?
- Isınma, yaşlı oranı ve hastane yatağı kapasitesi birlikte düşünüldüğünde sıralama nasıl değişiyor?

**Problem:** Belediyelerin sınırlı bütçeyle hangi ilde hangi iklim uyum yatırımına öncelik vereceğini görmesi zor.

**Hedef kullanıcı:** Belediye yöneticisi ve şehir plancısı.

**Çözüm:** Prototip, yalnızca bu depodaki verilerle 2026-2050 arası için gelecek kırılganlık simülasyonu yapar. Kullanıcı veri girmez; her göstergenin gelecekteki değeri kendi zaman serisinin eğiliminden (son 8 yılın Theil-Sen eğimi, iklimde 1996-2025) hesaplanır. 9 bileşenden 0-100 arası göreli risk skoru üretilir. Bileşenlerden ikisi göstergeler arası etkileşimdir:

- **Yağış × atık altyapısı:** aşırı yağış puanı × atıksu arıtma, kanalizasyon ve atık hizmeti açıklarının ortalaması
- **Kişi başı yağış:** yağış (mm) × 1000 / nüfus yoğunluğu (m³/kişi/yıl)

Uygulama skoru haritada gösterir, illeri 2025'e ve hedef yıla göre sıralar, en hızlı kötüleşen bileşeni ve kural tabanlı eylem önerilerini verir. Sayfanın sonunda illerin 2030 ve 2050 değerleri küresel hedeflerle karşılaştırılır: Paris Anlaşması'nın 1,5 °C sınırı, BM Sürdürülebilir Kalkınma Amaçları'ndan SKA 6.1 (içme suyu), SKA 6.3 (atıksu) ve SKA 11.6 (atık), ayrıca Türkiye'nin 2030 ve 2035 emisyon hedefleri ile 2053 net sıfır hedefi. Verimizde emisyon olmadığı için emisyon hedefleri yalnızca bilgi olarak verilir. Simülasyon "bugünkü gidişat sürerse" senaryosudur; fiziksel bir iklim veya sel tahmini değildir.

## Genel görünüm

![Genel özet](grafikler/genel_ozet.png)
![Karşılaştırma](grafikler/genel_karsilastirma.png)

## Dosyalar

- `data/`: tüm göstergeler (15) ve seçili göstergeler (11), Excel ve CSV
- `data/iklim_il_yillik.csv`: 1996-2025 yıllık sıcaklık, yağış ve aşırı yağışlı gün sayısı
- `grafikler/`: 2 genel grafik, 11 gösterge grafiği
- `kod/`: grafikleri üreten Python betikleri
- `prototip/app.py`: gelecek kırılganlık simülasyonu (Streamlit)
- `prototip/simulasyon.html`: aynı simülasyonun kurulum ve internet gerektirmeyen HTML+CSS sürümü

## Prototipi çalıştırma

**Tarayıcı sürümü:** `prototip/simulasyon.html` dosyasını indirip çift tıklayın. Yalnızca HTML ve CSS'ten oluşur; JavaScript ve internet bağlantısı gerektirmez. Hedef yıl ve il, sayfanın üstündeki düğmelerle seçilir; ağırlıklar takımın belirlediği sabit değerlerdir. Sayfadaki sayılar `prototip/app.py` ile aynı hesaplamadan üretilmiştir.

**Streamlit sürümü:** Depo ana klasöründe (harita için internet gerekir):

```
pip install -r prototip/requirements.txt
streamlit run prototip/app.py
```

## Grafikleri üretme

Depo ana klasöründe:

```
pip install pandas matplotlib
python kod/gosterge_grafikleri.py
python kod/nufus_grafigi.py
python kod/genel_grafikler.py
```

## Sınırlılıklar

- Hava kirliliği, sera gazı ve atık sahası konumu verisi yok.
- İklim verisi il merkezindeki tek noktanın yeniden analiz (ERA5) verisidir, istasyon ölçümü değildir. Veriler il düzeyindedir, ilçe yok.
- Göstergelerin son yılı farklı (2022, 2024, 2025); simülasyon her göstergeyi kendi son yılından ileri taşır.
- Doğrusal eğilim; yatırım kararlarını, iklim modeli senaryolarını (SSP) ve ani değişimleri hesaba katmaz.
- Atıksu arıtmada bazı il ve yıllar boş. Ankara'daki düşüşün nedeni doğrulanmadı; eğilim uzatıldığında Ankara'nın atıksu arıtma oranı sıfıra indiği için bu sonuç temkinli okunmalıdır.
- Sadece 6 il olduğu için göstergeler arası ilişkiler nedensellik olarak yorumlanmamalıdır.

## Takım

- Furkan GÜNEŞ: YZ sorumlusu (Yapay zeka sorumlusu ve Prompt book hazırlama)
- Huzeyfe Bera SARI: Tema ve sunum sorumlusu (iklim konusunu araştırma ve sunum yapma)
- Yasin Emir KOÇ: Veri analisti (İklimle ilgili verileri inceleyip anlamlı sonuçlar çıkarma)
- Yağız YÖRÜKOĞLU: Prototipçi (Ekibin fikrini çalışan bir uygulamaya dönüştürme)
