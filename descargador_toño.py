import os
import sys
import subprocess
import platform
import tkinter as tk
from tkinter import messagebox, filedialog
from pathlib import Path


# === 🧰 FUNCIONES DE INSTALACIÓN ===

def run_command(cmd):
    """Ejecuta comandos con salida visible"""
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error ejecutando: {cmd}\n{e}")
        return False
    return True


def verificar_dependencias():
    """Verifica yt-dlp y ffmpeg, e instala si faltan"""
    sistema = platform.system()

    # Verificar yt-dlp
    try:
        subprocess.run(["yt-dlp", "--version"], check=True, stdout=subprocess.DEVNULL)
    except Exception:
        messagebox.showinfo("Instalando yt-dlp", "Instalando yt-dlp, por favor espera...")
        if sistema == "Linux":
            run_command([sys.executable, "-m", "pip", "install", "-U", "yt-dlp", "--break-system-packages"])
        else:
            run_command([sys.executable, "-m", "pip", "install", "-U", "yt-dlp"])

    # Verificar ffmpeg
    try:
        subprocess.run(["ffmpeg", "-version"], check=True, stdout=subprocess.DEVNULL)
    except Exception:
        if sistema == "Linux":
            messagebox.showinfo("Instalando FFmpeg", "Instalando FFmpeg automáticamente...")
            run_command(["sudo", "apt", "install", "-y", "ffmpeg"])
        else:
            messagebox.showerror(
                "Error",
                "FFmpeg no está instalado.\nPor favor descárgalo de:\nhttps://ffmpeg.org/download.html"
            )
            sys.exit(1)


# === 🎵 DESCARGA ===

def descargar():
    """Descarga la música desde YouTube"""
    url = entrada_url.get().strip()
    carpeta = entrada_carpeta.get().strip()

    if not url:
        messagebox.showwarning("Atención", "Por favor, pega un enlace de YouTube.")
        return

    if not carpeta:
        carpeta = str(Path.home() / "Música")

    Path(carpeta).mkdir(parents=True, exist_ok=True)

    cmd = [
        "yt-dlp", "-x", "--audio-format", "mp3",
        "--add-metadata", "--embed-thumbnail",
        "-o", os.path.join(carpeta, "%(artist)s - %(title)s.%(ext)s"),
        url
    ]

    try:
        messagebox.showinfo("Descargando 🎧", "La descarga ha comenzado. Por favor espera...")
        subprocess.run(cmd)
        messagebox.showinfo("Éxito 🎶", f"Descarga completada.\nLa canción está en:\n{carpeta}")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# === 💻 INTERFAZ GRÁFICA ===

ventana = tk.Tk()
ventana.title("🎧 Descargador Toño - YouTube a MP3")
ventana.geometry("460x260")
ventana.resizable(False, False)

tk.Label(ventana, text="Pega el enlace de YouTube:", font=("Arial", 11)).pack(pady=5)
entrada_url = tk.Entry(ventana, width=55)
entrada_url.pack(pady=5)

tk.Label(ventana, text="Carpeta de destino:", font=("Arial", 11)).pack(pady=5)
frame_carpeta = tk.Frame(ventana)
frame_carpeta.pack(pady=5)

entrada_carpeta = tk.Entry(frame_carpeta, width=40)
entrada_carpeta.pack(side=tk.LEFT, padx=10)


def seleccionar_carpeta():
    ruta = filedialog.askdirectory()
    if ruta:
        entrada_carpeta.delete(0, tk.END)
        entrada_carpeta.insert(0, ruta)


tk.Button(frame_carpeta, text="Examinar", command=seleccionar_carpeta).pack(side=tk.LEFT)
tk.Button(ventana, text="Descargar 🎵", bg="#4CAF50", fg="white", width=20, command=descargar).pack(pady=15)

# === 🚀 AUTO-INSTALADOR DE DEPENDENCIAS ===
verificar_dependencias()

try:
    ventana.mainloop()
except KeyboardInterrupt:
    print("\n👋 Programa cerrado por el usuario. ¡Hasta luego, Toño!")
