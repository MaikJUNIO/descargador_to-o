import os
import sys
import platform
import subprocess
import urllib.request
import zipfile
import shutil
from pathlib import Path

# ========== UTILIDADES ==========
def run(cmd, check=True):
    """Ejecuta un comando y muestra salida legible."""
    print(f"\n→ Ejecutando: {cmd}")
    return subprocess.run(cmd, shell=True, check=check)

def descargar(url, destino):
    """Descarga un archivo desde internet."""
    print(f"⏬ Descargando: {url}")
    urllib.request.urlretrieve(url, destino)
    print(f"✅ Descargado en: {destino}")

# ========== INSTALACIÓN DEPENDENCIAS ==========
def instalar_yt_dlp(python_path):
    try:
        subprocess.run([python_path, "-m", "yt_dlp", "--version"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("✅ yt-dlp ya está instalado")
    except Exception:
        print("⏬ Instalando yt-dlp...")
        run(f"{python_path} -m pip install -U yt-dlp --break-system-packages")

def instalar_ffmpeg_windows():
    ffmpeg_bin = Path("C:/ffmpeg/bin")
    if ffmpeg_bin.exists():
        print("✅ FFmpeg ya está instalado")
        return
    print("⏬ Descargando FFmpeg para Windows...")
    url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
    zip_path = "ffmpeg.zip"
    descargar(url, zip_path)
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall("C:/")
    extracted = next(Path("C:/").glob("ffmpeg-*"))
    extracted.rename("C:/ffmpeg")
    os.remove(zip_path)
    print("✅ FFmpeg instalado correctamente en C:\\ffmpeg")

def instalar_ffmpeg_linux():
    print("🔍 Verificando FFmpeg en Linux...")
    if shutil.which("ffmpeg"):
        print("✅ FFmpeg ya está instalado")
    else:
        print("⏬ Instalando FFmpeg con apt...")
        run("sudo apt update && sudo apt install ffmpeg -y")

# ========== ENTORNO VIRTUAL ==========
def preparar_entorno():
    if not Path("venv_auto").exists():
        print("⚙️ Creando entorno virtual...")
        run(f"{sys.executable} -m venv venv_auto")
    else:
        print("✅ Entorno virtual ya existe")

    sistema = platform.system()
    python_path = (
        "./venv_auto/bin/python" if sistema != "Windows" else "venv_auto\\Scripts\\python.exe"
    )

    run(f"{python_path} -m ensurepip --upgrade")
    return python_path

# ========== PROGRAMA PRINCIPAL ==========
def main():
    print("💜 Instalador automático de Descargador Toño 💜\n")

    sistema = platform.system()
    print(f"🖥️ Sistema detectado: {sistema}")

    python_path = preparar_entorno()

    instalar_yt_dlp(python_path)

    if sistema == "Windows":
        instalar_ffmpeg_windows()
    elif sistema == "Linux":
        instalar_ffmpeg_linux()
    else:
        print("⚠️ Sistema no soportado.")
        sys.exit(1)

    print("\n🚀 Todo listo. Iniciando Descargador Toño...\n")
    run(f"{python_path} descargador_toño.py")

# ========== EJECUCIÓN ==========
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Instalación cancelada por el usuario. ¡Hasta luego, Toño!")
