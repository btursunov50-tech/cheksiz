"""ovoz.wav ni BIP (1000 Hz) bo'yicha 14 qatorga bo'ladi, ichki uzun pauzalarni 0.45 s ga qisqartiradi -> qNN.wav"""
import os, numpy as np, soundfile as sf, librosa
D = os.path.dirname(os.path.abspath(__file__))
y, sr = sf.read(os.path.join(D, "ovoz.wav"))
h = 480; S = np.abs(librosa.stft(y.astype(np.float32), n_fft=4096, hop_length=h)); f = librosa.fft_frequencies(sr=sr, n_fft=4096)
r = S[(f > 980) & (f < 1020)].sum(0) / (S.sum(0) + 1e-9); on = r > 0.5
B, i = [], 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and on[j]: j += 1
        if (j - i) * h / sr > 0.15: B.append((i * h / sr, j * h / sr))
        i = j
    else: i += 1
assert len(B) == 13, len(B)
E = [0] + [x for b in B for x in b] + [len(y) / sr]
fr = 0.02; n = int(fr * sr); rms = np.array([np.sqrt(np.mean(y[k:k + n] ** 2)) for k in range(0, len(y) - n, n)])
db = 20 * np.log10(rms + 1e-9); loud = db > -40
for q in range(14):
    a, c = E[2 * q] + 0.05, E[2 * q + 1] - 0.05
    ia, ic = int(a / fr), int(c / fr); idx = [k for k in range(ia, ic) if loud[k]]
    s0, s1 = idx[0], idx[-1] + 1
    keep, run = [], 0
    for k in range(s0, s1):
        run = run + 1 if not loud[k] else 0
        if run <= int(0.45 / fr): keep.append(k)
    seg = np.concatenate([y[k * n:(k + 1) * n] for k in keep])
    seg = np.concatenate([np.zeros(int(0.05 * sr)), seg, np.zeros(int(0.1 * sr))])
    sf.write(os.path.join(D, f"q{q + 1:02d}.wav"), seg, sr)
    print(q + 1, f"asl {(s1 - s0) * fr:.2f} s -> {len(seg) / sr:.2f} s")
