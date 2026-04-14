import subprocess
import os

def extract_frames(video_path, output_dir, fps=2):
    os.makedirs(output_dir, exist_ok=True)

    # Evitar reprocesar si ya existen frames
    if os.listdir(output_dir):
        print(f"Frames ya existen en {output_dir}, saltando extracción.")
        return output_dir

    cmd = [
        "ffmpeg",
        "-i", video_path,
        "-vf", f"fps={fps}",
        "-hide_banner",
        "-loglevel", "error",
        f"{output_dir}/frame_%06d.png"
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    # Manejo de errores
    if result.returncode != 0:
        raise RuntimeError(f"Error en FFmpeg: {result.stderr}")

    return output_dir