# LinkedIn Yeni İlan Botu

Her 5 dakikada bir LinkedIn'de **son 1 saatte yayınlanan** ilanları arar,
anahtar kelimelerine uyanları **Telegram'dan** sana gönderir. Aynı ilan iki kez gelmez.

```
🆕 Junior Java Developer
🏢 Acme Teknoloji
📍 İstanbul, Türkiye
🕒 3 dakika önce
🔗 İlana git
```

## 1. Telegram botunu oluştur (2 dakika)

1. Telegram'da **@BotFather**'a yaz → `/newbot` → bir isim ver.
   Sana verdiği **token**'ı kopyala (`123456:ABC-...` gibi).
2. Yeni botuna Telegram'dan bir mesaj at (ör. "merhaba").
3. Tarayıcıda şu adresi aç (TOKEN yerine kendi token'ını yaz):
   `https://api.telegram.org/botTOKEN/getUpdates`
   Çıkan yazıda `"chat":{"id": 123456789` kısmındaki sayı senin **chat id**'n.

## 2. Ayarlarını yap

`config.yaml` dosyasını aç:

- `searches` → LinkedIn'de ne aranacak, hangi şehirde (`OR` ile birleştir).
- `title_keywords` → ilan başlığında bunlardan biri geçmeli.
- `exclude_keywords` → başlıkta bunlar geçerse ilan elenir (ör. senior).

## 3a. GitHub'da otomatik çalıştır (bilgisayarın kapalıyken de çalışır)

1. Repo → **Settings → Secrets and variables → Actions → New repository secret**:
   - `TELEGRAM_BOT_TOKEN` = BotFather'ın verdiği token
   - `TELEGRAM_CHAT_ID` = chat id'n
2. Bu dosyalar **ana dala (master)** gelmeli: GitHub zamanlanmış görevleri
   sadece ana daldan çalıştırır.
3. **Actions** sekmesi → "LinkedIn yeni ilan botu" → **Run workflow** ile ilk denemeyi yap.

Notlar:
- Repo herkese açık olduğu için GitHub Actions ücretsiz.
- GitHub 5 dakikalık zamanlamayı yoğunlukta 5–15 dk geciktirebilir.
- Repoda 60 gün hiç değişiklik olmazsa GitHub zamanlamayı durdurur;
  Actions sekmesinden tekrar açman yeterli.
- Ayarlar `config.yaml` içinde ve repo herkese açık, yani aradığın kelimeleri
  başkaları da görebilir. Token'ların Secrets'ta olduğu için gizli kalır.

## 3b. Kendi bilgisayarında çalıştır (tam 5 dakikada bir)

```bash
cd job_bot
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN="..."  TELEGRAM_CHAT_ID="..."
python -m job_bot --loop 300
```

Göndermeden sadece denemek için: `python -m job_bot --dry-run`
(Windows'ta `export` yerine `set TELEGRAM_BOT_TOKEN=...`)

## Bilmen gerekenler

- Bot LinkedIn'e **giriş yapmaz**; herkese açık iş arama sayfasını okur.
  Hesabın risk altında değildir. Ancak LinkedIn otomatik erişime izin vermez
  ve çok sık istek gelirse geçici olarak engelleyebilir (429 hatası).
  Bu yüzden arama sayısını az tut (2–3 arama yeterli).
- LinkedIn sayfa yapısını değiştirirse bot ilan bulamayabilir; o zaman
  `job_bot/linkedin.py` güncellenmeli.

## Testler

```bash
pip install pytest && python -m pytest -q
```
