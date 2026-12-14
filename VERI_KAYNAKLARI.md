# Veri kaynakları ve izlenebilirlik

Bu belge, Genç Klimatologlar projesinin veri kaynakları ile 2050 HTML simülasyonunda gerçekten kullanılan girdileri ayrı gösterir. Erişim tarihleri önceki proje kaydından korunmuştur; bu düzenleme kaynak sitelerinin lisanslarının yeniden doğrulandığı anlamına gelmez.

## 1. HTML simülasyonunun girdileri

| Kaynak | Veri dosyası | Dönem/kapsam | Kaynak ve kullanım kaydı |
|---|---|---|---|
| TÜİK İl Göstergeleri | [tuik_tum_gostergeler.csv](data/tuik_tum_gostergeler.csv) | Altı il; göstergelere göre son yıl değişir | [TÜİK](https://biruni.tuik.gov.tr/ilgosterge/?locale=tr) · 14.12.2026 · Kaynak gösterilerek ticari olmayan eğitim amacıyla kullanıldı. |
| Open-Meteo Historical Weather API (ERA5) | [iklim_il_yillik.csv](data/iklim_il_yillik.csv) | 1996–2025; yıllık ortalama sıcaklık, toplam yağış, aşırı yağışlı gün sayısı | [API dokümantasyonu](https://open-meteo.com/en/docs/historical-weather-api) · 14.12.2026 · Önceki kayıtta CC BY 4.0 olarak belirtilmiştir; kaynak gösterilir. |

İklim verisi il merkezindeki tek noktanın yeniden analizidir, istasyon ölçümü değildir. Aşırı yağışlı gün eşiği 20 mm/gündür. Simülasyon bu iki CSV'den önceden hesaplanan göstergeleri kullanır; HTML açıldığında dış servislere çağrı yapmaz.

Simülasyondaki Türkiye sınır çiziminin kaynak atfı: Natural Earth. Harita konumları il merkezlerini temsil eder.

## 2. Depodaki diğer veri dosyaları ve araştırma kaynakları

| Kayıt | Kaynak | Simülasyonla ilişkisi |
|---|---|---|
| [tuik_tum_gostergeler.xlsx](data/tuik_tum_gostergeler.xlsx), [tuik_secili_11.csv](data/tuik_secili_11.csv), [tuik_secili_11.xlsx](data/tuik_secili_11.xlsx) | TÜİK | Tam gösterge tablosu ve 11 göstergelik seçili veri çıktıları. |
| [iklim_model_donem.csv](data/iklim_model_donem.csv) | [Open-Meteo Climate API](https://open-meteo.com/en/docs/climate-api), CMIP6 HighResMIP: EC_Earth3P_HR, MRI_AGCM3_2_S; 2016–2025, 2031–2040, 2041–2050 dönem ortalamaları | Ayrı iklim modeli veri dosyasıdır. HTML kırılganlık skorunun iki doğrudan girdisi arasında değildir. Önceki erişim kaydı 14.12.2026; CC BY 4.0 olarak belirtilmiştir. |
| MGM il ve ilçe istatistikleri | [Meteoroloji Genel Müdürlüğü](https://www.mgm.gov.tr) | Önceki proje kaynak listesinde ortalama sıcaklık ve yağış için kayıtlıdır. 14.12.2026; kaynak gösterilerek eğitim amaçlı kullanım kaydı vardır. HTML'nin doğrudan girdisi değildir. |
| OGM | [Orman Genel Müdürlüğü](https://www.ogm.gov.tr) | Önceki proje kaynak listesinde kayıtlıdır. 14.12.2026; kaynak gösterilerek eğitim amaçlı kullanım kaydı vardır. HTML'nin doğrudan girdisi değildir. |

Tarım alanı verisinin TÜİK dipnotundaki kaynağı Tarım ve Orman Bakanlığı'dır; son yıl geçicidir. Önceki kaynak listesindeki uydu analiz platformu, bu bağımsız HTML simülasyonunun veri girdisi veya çalışma bağımlılığı değildir. Simülasyon için platform hesabı veya uzaktan veri erişimi gerekmez.

## 3. Hedef karşılaştırmaları için başvuru kaynakları

Aşağıdaki bağlantılar HTML simülasyonunun kendi kaynak bölümünden alınmıştır. Bunlar geçmiş il verisi veya model girdisi değil, karşılaştırma bağlamıdır.

- [IPCC AR6 — III. Çalışma Grubu](https://www.ipcc.ch/report/ar6/wg3/)
- [IPCC 1,5 °C Özel Raporu](https://www.ipcc.ch/sr15/)
- [UN-Water — SKA 6.3.1](https://www.unwater.org/publications/progress-wastewater-treatment-2024-update)
- [BM — SKA 11.6.1 üst verisi](https://unstats.un.org/sdgs/metadata/files/Metadata-11-06-01.pdf)
- [Türkiye İkinci Ulusal Katkı Beyanı](https://iklim.gov.tr/db/turkce/icerikler/files/%C4%B0kinci%20Ulusal%20Katku%20Beyan%C4%B1%20(NDC%203.0)_TR.pdf)

Yerel ısınma ile küresel Paris eşiği farklı referanslara sahiptir. Belediyedeki hizmet kapsama oranları SKA'nın resmi göstergeleriyle birebir aynı değildir; 2030/2050 tabloları yaklaşık karşılaştırmadır. Depodaki emisyon verisi eksikliği nedeniyle emisyon hedefleri yalnızca bilgi amaçlıdır.

**Yöntem ve kullanım:** [Ana README](README.md) · [2050 HTML simülasyonu](prototip/simulasyon_2050.html) · [YZ kullanım kaydı](PROMPT_BOOK.md)
