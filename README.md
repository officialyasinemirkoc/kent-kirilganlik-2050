# Genç Klimatologlar | İklime Dirençli Şehirler

**Kent Kırılganlığı 2050 — veri temelli karar destek ve simülasyon prototipi**

İklim Verisinden Akıllı Çözümlere Öğrenci Hackathonu · 14 Aralık 2026 · Tematik alan: TA-3

| Kapsam | Veri | Senaryo | Çıktı |
|---|---|---|---|
| 6 il | 1996–2025 iklim verisi ve TÜİK il göstergeleri | 2026–2050 | 0–100 göreli kırılganlık skoru |

## Hızlı başlangıç

**[İklim Atlası — sıcaklık, yağış, nüfus ve şehirleşme simülasyonu](prototip/iklim-atlasi.html)**

2025–2050 için ayarlanabilir iklim ve nüfus senaryolarını, temsili yapı alanı endeksini, haritayı ve aylık grafikleri inceleyin. Tek HTML dosyası olarak indirilip tarayıcıda açılabilir; JavaScript tarayıcı içinde çalışır ve internet veya API anahtarı gerektirmez. Yapı alanı endeksi gerçek arazi ölçümü değil, varsayımsal eğitim modelidir.


**[2050 HTML simülasyonunu görüntüle ve indir](prototip/simulasyon_2050.html)**

1. Bağlantıyı açın ve GitHub'daki **Download raw file** düğmesiyle HTML dosyasını indirin.
2. İndirilen dosyayı bir tarayıcıda açın.
3. Üst menüden hedef yılı (2026–2040, 2045 veya 2050) ve ili seçin.
4. Haritayı, risk bileşenlerini, karşılaştırmaları, iklim eğilimlerini ve önerileri inceleyin.

HTML sürümü internet, Python, JavaScript, sunucu veya API anahtarı gerektirmez. Veriler ve grafikler dosyaya gömülüdür; ağırlıklar sabittir. GitHub dosya görünümü HTML kaynak kodunu gösterir; simülasyonu çalıştırmak için dosyayı indirin. Henüz doğrulanmış bir GitHub Pages yayın bağlantısı yoktur.

## Araştırma sorusu ve problem

İstanbul, Ankara, İzmir, Erzurum, Yozgat ve Kilis'in iklim kırılganlığı farklı veri setleri birlikte değerlendirildiğinde nasıl değişir? Belediyelerin sınırlı kaynaklarını hangi uyum yatırımlarına yönlendirebileceğini görmesini kolaylaştırmayı amaçlıyoruz.

- Aşırı yağışlı günler artarken atık altyapısı açığı olan iller hangileri?
- Yağış azalırken nüfus yoğunlaşan illerde kişi başına düşen yağış nasıl değişiyor?
- Isınma, yaşlı nüfus oranı ve hastane yatağı kapasitesi birlikte düşünüldüğünde sıralama nasıl değişiyor?

**Hedef kullanıcılar:** Belediye yöneticileri ve şehir plancıları.

## Veri ve yöntem

| Aşama | Açıklama |
|---|---|
| Veri | TÜİK il göstergeleri ve Open-Meteo ERA5 yeniden analiz verisi (1996–2025). |
| Eğilim | İl göstergelerinde son 8 yıllık Theil–Sen eğimi; iklim göstergelerinde 1996–2025 eğilimi. Her gösterge kendi son veri yılından ileri taşınır. Yüzdeler 0–100 ile sınırlandırılır. |
| İklim | Isınma, hedef yıl sıcaklığı ile 1996–2005 ortalaması farkıdır. Aşırı yağışlı gün eşiği 20 mm/gündür. |
| Ölçekleme | Bileşenler altı il ve 2025–2050 dönemi için ortak min–maks ölçeğinde 0–100'e dönüştürülür. |
| Skor | Dokuz bileşenin ağırlıklı toplamı; yüksek skor daha yüksek göreli öncelik ifade eder. |
| Öneriler | Yüksek katkı yapan bileşenlere göre kural tabanlı iklim uyum eylemleri. |

### Skor bileşenleri (HTML sürümündeki sabit ağırlıklar)

| Bileşen | Ağırlık |
|---|---:|
| Isınma | %15 |
| Aşırı yağışlı gün | %10 |
| Nüfus yoğunluğu | %10 |
| Yaşlı nüfus oranı | %10 |
| Atıksu arıtma açığı | %10 |
| İçme suyu arıtma açığı | %5 |
| Hastane yatağı açığı | %10 |
| Yağış × atık altyapısı | %15 |
| Kişi başı yağış azlığı | %15 |
| **Toplam** | **%100** |

