# Maç Masası – 8 Aralık 2026 bölümü (veri panelli)

Kaynak: Maç Masası günlük verisi (Şampiyonlar Ligi 6. hafta). Futbolda kesinlik yoktur; seçimler en olası senaryolardır.

## Kurgu

- Kim konuşuyorsa kamera ona yakın plan çekiyor; boş tarafta veri paneli duruyor (Kerem konuşurken sağda, Hoca ve Ozan konuşurken solda).
- Her maçta önce sohbet var. Sonra rastgele seçilen kişi kritik 3 veriyi tek başına sunuyor; her veri söylenirken paneldeki satırı açılıyor. En son tercih yeşil bantla gösteriliyor.
- Bu bölümde verileri sunanlar: **Bayern – Slavia → Ozan**, **Villarreal – Sabah → Hüsnü Hoca**, **Barcelona – City → Kerem** (tohum: 2026-12-08; `index.html?seed=...` ile başka bir rastgele dağılım alınabilir, replikler buna göre otomatik değişir).
- Alt kısım (son ~120 px) altyazı için boş bırakıldı.

## Panellerdeki kritik veriler

| Maç | Veri 1 | Veri 2 | Veri 3 | Tercih |
|---|---|---|---|---|
| Bayern – Slavia | Kazanma ihtimali %82 – %6 | Maç başı isabetli şut 7.4 – 4.8 | Bayern evde 40 maçtır yenilmiyor · Slavia ŞL'de 12 deplasmanda 0 galibiyet | Bayern kazanır (MS1) |
| Villarreal – Sabah | Kazanma ihtimali %82 – %6 | Yediği isabetli şut (maç başı) 5.6 – 9.8 | Villarreal 4 maçlık galibiyet serisi · Sabah son 3 Avrupa maçında 10 gol yedi | Villarreal kazanır (MS1) |
| Barcelona – City | Maç başı gol 3.6 – 2.8 | Barça son 12 maçın 11'inde KG · City 7 maçtır gol atıyor | 2.5 üst ihtimali (model) %79 | 2.5 Üst |

## Karakterler (ses için)

- **Kerem** – sol, gözlüklü/sakallı. Sunucu: akıcı, enerjik, profesyonel TV sunucusu.
- **Hüsnü Hoca** – orta, kel, beyaz bıyıklı. Tecrübeli yorumcu: kalın, biraz yaşlı, kendinden emin, esprili.
- **Ozan** – sağ, genç, turuncu saçlı. İstatistikçi: genç, hızlı, heyecanlı.

## Senaryo ve zamanlama (toplam 3:08.58)

Ağız hareketleri bu sürelere göre. Ses gelince her repliğin gerçek süresi `script.js`'e `dur` olarak yazılıp video yeniden üretilecek.

