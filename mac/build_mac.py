#!/usr/bin/env python3
"""
build_mac.py

Gera "SnapYou.app" a partir de ../app_baixar_video.pyw. O ffmpeg (pacote
imageio-ffmpeg) e o Deno vao embutidos, entao o app roda em qualquer Mac sem
precisar instalar Python, yt-dlp, Deno ou ffmpeg.

So funciona rodando no proprio Mac (o PyInstaller nao faz build cruzado).

Uso:
    cd mac
    pip3 install pyinstaller "yt-dlp[default]" deno imageio-ffmpeg customtkinter pillow
    python3 build_mac.py

Depois, copie "dist/SnapYou.app" para a pasta Aplicativos.
"""

import os
import shutil
import sys
import tempfile

if sys.platform != "darwin":
    sys.exit("build_mac.py so roda no macOS. No Windows, use build_exe.py.")

import PyInstaller.__main__

# Deno e yt-dlp-ejs sao necessarios para o YouTube; sem eles o app sairia quebrado.
try:
    import yt_dlp_ejs  # noqa: F401
    from deno import find_deno_bin
except ImportError:
    raise SystemExit('Falta um pacote. Rode: python -m pip install --upgrade "yt-dlp[default]" deno')

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

# ffmpeg pronto, do pacote imageio-ffmpeg: nao depende do Homebrew e roda em
# Macs mais antigos. O pacote nao traz o ffprobe; o yt-dlp usa o ffmpeg no lugar.
try:
    from imageio_ffmpeg import get_ffmpeg_exe
except ImportError:
    raise SystemExit("Falta um pacote. Rode: python3 -m pip install imageio-ffmpeg")

# o app procura um arquivo chamado "ffmpeg", e o do pacote tem outro nome
ffmpeg_exe = os.path.join(tempfile.mkdtemp(), "ffmpeg")
shutil.copy2(get_ffmpeg_exe(), ffmpeg_exe)
os.chmod(ffmpeg_exe, 0o755)

args = [
    os.path.join(RAIZ, "app_baixar_video.pyw"),
    "--noconfirm",
    "--clean",
    "--onefile",
    "--windowed",
    "--name", "SnapYou",
    "--distpath", os.path.join(AQUI, "dist"),
    "--workpath", os.path.join(AQUI, "build"),
    "--specpath", AQUI,
    "--icon", os.path.join(RAIZ, "icone.icns"),
    "--collect-all", "yt_dlp",
    "--collect-all", "yt_dlp_ejs",
    "--collect-all", "customtkinter",
]

args += ["--add-binary", f"{ffmpeg_exe}:ffmpeg"]

args += ["--add-binary", f"{find_deno_bin()}:deno"]

print("Gerando o aplicativo (pode levar alguns minutos)...\n")
PyInstaller.__main__.run(args)

destino = os.path.join(AQUI, "dist", "SnapYou.app")
if os.path.isdir(destino):
    print(f"\nPronto: {destino}")

    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    if os.path.isdir(desktop):
        try:
            copia = os.path.join(desktop, "SnapYou.app")
            if os.path.isdir(copia):
                shutil.rmtree(copia)
            shutil.copytree(destino, copia)
            print(f"Copiado para a Area de Trabalho: {copia}")
        except Exception as e:
            print(f"Nao consegui copiar para a Area de Trabalho automaticamente: {e}")
else:
    print("\nAlgo deu errado: o aplicativo nao foi encontrado em dist/.")
