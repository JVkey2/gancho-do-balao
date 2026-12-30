"""Corta o começo do vídeo para o momento do impacto cair no segundo escolhido.

Uso: python acertar_tempo.py video.mp4 --segundo 6
     python acertar_tempo.py video.mp4 --segundo 6 --impacto 6.7   (se você já sabe o tempo)
"""
import argparse, pathlib, re, shutil, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("video")
ap.add_argument("--segundo", type=float, default=6)
ap.add_argument("--impacto", type=float)
a = ap.parse_args()

if not shutil.which("ffmpeg"):
    sys.exit("Não achei o ffmpeg. Instale e tente de novo.")
entrada = pathlib.Path(a.video)
if not entrada.is_file():
    sys.exit(f"Não achei o arquivo {entrada}")

impacto = a.impacto
if impacto is None:
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(entrada), "-an", "-vf",
         "select='gte(scene,0)',metadata=print:file=-", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    tempos = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stdout)]
    notas = [float(x) for x in re.findall(r"scene_score=([\d.]+)", r.stdout)]
    if not notas:
        sys.exit("Não consegui ler o vídeo.")
    maior = max(notas)
    if maior < 0.08:
        sys.exit("Não achei uma mudança brusca. Informe o tempo com --impacto.")
    impacto = tempos[notas.index(maior)]
    print(f"Impacto encontrado em {impacto:.2f} s")

corte = impacto - a.segundo
if corte < 0:
    sys.exit(f"O impacto acontece antes do segundo {a.segundo:g}. Use um valor menor em --segundo.")
saida = entrada.with_name(entrada.stem + f"-impacto-{a.segundo:g}s.mp4")
subprocess.run(
    ["ffmpeg", "-v", "error", "-y", "-ss", f"{corte:.3f}", "-i", str(entrada),
     "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", str(saida)], check=True)
print(f"Cortei {corte:.2f} s do começo. Pronto: {saida}")