| # | Başlangıç | Bitiş | Konuşan | Panel | Replik |
|---|---|---|---|---|---|
| 1 | 0:02.00 | 0:11.10 | Kerem (sol, sunucu) | Bu akşam masada (3 maç) | İyi akşamlar, Maç Masası'na hoş geldiniz! Şampiyonlar Ligi'nde altıncı hafta var. Dokuz maçın içinden en sağlam gördüğümüz üç maçı seçtik. |
| 2 | 0:11.45 | 0:17.50 | Hüsnü Hoca (orta, yorumcu) | Bu akşam masada (3 maç) | Hoş bulduk. Baştan söyleyeyim: futbolda garanti yoktur. Biz ihtimali en yüksek olanları konuşacağız. |
| 3 | 0:17.85 | 0:22.16 | Ozan (sağ, istatistikçi) | Bayern – Slavia · veri 0/3 | Rakamlar hazır. İlk durağımız Münih: Bayern – Slavia Prag. |
| 4 | 0:22.51 | 0:29.00 | Kerem (sol, sunucu) | Bayern – Slavia · veri 0/3 | Bayern'de eksik çok: Kane yok, Neuer yok, Musiala yok. Hocam, yine de favori mi? |
| 5 | 0:29.35 | 0:34.53 | Hüsnü Hoca (orta, yorumcu) | Bayern – Slavia · veri 0/3 | Favori ne kelime! Bu kadro eksikle bile Slavia'dan iki gömlek üstün. |
| 6 | 0:34.88 | 0:37.45 | Kerem (sol, sunucu) | Bayern – Slavia · veri 0/3 | Ozan, kritik verileri senden alalım. |
| 7 | 0:37.80 | 0:44.29 | Ozan (sağ, istatistikçi) | Bayern – Slavia · veri 1/3 (satır 1 açılıyor) | Birinci veri, kazanma ihtimali. Oranlara göre Bayern yüzde seksen iki, Slavia sadece yüzde altı. |
| 8 | 0:44.64 | 0:52.00 | Ozan (sağ, istatistikçi) | Bayern – Slavia · veri 2/3 (satır 2 açılıyor) | İkinci veri, isabetli şut. Bayern maç başı yedi buçuk isabetli şut çekiyor, Slavia beşi bile bulmuyor. |
| 9 | 0:52.35 | 1:00.14 | Ozan (sağ, istatistikçi) | Bayern – Slavia · veri 3/3 (satır 3 açılıyor) | Üçüncü veri, seriler. Bayern evinde kırk maçtır yenilmiyor. Slavia ise Şampiyonlar Ligi'nde on iki deplasmanın hiçbirini kazanamadı. |
| 10 | 1:00.49 | 1:05.24 | Kerem (sol, sunucu) | Bayern – Slavia · veri 3/3 · satır 3 vurgulu | Bu tabloda sürpriz beklemek zor. Tek risk Slavia'nın duran topları. |
| 11 | 1:05.59 | 1:09.03 | Hüsnü Hoca (orta, yorumcu) | Bayern – Slavia · veri 3/3 · TERCİH görünür | O zaman ilk tercihimiz net: Bayern kazanır. |
| 12 | 1:09.38 | 1:12.39 | Kerem (sol, sunucu) | Villarreal – Sabah · veri 0/3 | İkinci maçımız İspanya'da: Villarreal – Sabah. |
| 13 | 1:12.74 | 1:16.62 | Ozan (sağ, istatistikçi) | Villarreal – Sabah · veri 0/3 | Kâğıt üstünde günün en tek taraflı maçlarından biri. |
| 14 | 1:16.97 | 1:23.02 | Hüsnü Hoca (orta, yorumcu) | Villarreal – Sabah · veri 0/3 | Ama Villarreal evinde pek parlak değil, PSG'ye altı gol yedi. Onu da unutmayalım. |
| 15 | 1:23.37 | 1:25.94 | Kerem (sol, sunucu) | Villarreal – Sabah · veri 0/3 | Hocam, kritik verileri senden alalım. |
| 16 | 1:26.29 | 1:31.48 | Hüsnü Hoca (orta, yorumcu) | Villarreal – Sabah · veri 1/3 (satır 1 açılıyor) | Birinci veri, kazanma ihtimali. Villarreal yüzde seksen iki, Sabah yüzde altı. |
| 17 | 1:31.83 | 1:39.18 | Hüsnü Hoca (orta, yorumcu) | Villarreal – Sabah · veri 2/3 (satır 2 açılıyor) | İkinci veri, savunma. Sabah maç başı neredeyse on isabetli şut yiyor. Villarreal'de bu sayı beş buçuk. |
| 18 | 1:39.53 | 1:47.32 | Hüsnü Hoca (orta, yorumcu) | Villarreal – Sabah · veri 3/3 (satır 3 açılıyor) | Üçüncü veri, form. Villarreal tüm kulvarlarda dört maçtır kazanıyor. Sabah son üç Avrupa maçında on gol yedi. |
| 19 | 1:47.67 | 1:51.55 | Kerem (sol, sunucu) | Villarreal – Sabah · veri 3/3 · satır 2 vurgulu | Sabah bir teselli golü bulabilir, ama maç Villarreal'in. |
| 20 | 1:51.90 | 1:54.48 | Ozan (sağ, istatistikçi) | Villarreal – Sabah · veri 3/3 · TERCİH görünür | İkinci tercihimiz belli: Villarreal kazanır. |
| 21 | 1:54.83 | 2:01.75 | Kerem (sol, sunucu) | Barcelona – City · veri 0/3 | Ve gecenin dev maçı: Barcelona – Manchester City. Burada kazananı değil, başka bir şeyi seçtik. |
| 22 | 2:02.10 | 2:07.28 | Hüsnü Hoca (orta, yorumcu) | Barcelona – City · veri 0/3 | Aynen öyle. Sonuç açık değil, ama bu maçta gol bol olur. |
| 23 | 2:07.63 | 2:13.25 | Ozan (sağ, istatistikçi) | Barcelona – City · veri 0/3 | Üstelik Barcelona'da Yamal, Pedri ve De Jong yok. Orta saha dengesi bozulabilir. |
| 24 | 2:13.60 | 2:17.91 | Kerem (sol, sunucu) | Barcelona – City · veri 0/3 | Önce kritik verilere bakalım. Üç rakam her şeyi anlatıyor. |
| 25 | 2:18.26 | 2:25.18 | Kerem (sol, sunucu) | Barcelona – City · veri 1/3 (satır 1 açılıyor) | Birinci veri, gol ortalaması. Barcelona Avrupa'da maç başı üç buçuk gol atıyor, City neredeyse üç. |
| 26 | 2:25.53 | 2:35.06 | Kerem (sol, sunucu) | Barcelona – City · veri 2/3 (satır 2 açılıyor) | İkinci veri, karşılıklı gol. Barcelona'nın son on iki maçının on birinde iki takım da gol buldu. City yedi maçtır gol atıyor. |
| 27 | 2:35.41 | 2:41.03 | Kerem (sol, sunucu) | Barcelona – City · veri 3/3 (satır 3 açılıyor) | Üçüncü veri, model. Bu maçta iki buçuk üst ihtimali yüzde yetmiş dokuz. |
| 28 | 2:41.38 | 2:46.56 | Hüsnü Hoca (orta, yorumcu) | Barcelona – City · veri 3/3 · satır 2 vurgulu | Karşıda Haaland var, Barcelona'nın hücumu da çok üretken. Gol yağmuru bekliyorum. |
| 29 | 2:46.91 | 2:50.79 | Ozan (sağ, istatistikçi) | Barcelona – City · veri 3/3 · TERCİH görünür | Üçüncü tercihimiz: Barcelona – City, iki buçuk üst. |
| 30 | 2:51.14 | 2:57.63 | Kerem (sol, sunucu) | Günün 3 tercihi | Özetleyelim: Bayern kazanır, Villarreal kazanır, Barcelona – City'de iki buçuk üst. Hocam, son söz? |
| 31 | 2:57.98 | 3:01.86 | Hüsnü Hoca (orta, yorumcu) | Günün 3 tercihi | Bunlar ihtimal, kesinlik değil. Keyifle izleyin, sorumlu oynayın. |
| 32 | 3:02.21 | 3:06.08 | Kerem (sol, sunucu) | Günün 3 tercihi | Maç Masası'ndan bu akşamlık bu kadar. İyi seyirler! |
