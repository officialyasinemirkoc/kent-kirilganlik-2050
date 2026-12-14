# Canva Code prompt — İklim Atlası (2025–2050)

Aşağıdaki tüm metni Canva Code/Cora'ya kopyala. Kaynak: `prototip/iklim-atlasi.html`. Orijinal modeli koru; bu bir eğitim amaçlı senaryo laboratuvarı, gerçek tahmin değildir.

Türkçe, responsive, 16:9 açık tonlu (beyaz, mint, gök mavisi, koyu petrol yazı), tek bir interaktif simülasyon oluştur. Harici kaynak, API, CDN, iframe veya tahmini veri kullanma. Veriyi aşağıdaki JSON'dan göm. İl seçimi, 2025–2050 yıl kaydırıcısı (1 yıl), sıcaklık artışı 0–5 °C (0,1), yağış değişimi −40…+30% (1), ek nüfus değişimi −30…+70% (1), kompakt planlama 0–40% (1). Varsayılan 2050 İstanbul. Önayarlar: Orta [2,−10,0,10], Yüksek [4,−28,20,0], Yeşil [1.2,0,0,30]. Dört sayı sırasıyla sıcaklık, yağış, ek nüfus, kompakt planlamadır. Reset orta senaryo, İstanbul ve 2050. Kontroller tek state ile bütün panelleri anında değiştirsin.

Hesaplar (c seçili il, y seçili yıl, T,R,P,C sırasıyla dört kontrol):
```js
const t=(y-2025)/25;
const temp=c.temp+T*t;
const rain=c.rain*(1+R*t/100);
const density=c.density+(c.density2050-c.density)*t+c.density*P*t/100;
const urban=100*density/c.density*(1-C*t/100);
const water=rain*1000/density, water0=c.rain*1000/c.density;
const clamp=(x)=>Math.min(100,Math.max(0,x));
const heat=clamp(T*t/5*100);
const waterStress=clamp((1-water/water0)*200);
const densityStress=clamp((density/c.density-1)/.7*100);
const pressure=.35*heat+.40*waterStress+.25*densityStress;
const monthlyTemp=c.temps.map(v=>v+T*t);
const monthlyRain=c.rains.map(v=>v*(1+R*t/100));
```

Görünüm: sıcaklık (°C), yağış (mm/yıl), yoğunluk (kişi/km²), yapı alanı endeksi (2025=100), kişi başı teorik yağış (m³/kişi/yıl) ve baskı skoru (0–100). Aylık önce/sonra sıcaklık ve yağış grafikleri; ayrı ölçek ve birimler. Altı ili seçilebilir barlarda göreli baskı skorlarıyla karşılaştır. Temsili şehir görünümünde bina/yeşil alan oranı endekse göre değişsin, görseli gerçek arazi veya uydu verisi olarak etiketleme. Aylık grafikler ve şehir görseli farklı panellerde. 2025 yılı tüm değişim senaryolarında giriş referans değerlerine dönmeli ve baskı sıfır olmalı. Türkçe sayı biçimi, yüksek kontrast ve klavye erişimi.

Kalıcı uyarı: Bu model iklimin göç veya şehirleşme üzerindeki nedensel etkisini hesaplamaz. Yapı alanı endeksi gerçek arazi yüzdesi değil, her ilin 2025=100 referansına göre temsili değişimdir. Kişi başı teorik yağış kullanılabilir su değildir. 2025 model başlangıcı, ölçüm yılı değildir. Baskı skoru göreli eğitim göstergesidir ve Kent Kırılganlığı 2050 modelinin dokuz bileşenli risk skoru ile aynı değildir.

Veri (kaynak dosyadan aynen):
```json
[{"name":"İstanbul","temp":15.3,"rain":659.4,"temps":[6.8,6.9,8.5,12.9,17.6,22.2,24.7,24.7,21.2,16.7,12.6,9],"rains":[88.8,70.7,62.3,47.8,32.9,27.6,22.1,23.9,39.7,66.3,78.1,99.2],"density":2943.4,"x":17.42,"y":19.1,"density2050":3219.3},{"name":"Ankara","temp":12.6,"rain":413.6,"temps":[0.9,2.7,6.7,11.5,16.5,20.6,24.2,24.3,19.6,13.9,7.3,2.8],"rains":[38.6,36.6,46.9,44.5,51,40.2,14.8,14.6,17.9,33.4,31.9,43.2],"density":237.9,"x":37.42,"y":35.73,"density2050":286.8},{"name":"İzmir","temp":18.4,"rain":730.5,"temps":[9,9.9,12.4,16.2,21.1,26,28.6,28.5,24.2,19.5,14.4,10.5],"rains":[127.5,107.2,77.8,50.1,32.9,14.4,3,6.7,23.5,56.5,99.6,131.3],"density":376.3,"x":7.94,"y":58.99,"density2050":433.0},{"name":"Erzurum","temp":5.3,"rain":396,"temps":[-10.2,-8.8,-1.9,5.5,10.5,14.8,19.1,19.5,14.3,8.1,0.2,-7.1],"rains":[16.2,19.4,34.9,56.2,72.4,42.1,21.9,16.5,22.7,46.8,25.6,21.3],"density":29.5,"x":80.77,"y":36.19,"density2050":25.4},{"name":"Yozgat","temp":9.7,"rain":595.7,"temps":[-1.3,-0.1,3.7,8.8,13.4,17.2,20.3,20.6,16.6,11.5,5,0.7],"rains":[66.4,58.1,70.7,58.4,68.8,47.1,12.8,16.9,22,40.4,57.4,76.7],"density":30.8,"x":47.47,"y":37.43,"density2050":28.1},{"name":"Kilis","temp":17.6,"rain":493.4,"temps":[6.1,7.4,11.2,15.8,21.1,25.8,28.6,28.6,25.4,20.5,13.1,7.8],"rains":[80.6,71.4,60.6,44,26.7,11.4,4.1,4.9,11.2,32.2,59.1,87.2],"density":111.9,"x":59.38,"y":85.17,"density2050":156.4}]
```
