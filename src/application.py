from recognizer import MockRecognizer

class Application:
    def __init__(self):
        self.recognizer = MockRecognizer()
        self.frames = []
        self.slides = []

    def uploadVideo(self, path):
        self.video_path = path

    def readFrames(self):
        self.frames = ["frame_001", "frame_002", "frame_003"]
        return self.frames

    def selectBorders(self, frame):
        return (10, 10, 300, 200)

    def processFrame(self, frame):
        border = self.selectBorders(frame)
        slide = self.recognizer.recognize(frame, border)
        self.slides.append(slide)
        return slide