Yağış × atık altyapısı bileşeni, aşırı yağış puanı ile atıksu arıtma, kanalizasyon ve atık hizmeti açıklarının ortalamasını birleştirir. Kişi başı yağış (m³/kişi/yıl) = yıllık yağış (mm) × 1000 / nüfus yoğunluğu. Bu gösterge kullanılabilir su miktarını doğrudan ölçmez.

## Simülasyonun çıktıları

- Altı ilin hedef yıl risk skorunun haritada gösterilmesi ve 2025 ile karşılaştırılması.
- Risk sıralaması, dokuz bileşenin skora katkısı ve öncelikli eylem önerileri.
- Geçmiş sıcaklık ve yağış serileri ile 2050'ye uzatılmış eğilimlerin görselleştirilmesi.
- 2030 ve 2050 değerlerinin küresel hedeflerle yaklaşık karşılaştırması: Paris Anlaşması, SKA 6.1, 6.3 ve 11.6. Türkiye'nin 2030/2035 emisyon hedefleri ve 2053 net sıfır hedefi bilgi amaçlı sunulur.

**Önemli:** Paris Anlaşması'nın 1,5 °C eşiği küresel ve sanayi öncesi referansa göredir; yerel sıcaklık anomalisi ile aynı ölçüt değildir. TÜİK hizmet kapsama oranları SKA göstergelerinin birebir karşılığı değildir. Emisyon verisi bulunmadığı için emisyon hedeflerine uyum hesaplanamaz. 2050 için %100 hizmet kapsaması bir karşılaştırma referansıdır; yeni bir SKA hedefi değildir.

## Genel görünüm

![Genel özet](grafikler/genel_ozet.png)

![Karşılaştırma](grafikler/genel_karsilastirma.png)

## Depo yapısı

| Dosya veya klasör | İçerik |
|---|---|
| [data/](data/) | 15 toplam, 11 seçili gösterge; Excel ve CSV dosyaları |
| [iklim_il_yillik.csv](data/iklim_il_yillik.csv) | 1996–2025 sıcaklık, yağış ve aşırı yağışlı gün sayısı |
| [grafikler/](grafikler/) | 2 genel grafik ve 11 gösterge grafiği |
| [kod/](kod/) | Grafik üretimi için Python betikleri |
| [prototip/app.py](prototip/app.py) | Streamlit karar destek uygulaması |
| [prototip/simulasyon_2050.html](prototip/simulasyon_2050.html) | Bağımsız, indirilebilir HTML/CSS sürümü |
| [prototip/simulasyon.html](prototip/simulasyon.html) | Depoda önceden bulunan HTML sürümü (korundu) |
| [VERI_KAYNAKLARI.md](VERI_KAYNAKLARI.md) | Kaynaklar ve kullanım koşulları |
| [PROMPT_BOOK.md](PROMPT_BOOK.md) | Yapay zekâ kullanım beyanı ve çalışma kayıtları |

## Streamlit sürümünü çalıştırma

Depoyu indirin veya klonlayın. Python ortamında, depo ana klasöründen aşağıdaki komutları çalıştırın (harita için internet gerekebilir):

~~~bash
pip install -r prototip/requirements.txt
streamlit run prototip/app.py
~~~

## Grafikleri yeniden üretme

~~~bash
pip install pandas matplotlib
python kod/gosterge_grafikleri.py
python kod/nufus_grafigi.py
python kod/genel_grafikler.py
~~~

## Sınırlılıklar

- Sonuçlar fiziksel iklim veya sel tahmini değil, mevcut eğilimlerin sürmesi varsayımına dayalı senaryolardır. Yatırım kararları, SSP senaryoları ve ani değişimler hesaba katılmaz.
- İklim verisi il merkezindeki tek noktanın ERA5 yeniden analiz verisidir; istasyon ölçümü veya tüm ilin ortalaması değildir.
- Göstergelerin son veri yılları farklıdır (2022, 2024, 2025); eksik veriler ve Ankara atıksu arıtmasındaki doğrulanmamış düşüş sonuçları etkileyebilir. Ankara'nın sıfıra uzatılan atıksu oranı gerçek bir gelecek ölçümü değildir.
- Hava kirliliği, sera gazı, atık sahası konumu ve ilçe düzeyi verisi bulunmaz.
- Altı il ve varsayımsal ağırlıklarla üretilen skor resmi bir risk endeksi değildir; nedensellik veya kesin yatırım kararı çıkarılmamalıdır.

## Takım

| Üye | Sorumluluk |
|---|---|
| Furkan GÜNEŞ | Yapay zekâ ve Prompt Book |
| Huzeyfe Bera SARI | Tema, araştırma ve sunum |
| Yasin Emir KOÇ | Veri analizi |
| Yağız YÖRÜKOĞLU | Prototip geliştirme |
