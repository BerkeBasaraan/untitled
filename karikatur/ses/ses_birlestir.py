"""replikler/NN.wav -> ses.js (süreler + ağız zarfı) ve bolum_ses.wav (zaman çizelgesine yerleşmiş ses).
index.html'deki LEAD/GAP/TAIL ile aynı olmalı."""
import json, glob, numpy as np, soundfile as sf, os
LEAD, GAP, TAIL, FPS = 2.0, 0.35, 2.5, 30
here = os.path.dirname(os.path.abspath(__file__))
files = sorted(glob.glob(f"{here}/replikler/[0-9][0-9].wav"))
durs, envs, clips = [], [], []
for f in files:
    a, sr = sf.read(f, dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    clips.append(a); durs.append(round(len(a) / sr, 3))
    hop = sr // FPS
    rms = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a), hop)])
    ref = np.percentile(rms, 92) or 1
    e = np.clip(rms / ref, 0, 1) ** 0.8
    e[e < 0.12] = 0
    e = np.convolve(e, [0.25, 0.5, 0.25], "same")
    envs.append([round(float(x), 2) for x in e])
open(f"{here}/ses.js", "w").write("window.VOICE = " + json.dumps({"dur": durs, "env": envs}, separators=(",", ":")) + ";\n")
T = LEAD + sum(d + GAP for d in durs) - GAP + TAIL
out = np.zeros(int(T * sr) + sr, np.float32); cur = LEAD
for a, d in zip(clips, durs):
    k = int(round(cur * sr)); out[k:k + len(a)] += a; cur += d + GAP
peak = np.abs(out).max(); out = out / peak * 0.89 if peak else out
sf.write(f"{here}/bolum_ses.wav", out[:int(T * sr)], sr)
print(len(files), "replik, toplam", round(T, 2), "sn")
