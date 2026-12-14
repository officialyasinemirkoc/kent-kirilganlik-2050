# Prompt Book ve YZ Kullanım Beyanı

Araç: Claude (Anthropic). Amaç: veri toplama, tablo ve grafik üretimi, depo hazırlığı. Grafik kodları da bu araçla yazılmıştır.

| # | Amaç | Prompt (yazıldığı gibi) | Çıktı özeti | Doğrulama / değişiklik |
|---|---|---|---|---|
| 1 | Veri toplama | "tuik datalarından Yozgat İstanbul ankara izmir Erzurum kilis adlı şehilrer için iklime dirençli şehilreri için gerekli verileri indir" | 15 gösterge, Excel ve CSV | [DOLDURULACAK] |
| 2 | Görselleştirme | "toplam nüfusu çizgi grafiği şeklinde dönüştür" | Nüfus çizgi grafiği (log ölçek) | [DOLDURULACAK] |
| 3 | Sadeleştirme | "bu 12 veriye indirge göstergeleri hepsini ayrı grafik olarak yapıp klasörde sun" | Tabloda 11 gösterge vardı; 11 grafik | [DOLDURULACAK] |
| 4 | Depo | "benim github hesabıma bağlanıp juriler istediği için yaptığımız her veriyi yüklememiz lazım bu grafikleri yüklemen lazım ordaki genc klimatoglar reposunu düzenle işte" | Depo klasör yapısı ve belgeler | [DOLDURULACAK] |
| 5 | Depoyu tamamlama | "senden istediğim juriler yapılan ve üreteilen şeylerin githuba yüklenmesini istiyor [...] birde proje için repouyu düzenle bizim ekisğimiz varsa" | Genel grafikler eklendi, dosyalar depoya yüklendi, eksikler listelendi | [DOLDURULACAK] |
| 6 | Prototip | "Verileri indirip grafikleştirmeniz [...] karar destek ve simülasyon sistemine dönüştürmelisiniz [...] bizim protitip böyle birşey işte" | Streamlit uygulaması: harita, risk skoru, senaryo, öneri, sıralama. Olmayan veriler (sera gazı, atık sahası, ilçe) eklenmedi | [DOLDURULACAK] |
