import os
from pipeline.extract import extract_frames
from pipeline.filter import filter_frames  # 👈 nuevo

def process_video(video_path):
    name = os.path.splitext(os.path.basename(video_path))[0]
    frames_dir = f"frames/{name}"

    # 1. Extraer frames
    extract_frames(video_path, frames_dir)

    # 2. Filtrar frames inútiles
    valid_frames = filter_frames(frames_dir)

    print(f"Frames válidos: {len(valid_frames)}")
    print(f"Frames guardados en: {frames_dir}")

if __name__ == "__main__":
    process_video("input/video1.mp4")