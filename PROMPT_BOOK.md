# Prompt Book ve YZ Kullanım Beyanı

Araç: Claude (Anthropic). Amaç: veri toplama, tablo ve grafik üretimi, depo hazırlığı. Grafik kodları da bu araçla yazılmıştır.

| # | Amaç | Prompt (yazıldığı gibi) | Çıktı özeti | Doğrulama / değişiklik |
|---|---|---|---|---|
| 1 | Veri toplama | "TÜİK veri tabanlarından Yozgat, İstanbul, Ankara, İzmir, Erzurum ve Kilis illeri için iklime dirençli kent göstergelerine (nüfus yoğunluğu, kentleşme oranı, arazi kullanımı, yapı/konut stokunun yaşı ve niteliği, altyapı/atık/su yönetimi ve sosyo-ekonomik kırılganlık verileri) ait zaman serisi ve il bazlı istatistikleri çek ve yapılandırılmış formatta CSV dışa aktar." | 15 gösterge, Excel ve CSV | Seçilen TÜİK veritabanlarında bulunan şehirlerin verileri gözden geçirildi. |
| 2 | Görselleştirme | "Toplam nüfus veri setini zaman ekseninde değişimi gösterecek şekilde çizgi grafiği (line chart) olarak görselleştir; eksen etiketlerini, birim bilgisini ve veri noktalarını netleştir." | Nüfus çizgi grafiği (log ölçek) | Son yıl değerleri veri dosyasıyla karşılaştırıldı. İller arası fark büyük olduğu için logaritmik ölçek kullanıldı. |
| 3 | Sadeleştirme | "Analiz kapsamını belirlenen 12 temel göstergeye (KPI) indirge; her bir gösterge için ayrı bir görselleştirme üret ve tüm grafik çıktılarını standart dosya adlandırma kuralıyla tek bir çıktı klasöründe arşivle." | Tabloda 11 gösterge vardı; 11 grafik | İstemde 12 yazıldı, tabloda 11 gösterge vardı; 11 grafik üretildi. İl adları ve birimler kontrol edildi. |
| 4 | Depo | "Yetkilendirilmiş GitHub hesabıma bağlanarak genc-klimatologlar deposunu (repository) jüri değerlendirme kriterlerine uygun şekilde yapılandır; üretilen tüm veri setlerini ve grafik çıktılarını ilgili dizin hiyerarşisi altında commit ve push işlemleriyle depoya yükle." | Depo klasör yapısı ve belgeler | Klasör yapısı ve dosyalar GitHub'da kontrol edildi. |
| 5 | Prototip | "Prototipimiz; ham verileri otomatik olarak toplayıp görselleştiren statik bir raporlama aracının ötesine geçerek, senaryo parametrelerine göre çıktı üreten bir karar destek ve simülasyon sistemine (Decision Support & Simulation System) dönüşmelidir." | Streamlit uygulaması: harita, risk skoru, senaryo, öneri, sıralama. Olmayan veriler (sera gazı, atık sahası, ilçe) eklenmedi | Uygulama kendi bilgisayarımızda çalıştırıldı; senaryo ve harita denendi. Ağırlıklar bilimsel standart değil, varsayımdır. Gelecek tahmini yapılamaz. |


## Ek çalışma kaydı — 14.12.2026

Araç: ChatGPT (OpenAI). Amaç: kullanıcının sağladığı HTML simülasyonunu mevcut Genç Klimatologlar deposuna eklemek ve belgeleri tutarlı hâle getirmek. Bu kayıt önceki Claude çalışma kayıtlarına ektir; yeni bilimsel veri üretildiği anlamına gelmez.

| Amaç | Kullanıcı istemi (yazıldığı gibi) | Çıktı | Kontrol |
|---|---|---|---|
| Simülasyon aktarımı | ben bu simülasyonu genç krimatologlar için yaptım bu simülasyonu o repoya akar | `prototip/simulasyon_2050.html`, mevcut dosyalar korunarak eklendi. | GitHub dosya listesi ve commit kontrol edildi. |
| Belge düzenleme | readme dosyalarını vs. kontrol et ve onları düzenle | README ve kullanım açıklamalarının yeni HTML ile uyumlu hâle getirilmesi. | Belge bağlantıları, HTML içindeki yöntem ve veri açıklamalarıyla karşılaştırıldı; bilimsel model sonuçları bağımsız olarak yeniden hesaplanmadı. |
