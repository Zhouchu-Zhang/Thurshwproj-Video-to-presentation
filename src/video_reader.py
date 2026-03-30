import cv2

class VideoReader:
    def __init__(self, path):
        self.path = path

    def extract_frames(self, step=30):
        cap = cv2.VideoCapture(self.path)
        frames = []
        index = 0

        if not cap.isOpened():
            raise FileNotFoundError(f"Cannot open video: {self.path}")

        while True:
            ret, frame = cap.read()
            if not ret:
                break
            if index % step == 0:
                frames.append((index, frame))
            index += 1

        cap.release()
        return frames