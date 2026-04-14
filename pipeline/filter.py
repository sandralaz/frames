import cv2
import os

def is_useless_frame(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray.mean() < 10

def filter_frames(frames_dir):
    valid_frames = []

    for file in os.listdir(frames_dir):
        path = os.path.join(frames_dir, file)

        image = cv2.imread(path)

        if image is None:
            continue

        if not is_useless_frame(image):
            valid_frames.append(path)
        else:
            os.remove(path)  # eliminar basura

    return valid_frames