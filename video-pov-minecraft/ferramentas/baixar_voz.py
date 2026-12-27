"""Baixa uma voz gerada nesta conversa e o tempo de cada palavra. Uso: baixar_voz.py <registro.jsonl> <pasta> <id>=<nome> ..."""
import json, subprocess, sys
from pathlib import Path
reg, pasta, *itens = sys.argv[1:]; Path(pasta).mkdir(parents=True, exist_ok=True); T = open(reg).read().splitlines()
for it in itens:
    gid, n = it.split('='); achou = None
    for l in T:
        if gid not in l or 'fallback_download_url' not in l: continue
        for b in json.loads(l).get('message', {}).get('content', []):
            if not isinstance(b, dict) or b.get('type') != 'tool_result': continue
            c = b['content']; c = c if isinstance(c, str) else ''.join(x.get('text', '') for x in c)
            try: j = json.JSONDecoder().raw_decode(c[c.find('{'):])[0]
            except Exception: continue
            if j.get('media'): achou = j
    subprocess.run(['curl', '-sSf', '-o', f'{pasta}/{n}.mp3', achou['generation_links'][0]['fallback_download_url']], check=True); pal, tag = [], False
    for w in achou['media'][0]['words']:
        t = w['text']; tag = tag or t.startswith('[')
        if not tag: pal.append([t, w['start'], w['end']])
        if t.endswith(']'): tag = False
    json.dump(pal, open(f'{pasta}/{n}.json', 'w'), ensure_ascii=False)
    s = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{pasta}/{n}.mp3', '-af', 'silencedetect=n=-40dB:d=0.4', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ini = [float(x.split(': ')[1].split()[0]) for x in s.splitlines() if 'silence_start' in x]; fim = [float(x.split(': ')[1].split()[0]) for x in s.splitlines() if 'silence_end' in x]
    # frases = trechos entre silêncios, com as palavras de cada uma
    c = sorted([0.] + fim); f = sorted(ini + [pal[-1][2] + .3]); tr = []
    for a in c:
        b = next((x for x in f if x > a + .05), None)
        if b: tr.append((round(max(0, a - .04), 2), round(b + .1, 2), ' '.join(w[0] for w in pal if a - .15 <= w[1] < b)))
    print(n, *(f'\n   {a:6.2f} {b:6.2f}  {t}' for a, b, t in tr))
