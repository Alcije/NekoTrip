from pathlib import Path
from datetime import datetime


class CameraMemory:
    def __init__(self, config):
        self.config = config
        self.folder = Path("memories/photos")
        self.folder.mkdir(parents=True, exist_ok=True)

    def capture(self):
        now = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = self.folder / f"memory_{now}.txt"

        if not self.config.get("enable_real_camera", False):
            filename.write_text(
                "Camera simulation. Replace this with a real photo when camera is enabled.\n",
                encoding="utf-8"
            )
            return str(filename)

        try:
            import cv2
            camera_index = int(self.config.get("camera_index", 0))
            cam = cv2.VideoCapture(camera_index)
            ok, frame = cam.read()
            cam.release()
            if not ok:
                filename.write_text("Camera failed to capture an image.\n", encoding="utf-8")
                return str(filename)
            image_file = self.folder / f"memory_{now}.jpg"
            cv2.imwrite(str(image_file), frame)
            return str(image_file)
        except Exception as error:
            filename.write_text(f"Camera error: {error}\n", encoding="utf-8")
            return str(filename)
