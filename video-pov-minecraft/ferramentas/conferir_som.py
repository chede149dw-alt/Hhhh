#!/usr/bin/env python3
"""conferir_som.py <som.wav original> <video.mp4>: compara segundo a segundo e acusa se faltar ou andar algum pedaço"""
import subprocess, sys
import numpy as np
def ler(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-ac', '1', '-ar', '4000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def confere(original, video):
    a, b = ler(original), ler(video); W, N, ruim = 6000, 1 << 20, []; A = np.fft.rfft(a, N); E = np.sqrt(np.maximum(np.convolve(a ** 2, np.ones(W), 'full')[W - 1:W - 1 + len(a)], 1e-3))
    for i in range(0, len(b) - W, W):
        x = b[i:i + W]; c = np.fft.irfft(A * np.conj(np.fft.rfft(x, N)))[:len(a)] / E[:len(a)] / (np.sqrt((x ** 2).sum()) + 1e-6); k = int(c.argmax())
        if abs(k - i) > 200 and c[k] > c[min(i, len(c) - 1)] * 1.25 and c[k] > .5: ruim.append((round(i / 4000, 1), round((k - i) / 4000, 2)))
    falta = len(a) / 4000 - len(b) / 4000
    print(f'som: original {len(a) / 4000:.1f}s, no vídeo {len(b) / 4000:.1f}s;', 'TUDO NO LUGAR' if abs(falta) < .15 and not ruim else f'PROBLEMA: falta {falta:.1f}s, fora do lugar {ruim[:6]}'); return abs(falta) < .15 and not ruim
if __name__ == '__main__': sys.exit(0 if confere(sys.argv[1], sys.argv[2]) else 1)
