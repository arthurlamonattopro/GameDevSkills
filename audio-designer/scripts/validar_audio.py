#!/usr/bin/env python3
"""Valida nomes e, em WAV PCM 16 bits, pico, silêncio inicial e duração. Somente leitura."""
import array, re, sys, wave
from pathlib import Path

NOME = re.compile(r"^(sfx|ui|mus|amb|voz)_[a-z0-9]+(_[a-z0-9]+)*\.(wav|ogg|mp3)$")

def checar_wav(p):
    with wave.open(str(p), "rb") as w:
        if w.getsampwidth() != 2:
            return ["não é PCM 16 bits: sinal não analisado"]
        taxa, canais, n = w.getframerate(), w.getnchannels(), w.getnframes()
        a = array.array("h", w.readframes(n))
    if sys.byteorder == "big":
        a.byteswap()
    if not a:
        return ["arquivo vazio"]
    r = [f"duração {n / taxa:.2f}s"]
    pico = max(abs(x) for x in a)
    if pico >= 32767:
        r.append("AVISO: possível clipping")
    if pico < 300:
        r.append("AVISO: quase mudo")
    inicio = next((i for i, x in enumerate(a) if abs(x) > 300), len(a)) / canais / taxa
    if p.name.startswith(("sfx_", "ui_")) and inicio > 0.05:
        r.append(f"AVISO: {inicio * 1000:.0f} ms de silêncio no início")
    return r

pasta = Path(sys.argv[1])
if not pasta.is_dir():
    sys.exit(f"pasta não encontrada: {pasta}")
arquivos = [p for p in sorted(pasta.rglob("*")) if p.suffix.lower() in {".wav", ".ogg", ".mp3", ".flac", ".aiff"}]
if not arquivos:
    print("nenhum arquivo de áudio"); sys.exit(2)
erros = 0
for p in arquivos:
    r = [] if NOME.match(p.name) else ["ERRO: nome ou formato fora do padrão"]
    if p.suffix.lower() == ".wav":
        try:
            r += checar_wav(p)
        except (wave.Error, EOFError) as e:
            r.append(f"ERRO: não foi possível ler ({e})")
    erros += any(x.startswith("ERRO") for x in r)
    print(p.relative_to(pasta), "|", "; ".join(r) or "nome ok")
sys.exit(1 if erros else 0)
