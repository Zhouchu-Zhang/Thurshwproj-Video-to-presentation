import os
import cv2
from video_reader import VideoReader
from border_selector import BorderSelector
from recognizer import MockRecognizer
from presentation_builder import PresentationBuilder
from exporter import Exporter

VIDEO_PATH = "C:/Users/liarz/Desktop/thursday hw/src/video_test.mp4"
OUT_DIR = "frames"
OUT_MD = "presentation.md"

def main():
    if not os.path.exists(VIDEO_PATH):
        print("File not found")
        return

    os.makedirs(OUT_DIR, exist_ok=True)

    reader = VideoReader(VIDEO_PATH)
    selector = BorderSelector()
    recognizer = MockRecognizer()
    builder = PresentationBuilder()
    exporter = Exporter()

    slides = []
    frames = reader.extract_frames(step=60)

    for idx, frame in frames:
        border = selector.detect_or_select(frame)
        preview = selector.draw_border(frame, border)

        img_path = os.path.join(OUT_DIR, f"frame_{idx}.png")
        cv2.imwrite(img_path, preview)

        slide = recognizer.recognize(frame, border)
        slide.image_path = img_path
        slides.append(slide)
        # border = selector.detect_or_select(frame)
        # preview = selector.draw_border(frame, border)
        #
        # # 1. 保存带框预览图（调试用）
        # preview_path = os.path.join(OUT_DIR, f"frame_{idx}_preview.png")
        # cv2.imwrite(preview_path, preview)
        #
        # # 2. 真正裁剪框内区域（最终结果用）
        # x1, y1, x2, y2 = border
        # cropped = frame[y1:y2, x1:x2]
        #
        # crop_path = os.path.join(OUT_DIR, f"frame_{idx}_crop.png")
        # cv2.imwrite(crop_path, cropped)
        #
        # # 3. recognizer 仍然可以用原图+边界，或者直接用 cropped
        # # slide = recognizer.recognize(frame, border)
        # slide = recognizer.recognize(cropped, None)
        #
        # # 4. presentation 里使用裁剪图，而不是整帧预览图
        # slide.image_path = crop_path.replace("\\", "/")
        # slides.append(slide)

    md = builder.build_marp(slides)
    exporter.export_markdown(OUT_MD, md)
    print("Presentation saved to", OUT_MD)

if __name__ == "__main__":
    main()