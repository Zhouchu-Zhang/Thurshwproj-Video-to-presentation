import cv2

class BorderSelector:
    def detect_or_select(self, frame):
        h, w = frame.shape[:2]
        # mock border: central rectangle
        x1 = int(w * 0.1)
        y1 = int(h * 0.1)
        x2 = int(w * 0.9)
        y2 = int(h * 0.9)
        return (x1, y1, x2, y2)

    def draw_border(self, frame, border):
        x1, y1, x2, y2 = border
        view = frame.copy()
        cv2.rectangle(view, (x1, y1), (x2, y2), (0, 255, 0), 2)
        return view