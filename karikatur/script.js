/*
  MAÇ MASASI – 8 Aralık 2026 bölüm senaryosu
  Kaynak: "Maç Masası" günlük verisi (Şampiyonlar Ligi 6. hafta)

  Karakterler
   0 = Kerem  (sol, gözlüklü/sakallı)  – sunucu
   1 = Hüsnü Hoca (orta, beyaz bıyıklı) – tecrübeli yorumcu
   2 = Ozan   (sağ, turuncu saçlı)      – istatistikçi

  shot: wide | widePan | cuL | cuM | cuR | twoLM | twoMR
  dur:  (isteğe bağlı) saniye. Ses kaydı gelince gerçek süreyle değiştirilecek;
        boşsa kelime sayısından tahmin edilir.
*/
window.SCRIPT = [
  { s: 0, shot: 'wide',    text: "İyi akşamlar, Maç Masası'na hoş geldiniz! Bu akşam Şampiyonlar Ligi'nde altıncı hafta var. Dokuz maçın içinden en sağlam gördüğümüz üç maçı seçtik." },
  { s: 1, shot: 'cuM',     text: "Hoş bulduk. Ama baştan söyleyeyim: futbolda garanti yoktur. Biz sadece ihtimali en yüksek olanları konuşacağız." },
  { s: 2, shot: 'cuR',     text: "Rakamlar hazır hocam. İlk maçımız Münih'te: Bayern Münih – Slavia Prag." },
  { s: 0, shot: 'twoLM',   text: "Hocam, Bayern'de eksik çok. Kane yok, Neuer yok, Musiala yok. Yine de favori mi?" },
  { s: 1, shot: 'cuM',     text: "Favori ne kelime! Bayern lig aşamasında evinde kırk maçtır yenilmiyor. Slavia ise Şampiyonlar Ligi'nde deplasmanda hiç kazanamadı. On iki maç, sıfır galibiyet." },
  { s: 2, shot: 'twoMR',   text: "Oranlar da aynı şeyi söylüyor: Bayern'in kazanma ihtimali yüzde seksen iki civarında. Maç başı yedi buçuk isabetli şut çekiyor, rakibine sadece üç tane veriyor." },
  { s: 1, shot: 'cuM',     text: "Olise var, Kimmich var. Kane'siz de bu maçı alırlar. Tek risk, Slavia'nın duran topları." },
  { s: 0, shot: 'widePan', text: "Yani ilk tercihimiz net: Bayern kazanır. İkinci maça geçelim: Villarreal – Sabah." },
  { s: 2, shot: 'cuR',     text: "Bu da günün en tek taraflı maçlarından biri. Sabah son üç Avrupa maçında on gol yedi. Deplasmanda iki maçta bire sekizlik averajı var." },
  { s: 1, shot: 'twoMR',   text: "Villarreal de tüm kulvarlarda dört maçtır kazanıyor. Ama dikkat, evinde pek parlak değil; PSG'ye altı gol yedi." },
  { s: 0, shot: 'cuL',     text: "O zaman burada da ev sahibi mi diyoruz?" },
  { s: 2, shot: 'cuR',     text: "Diyoruz. Oranlara göre Villarreal yüzde seksen iki. Sabah maç başı neredeyse on isabetli şut yiyor. Bu tabloda sürpriz zor." },
  { s: 1, shot: 'cuM',     text: "Sabah bir teselli golü bulabilir, ama maçı Villarreal kazanır." },
  { s: 0, shot: 'wide',    text: "Ve gecenin dev maçı: Barcelona – Manchester City. Burada kimin kazanacağını değil, başka bir şeyi seçtik." },
  { s: 1, shot: 'twoLM',   text: "Aynen öyle. Bu maçta sonuç açık değil, ama gol bol olur. Barcelona Avrupa'da beş maçta on sekiz gol attı." },
  { s: 2, shot: 'cuR',     text: "Şuna da bakın: Barcelona'nın son on iki maçının on birinde iki takım da gol buldu. City de deplasmanda iki maçta iki galibiyet aldı ve yedi maçtır gol atıyor." },
  { s: 0, shot: 'cuL',     text: "Ama Barcelona'da Lamine Yamal, Pedri ve De Jong yok." },
  { s: 1, shot: 'cuM',     text: "Doğru, o yüzden orta saha dengesi bozulur. Karşıda da Haaland var. Bence iki takım da gol atar, maç üç golün üzerinde biter." },
  { s: 2, shot: 'twoMR',   text: "Model de iki buçuk üst için yüzde yetmiş dokuz diyor. Üçüncü tercihimiz: Barcelona – City, iki buçuk üst." },
  { s: 0, shot: 'cuL',     text: "Özetleyelim: Bayern kazanır, Villarreal kazanır, Barcelona – City'de iki buçuk üst. Hocam, son söz?" },
  { s: 1, shot: 'cuM',     text: "Son söz şu: bunlar ihtimal, kesinlik değil. Keyifle izleyin, sorumlu oynayın." },
  { s: 0, shot: 'wide',    text: "Maç Masası'ndan bu akşamlık bu kadar. İyi seyirler!" }
];
