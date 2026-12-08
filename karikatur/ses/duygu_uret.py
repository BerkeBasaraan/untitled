"""Chatterbox ile duygu ayarlı Türkçe replik üretir (Voicebox sunucusu sabit 0.5 kullanıyor).
Kullanım: python duygu_uret.py referans.wav cikti_klasoru
exaggeration: duygu yoğunluğu (0.5 nötr, 0.8-1.2 coşkulu)
cfg_weight: düşük değer daha serbest ve canlı tempo (0.3 civarı)"""
import sys, torch, soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

ref, out = sys.argv[1], sys.argv[2]
LINES = {
  "00_acilis": "İyi akşamlar, Maç Masası'na hoş geldiniz! Şampiyonlar Ligi'nde altıncı hafta var. Dokuz maçın içinden en sağlam gördüğümüz üç maçı seçtik.",
  "02_takilma": "Hocam garanti yok diyorsunuz ama geçen hafta 'bu maç kesin' diye masaya vurdunuz, çay bardağı devrildi.",
  "07_coskulu": "Favori ne kelime! Bu kadro eksikle bile Slavia'dan iki gömlek üstün.",
  "20_sitem": "Sen istatistiğine bak evladım, benim şekerimi sayma!",
}
SETTINGS = {
  "a_notr":    dict(exaggeration=0.5, cfg_weight=0.5, temperature=0.8),
  "b_duygulu": dict(exaggeration=0.9, cfg_weight=0.3, temperature=0.85),
  "c_cok":     dict(exaggeration=1.2, cfg_weight=0.25, temperature=0.9),
}
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for name, text in LINES.items():
    for sname, kw in SETTINGS.items():
        torch.manual_seed(7)
        wav = m.generate(text, language_id="tr", audio_prompt_path=ref, **kw)
        p = f"{out}/{name}_{sname}.wav"
        sf.write(p, wav.squeeze().cpu().numpy(), m.sr); print(p, flush=True)
