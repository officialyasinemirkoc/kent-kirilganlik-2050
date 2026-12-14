# Genç Klimatologlar: İklime Dirençli Şehirler

İklim Verisinden Akıllı Çözümlere Öğrenci Hackathonu (14 Aralık 2026). Tematik alan: TA-3.

İstanbul, Ankara, İzmir, Erzurum, Yozgat ve Kilis'i TÜİK il göstergeleriyle karşılaştırıyoruz.

## Problem ve çözüm
**Araştırma sorusu:** Elimizdeki verilere göre gelecekte bu şehirlerin kırılganlık oranları ne olabilir?

**Problem:** Belediyelerin sınırlı bütçeyle hangi ilde hangi iklim uyum yatırımına öncelik vereceğini görmesi zor.
**Hedef kullanıcı:** Belediye yöneticisi ve şehir plancısı.
**Çözüm:** `prototip/app.py` 7 bileşenden 0-100 arası göreli risk skoru hesaplar, haritada gösterir, kural tabanlı eylem önerir, illeri sıralar ve "ne olurdu" senaryolarını dener. Senaryolar skor girdilerini değiştirir; fiziksel etki tahmini değildir. Prototip gelecek yıllar için tahmin üretmez; bugünkü göreli skoru ve senaryodaki değişimi gösterir.

## Genel görünüm
![Genel özet](grafikler/genel_ozet.png)
![Karşılaştırma](grafikler/genel_karsilastirma.png)

## Dosyalar
- `data/`: tüm göstergeler (15) ve seçili göstergeler (11), Excel ve CSV
- `grafikler/`: 2 genel grafik, 11 gösterge grafiği
- `kod/`: grafikleri üreten Python betikleri
- `prototip/`: karar destek uygulaması (Streamlit)
- `data/iklim_il_yillik.csv`: 1996-2025 yıllık sıcaklık ve yağış

## Prototipi çalıştırma
Depo ana klasöründe (harita için internet gerekir):

    pip install -r prototip/requirements.txt
    streamlit run prototip/app.py

## Grafikleri üretme
Depo ana klasöründe:

    pip install pandas matplotlib
    python kod/gosterge_grafikleri.py
    python kod/nufus_grafigi.py
    python kod/genel_grafikler.py

## Sınırlılıklar
- Hava kirliliği, sera gazı ve atık sahası konumu verisi yok.
- İklim verisi il merkezindeki tek noktanın yeniden analiz verisidir. Veriler il düzeyindedir, ilçe yok.
- Göstergelerin son yılı farklı (2022, 2024, 2025).
- Atıksu arıtmada bazı il ve yıllar boş. Ankara'daki düşüşün nedeni doğrulanmadı.

## Takım
Furkan GÜNEŞ:YZ sorumlusu(Yapay zeka sorumlusu ve Prompt book hazırlama)
Huzeyfe Bera SARI:Tema ve sunum sorumlusu(iklim konusunu araştırma ve sunum yapma)
Yasin Emir KOÇ:Veri analisti(İklimle ilgili verileri inceleyip anlamlı sonuçlar çıkarma)
Yağız YÖRÜKOĞLU:Prototipçi(Ekibin fikrini çalışan bir uygulamaya dönüştürme)

