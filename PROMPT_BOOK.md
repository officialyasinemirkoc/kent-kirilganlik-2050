# Prompt Book ve YZ Kullanım Beyanı

Araç: Claude (Anthropic). Amaç: veri toplama, tablo ve grafik üretimi, depo hazırlığı. Grafik kodları da bu araçla yazılmıştır.

| # | Amaç | Prompt (yazıldığı gibi) | Çıktı özeti | Doğrulama / değişiklik |
|---|---|---|---|---|
| 1 | Veri toplama | "TÜİK veri tabanlarından Yozgat, İstanbul, Ankara, İzmir, Erzurum ve Kilis illeri için iklime dirençli kent göstergelerine (nüfus yoğunluğu, kentleşme oranı, arazi kullanımı, yapı/konut stokunun yaşı ve niteliği, altyapı/atık/su yönetimi ve sosyo-ekonomik kırılganlık verileri) ait zaman serisi ve il bazlı istatistikleri çek ve yapılandırılmış formatta (CSV/JSON) dışa aktar." | 15 gösterge, Excel ve CSV | [DOLDURULACAK] |
| 2 | Görselleştirme | "Toplam nüfus veri setini zaman ekseninde değişimi gösterecek şekilde çizgi grafiği (line chart) olarak görselleştir; eksen etiketlerini, birim bilgisini ve veri noktalarını netleştir." | Nüfus çizgi grafiği (log ölçek) | [DOLDURULACAK] |
| 3 | Sadeleştirme | "Analiz kapsamını belirlenen 12 temel göstergeye (KPI) indirge; her bir gösterge için ayrı bir görselleştirme üret ve tüm grafik çıktılarını standart dosya adlandırma kuralıyla tek bir çıktı klasöründe arşivle." | Tabloda 11 gösterge vardı; 11 grafik | [DOLDURULACAK] |
| 4 | Depo | "Yetkilendirilmiş GitHub hesabıma bağlanarak genc-klimatologlar deposunu (repository) jüri değerlendirme kriterlerine uygun şekilde yapılandır; üretilen tüm veri setlerini ve grafik çıktılarını ilgili dizin hiyerarşisi altında commit ve push işlemleriyle depoya yükle." | Depo klasör yapısı ve belgeler | [DOLDURULACAK] |
| 5 | Depoyu tamamlama | "Jüri değerlendirmesi kapsamında proje çıktılarının tamamını (veri setleri, grafikler, analiz kodları ve dokümantasyon) ilgili GitHub deposuna aktar; repo dizin yapısını ve README.md dosyasını düzenleyerek eksik veya tutarsız bileşenleri tespit edip tamamla." | Genel grafikler eklendi, dosyalar depoya yüklendi, eksikler listelendi | [DOLDURULACAK] |
| 6 | Prototip | "Prototipimiz; ham verileri otomatik olarak toplayıp görselleştiren statik bir raporlama aracının ötesine geçerek, senaryo parametrelerine göre çıktı üreten bir karar destek ve simülasyon sistemine (Decision Support & Simulation System) dönüşmelidir." | Streamlit uygulaması: harita, risk skoru, senaryo, öneri, sıralama. Olmayan veriler (sera gazı, atık sahası, ilçe) eklenmedi | [DOLDURULACAK] |
