# Genç Klimatologlar: İklime Dirençli Şehirler

İklim Verisinden Akıllı Çözümlere Öğrenci Hackathonu (14 Aralık 2026). Tematik alan: TA-3.

İstanbul, Ankara, İzmir, Erzurum, Yozgat ve Kilis'i TÜİK il göstergeleriyle karşılaştırıyoruz.

## Problem ve çözüm
Elimizdeki verilere göre gelecekte bu şehirlerin kırılganlık oranları ne olabilir

## Genel görünüm
![Genel özet](grafikler/genel_ozet.png)
![Karşılaştırma](grafikler/genel_karsilastirma.png)

## Dosyalar
- `data/`: tüm göstergeler (15) ve seçili göstergeler (11), Excel ve CSV
- `grafikler/`: 2 genel grafik, 11 gösterge grafiği
- `kod/`: grafikleri üreten Python betikleri

## Çalıştırma
Depo ana klasöründe:

    pip install pandas matplotlib
    python kod/gosterge_grafikleri.py
    python kod/nufus_grafigi.py
    python kod/genel_grafikler.py

## Sınırlılıklar
- Veride hava kirliliği, sıcaklık ve yağış yok.
- Göstergelerin son yılı farklı (2022, 2024, 2025).
- Atıksu arıtmada bazı il ve yıllar boş. Ankara'daki düşüşün nedeni doğrulanmadı.

## Takım
[DOLDURULACAK: yalnızca ad ve rol]
