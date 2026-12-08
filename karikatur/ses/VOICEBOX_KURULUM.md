# Voicebox kurulumu (bulut oturumu)

Voicebox (https://github.com/jamiepine/voicebox) bu oturumda `/home/user/voicebox` altına kuruldu.

## Ne yapıldı
- Python 3.12 sanal ortamı: `backend/venv`
- Bağımlılıklar PyPI'dan kuruldu (download.pytorch.org bu ağda kapalı olduğu için).
- LuxTTS motoru kurulmadı (bağımlılığı k2-fsa.github.io'dan geliyor, ağda kapalı). Türkçe için gereken Chatterbox etkilenmiyor.
- `setuptools<81` sabitlendi: Chatterbox'ın filigran paketi (resemble-perth) `pkg_resources` istiyor.
- Web arayüzü `web/dist` olarak derlendi, `frontend` bağlantısıyla sunucu tarafından sunuluyor.
- Ortamda GPU yok; her şey CPU'da çalışıyor (Chatterbox: ~8 sn ses ≈ 1 dk).

## Ağ
Proje ortamı `untitled-voicebox` oluşturuldu; Hugging Face model indirme adresleri izinli:
huggingface.co, cdn-lfs.huggingface.co, cdn-lfs-us-1.hf.co, cas-bridge.xethub.hf.co, transfer.xethub.hf.co, cas-server.xethub.hf.co, us.aws.cdn.hf.co

## Sunucuyu başlatma
```bash
cd /home/user/voicebox && HF_HUB_DISABLE_XET=1 backend/venv/bin/uvicorn backend.main:app --host 127.0.0.1 --port 17493
```

## Ses üretme (vb.py)
```bash
/home/user/voicebox/backend/venv/bin/python vb.py <profil_id> "Türkçe metin" tr chatterbox cikti.wav
```
Profil oluşturma: `POST /profiles` (voice_type: cloned, language: tr), referans kayıt: `POST /profiles/{id}/samples` (file + reference_text).
