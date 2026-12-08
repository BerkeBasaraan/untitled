"""Bölümün tüm repliklerini 'b' (duygulu) ayarıyla üretir.
Kullanım: python bolum_uret.py lines.json cikti_klasoru ref_kerem.wav ref_hoca.wav ref_ozan.wav"""
import sys, json, os, numpy as np, torch, soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
lines, out, refs = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3:6]
KW = dict(exaggeration=0.9, cfg_weight=0.3, temperature=0.85)
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for i, l in enumerate(lines):
    p = f"{out}/{i:02d}.wav"
    if os.path.exists(p): continue
    torch.manual_seed(100 + i)
    a = m.generate(l["text"], language_id="tr", audio_prompt_path=refs[l["s"]], **KW).squeeze().cpu().numpy()
    # baştaki/sondaki sessizliği kırp
    env = np.abs(a) > 0.02 * np.abs(a).max()
    idx = np.where(env)[0]
    a = a[max(0, idx[0] - 1200): idx[-1] + 2400]
    sf.write(p, a, m.sr); print(i, round(len(a) / m.sr, 2), flush=True)
print("DONE", flush=True)
