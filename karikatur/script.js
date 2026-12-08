/*
  MAÇ MASASI – 8 Aralık 2026 bölümü
  Kaynak: "Maç Masası" günlük verisi (Şampiyonlar Ligi 6. hafta)

  Karakterler: 0 = Kerem (sol, sunucu) · 1 = Hüsnü Hoca (orta, yorumcu) · 2 = Ozan (sağ, istatistikçi)

  Her maçta kritik 3 veriyi sunacak kişi rastgele seçilir (tohum: SEED, ?seed=... ile değiştirilebilir).
  Satır alanları:
    s      konuşan (0/1/2) – 'P' = veri sunucusu, 'X'/'Y' = diğer iki kişi
    text   replik
    panel  { type: 'intro'|'match'|'outro', m: maç no, rows: açık satır sayısı, hl: vurgulanan satır, verdict: tercih göster }
    dur    (isteğe bağlı) gerçek ses süresi, saniye
*/
(function () {
  const params = new URLSearchParams(location.search);
  const SEED = params.get('seed') || '2026-12-08';

  const NAMES = ['Kerem', 'Hüsnü Hoca', 'Ozan'];
  const CALL = ['Kerem', 'Hocam', 'Ozan'];

  const MATCHES = [
    {
      league: 'UEFA ŞAMPİYONLAR LİGİ · 23:00', home: 'BAYERN MÜNİH', away: 'SLAVIA PRAG',
      hc: '#e0262f', ac: '#c9ced8',
      rows: [
        { label: 'KAZANMA İHTİMALİ', h: '%82', a: '%6', hv: 82, av: 6 },
        { label: 'MAÇ BAŞI İSABETLİ ŞUT', h: '7.4', a: '4.8', hv: 7.4, av: 4.8 },
        { label: 'SERİ', h: 'Evde 40 maçtır yenilmiyor', a: "ŞL'de 12 deplasmanda 0 galibiyet" }
      ],
      pick: 'Bayern kazanır (MS1)', pickShort: 'Bayern kazanır'
    },
    {
      league: 'UEFA ŞAMPİYONLAR LİGİ · 20:45', home: 'VILLARREAL', away: 'SABAH',
      hc: '#f2c200', ac: '#3a8ee6',
      rows: [
        { label: 'KAZANMA İHTİMALİ', h: '%82', a: '%6', hv: 82, av: 6 },
        { label: 'YEDİĞİ İSABETLİ ŞUT (MAÇ BAŞI)', h: '5.6', a: '9.8', hv: 5.6, av: 9.8, lowBetter: true },
        { label: 'FORM', h: '4 maçlık galibiyet serisi', a: 'Son 3 Avrupa maçında 10 gol yedi' }
      ],
      pick: 'Villarreal kazanır (MS1)', pickShort: 'Villarreal kazanır'
    },
    {
      league: 'UEFA ŞAMPİYONLAR LİGİ · 23:00', home: 'BARCELONA', away: 'MANCHESTER CITY',
      hc: '#a50044', ac: '#6cabdd',
      rows: [
        { label: 'MAÇ BAŞI GOL (ŞL)', h: '3.6', a: '2.8', hv: 3.6, av: 2.8 },
        { label: 'KARŞILIKLI GOL', h: 'Son 12 maçın 11\'inde KG', a: '7 maçtır gol atıyor' },
        { label: '2.5 ÜST İHTİMALİ (MODEL)', span: '%79' }
      ],
      pick: '2.5 Üst', pickShort: 'Barcelona – City 2.5 Üst'
    }
  ];

  // basit tohumlu rastgele sayı üreteci
  let h = 2166136261;
  for (const ch of SEED) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619); }
  const rnd = () => { h ^= h << 13; h ^= h >>> 17; h ^= h << 5; return ((h >>> 0) % 10000) / 10000; };
  const presenters = [];
  for (let m = 0; m < 3; m++) {
    let p; do { p = Math.floor(rnd() * 3); } while (m > 0 && p === presenters[m - 1]);
    presenters.push(p);
  }

  const handover = p => p === 0
    ? { s: 0, text: 'Önce kritik verilere bakalım. Üç rakam her şeyi anlatıyor.' }
    : { s: 0, text: `${CALL[p]}, kritik verileri senden alalım.` };

  const L = [];
  const add = (s, text, panel, laugh) => L.push({ s, text, panel, laugh: !!laugh });

  // AÇILIŞ
  add(0, "İyi akşamlar, Maç Masası'na hoş geldiniz! Şampiyonlar Ligi'nde altıncı hafta var. Dokuz maçın içinden en sağlam gördüğümüz üç maçı seçtik.", { type: 'intro' });
  add(1, 'Hoş bulduk. Baştan söyleyeyim: futbolda garanti yoktur. Biz ihtimali en yüksek olanları konuşacağız.', { type: 'intro' });
  add(2, "Hocam garanti yok diyorsunuz ama geçen hafta 'bu maç kesin' diye masaya vurdunuz, çay bardağı devrildi.", { type: 'intro' }, true);
  add(1, 'O masa zaten sallanıyordu evladım. Bardak kendi düştü.', { type: 'intro' }, true);
  add(0, 'Hah, klasik. Tamam beyler, konuya dönelim. Ozan, başlat bakalım.', { type: 'intro' });

  // MAÇ BLOKLARI
  const blocks = [
    {
      open: [
        [2, "Rakamlar hazır. İlk durağımız Münih: Bayern – Slavia Prag."],
        [0, 'Bayern\'de eksik çok: Kane yok, Neuer yok, Musiala yok. Hocam, yine de favori mi?'],
        [1, 'Favori ne kelime! Bu kadro eksikle bile Slavia\'dan iki gömlek üstün.']
      ],
      chat: [
        [0, "Bu arada Münih'te aralık ayı, stadyum buz gibi olur. Slavia'lılar bir de üşüyecek."],
        [2, 'Abi ben İstanbul\'da üşüyorum, sabah metrobüste yirmi dakika ayakta bekledim.'],
        [1, 'Bizim zamanımızda maça yürüyerek giderdik, kar kış dinlemezdik!', true],
        [0, "Hocam yine 'bizim zamanımızda' moduna girdi, kaçalım. Şaka şaka, konuya dönüyoruz.", true]
      ],
      data: [
        'Birinci veri, kazanma ihtimali. Oranlara göre Bayern yüzde seksen iki, Slavia sadece yüzde altı.',
        'İkinci veri, isabetli şut. Bayern maç başı yedi buçuk isabetli şut çekiyor, Slavia beşi bile bulmuyor.',
        "Üçüncü veri, seriler. Bayern evinde kırk maçtır yenilmiyor. Slavia ise Şampiyonlar Ligi'nde on iki deplasmanın hiçbirini kazanamadı."
      ],
      close: [
        ['X', 'Bu tabloda sürpriz beklemek zor. Tek risk Slavia\'nın duran topları.', 2],
        ['Y', 'O zaman ilk tercihimiz net: Bayern kazanır.', -1, true]
      ]
    },
    {
      pre: [
        [0, 'Hocam, çayınız soğudu. Yenisini söyleyelim mi?'],
        [1, 'Söyleyin, ama bu sefer şekersiz. Doktor kızıyor.'],
        [2, 'Doktor kızıyor ama Barcelona gol atınca iki şeker birden atarsınız, biliyoruz hocam.', true],
        [1, 'Sen istatistiğine bak evladım, benim şekerimi sayma!', true]
      ],
      open: [
        [0, 'Neyse, ikinci maçımız İspanya\'da: Villarreal – Sabah.'],
        [2, 'Kâğıt üstünde günün en tek taraflı maçlarından biri.'],
        [1, 'Ama Villarreal evinde pek parlak değil, PSG\'ye altı gol yedi. Onu da unutmayalım.']
      ],
      data: [
        'Birinci veri, kazanma ihtimali. Villarreal yüzde seksen iki, Sabah yüzde altı.',
        'İkinci veri, savunma. Sabah maç başı neredeyse on isabetli şut yiyor. Villarreal\'de bu sayı beş buçuk.',
        'Üçüncü veri, form. Villarreal tüm kulvarlarda dört maçtır kazanıyor. Sabah son üç Avrupa maçında on gol yedi.'
      ],
      close: [
        ['X', 'Sabah bir teselli golü bulabilir, ama maç Villarreal\'in.', 1],
        ['Y', 'İkinci tercihimiz belli: Villarreal kazanır.', -1, true]
      ]
    },
    {
      open: [
        [0, 'Ve gecenin dev maçı: Barcelona – Manchester City. Burada kazananı değil, başka bir şeyi seçtik.'],
        [1, 'Aynen öyle. Sonuç açık değil, ama bu maçta gol bol olur.'],
        [2, 'Üstelik Barcelona\'da Yamal, Pedri ve De Jong yok. Orta saha dengesi bozulabilir.']
      ],
      chat: [
        [1, 'Ozan, saçına ne sürdün evladım? Işıklar yansıyor, gözüm kamaştı.', true],
        [2, 'Hocam bu doğal. Rüzgârda bile bozulmuyor.'],
        [0, 'Bozulmuyor çünkü yarım kutu jöle var. Tamam, gülmeyi bırakalım, işimize dönelim.', true]
      ],
      data: [
        'Birinci veri, gol ortalaması. Barcelona Avrupa\'da maç başı üç buçuk gol atıyor, City neredeyse üç.',
        'İkinci veri, karşılıklı gol. Barcelona\'nın son on iki maçının on birinde iki takım da gol buldu. City yedi maçtır gol atıyor.',
        'Üçüncü veri, model. Bu maçta iki buçuk üst ihtimali yüzde yetmiş dokuz.'
      ],
      close: [
        ['X', 'Karşıda Haaland var, Barcelona\'nın hücumu da çok üretken. Gol yağmuru bekliyorum.', 1],
        ['Y', 'Üçüncü tercihimiz: Barcelona – City, iki buçuk üst.', -1, true]
      ]
    }
  ];

  blocks.forEach((b, m) => {
    const P = presenters[m];
    const others = [0, 1, 2].filter(i => i !== P);
    const role = r => r === 'P' ? P : r === 'X' ? others[0] : r === 'Y' ? others[1] : r;
    (b.pre || []).forEach(([s, text, laugh]) => add(s, text, { type: 'match', m: m - 1, rows: 3, hl: -1, verdict: true, hold: true }, laugh));
    b.open.forEach(([s, text]) => add(s, text, { type: 'match', m, rows: 0, hl: -1 }));
    (b.chat || []).forEach(([s, text, laugh]) => add(s, text, { type: 'match', m, rows: 0, hl: -1 }, laugh));
    const ho = handover(P), last = L[L.length - 1];
    if (last.s === ho.s) last.text += ' ' + ho.text;          // aynı kişi art arda konuşmasın
    else add(ho.s, ho.text, { type: 'match', m, rows: 0, hl: -1 });
    b.data.forEach((text, r) => add(P, text, { type: 'match', m, rows: r + 1, hl: r, data: true }));
    b.close.forEach(([r, text, hl, verdict]) => add(role(r), text, { type: 'match', m, rows: 3, hl, verdict: !!verdict }));
  });

  // KAPANIŞ
  add(0, "Özetleyelim: Bayern kazanır, Villarreal kazanır, Barcelona – City'de iki buçuk üst. Hocam, son söz?", { type: 'outro' });
  add(1, 'Bunlar ihtimal, kesinlik değil. Keyifle izleyin, sorumlu oynayın.', { type: 'outro' });
  add(2, 'Ben de çayımı bitirip metrobüse koşuyorum, yine ayakta gideceğim.', { type: 'outro' }, true);
  add(0, "Maç Masası'ndan bu akşamlık bu kadar. İyi seyirler!", { type: 'outro' });

  window.SCRIPT = L;
  window.MATCHES = MATCHES;
  window.PRESENTERS = presenters;
  window.CHAR_NAMES = NAMES;
})();
