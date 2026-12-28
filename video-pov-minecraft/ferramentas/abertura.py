"""Monta a abertura de 3 segundos do "amigo" (creeper na cara + título falado + BUM) e troca só os trechos refilmados, sem recomprimir o resto.
Uso: abertura.py <pasta com os quadros novos> <vídeo anterior> <saída>"""
import json, os, shutil, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent)); import legenda
from estudio import ler, nivelar, pontas
from conferir_som import confere
P, velho, saida = map(Path, sys.argv[1:]); R = Path(__file__).resolve().parent.parent; SR = 48000; A0, A1, BUM = 945, 1036, 33.1; fps = 30
def rode(*a): subprocess.run([str(x) for x in a], check=True)
def wav(f): w = wave.open(str(f)); assert w.getframerate() == SR; return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32767
def grava(f, x):
    with wave.open(str(f), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
novo = P / 'quadros'; N = len(json.load(open(P / 'cena.json'))['quadros']); T = P.parent / (P.name + '_abre'); shutil.rmtree(T, ignore_errors=True); (T / 'quadros').mkdir(parents=True)
# ---- abertura
for i in range(A0, A1): shutil.copy(novo / f'{i:05d}.png', T / 'quadros' / f'{i - A0:05d}.png')
c = json.loads((P / 'camadas.json').read_text()); b = BUM - A0 / fps; (T / 'camadas.json').write_text(json.dumps(dict(cor=c['cor'], brilho=c['brilho'], linhas=[[0, b]], clarao=[[b - .04, .04, .45, 1.0]])))
pal = json.load(open(R / 'cenas/amigo/vozes/e.json'))[:6]; t0 = .02 - pal[0][1] + .03; j = [('Como é', 0, 1), ('ser', 2, 2), ('amigo', 3, 3), ('do JUCA.', 4, 5)]
legenda.escrever(T, [('eu', max(0, pal[a][1] + t0), (pal[z + 1][1] if z < 5 else pal[z][2] + .12) + t0, w) for w, a, z in j], {'eu': ('#c22f2f', .83)})
som = wav(P / 'som.wav'); x = som[int(A0 / fps * SR):int(A1 / fps * SR)].copy(); v = nivelar(pontas(ler(R / 'cenas/amigo/vozes/e.mp3', .26, 2.1)), .15)[:len(x)]; x[:len(v)] = x[:len(v)] * .5 + v; k = int(.12 * SR); x[-k:] *= np.linspace(1, 0, k); x[:200] *= np.linspace(0, 1, 200); grava(T / 'som.wav', np.tanh(x * 1.1))
F = Path(__file__).parent / 'finalizar.py'; rode('python3', F, T, T / 'v.mp4', '')
# ---- corpo com os trechos novos (o que não foi refilmado entra preto e é descartado)
Image.new('RGB', Image.open(novo / '00000.png').size).save(P / 'vazio.png')
for i in range(N):
    if not (novo / f'{i:05d}.png').exists(): (novo / f'{i:05d}.png').symlink_to(P / 'vazio.png')
CORTES = [83 / fps, 38.4, 41.6, 56.3, 60.9]; os.environ['CORTES'] = ','.join(f'{q:.4f}' for q in CORTES); rode('python3', F, P, P / 'v.mp4', '')
# ---- costura nos cortes de câmera
for n, f in (('novo', P / 'v.mp4'), ('velho', velho)): rode('ffmpeg', '-y', '-v', 'error', '-i', f, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_times', ','.join(f'{q - .01:.4f}' for q in CORTES), '-reset_timestamps', '1', T / f'{n}_%d.mp4')
lista = [T / 'v0.mp4'] + [T / f'{"novo" if i % 2 == 0 and i < 5 else "velho"}_{i}.mp4' for i in range(6)]; rode('ffmpeg', '-y', '-v', 'error', '-i', T / 'v.mp4', '-map', '0:v', '-c', 'copy', lista[0])
for f in lista: print(f.name, subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip())
assert sum(int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout) for f in lista) == N + A1 - A0, 'emenda errada'
(T / 'l.txt').write_text(''.join(f"file '{f}'\n" for f in lista)); grava(T / 'tudo.wav', np.concatenate([wav(T / 'som.wav'), som]))
rode('ffmpeg', '-y', '-v', 'error', '-i', T / 'tudo.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,pan=stereo|c0=c0|c1=c0', T / 'pronto.wav')
rode('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', T / 'l.txt', '-i', T / 'pronto.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', saida); confere(T / 'tudo.wav', saida)
