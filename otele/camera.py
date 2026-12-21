

from .deps import cv2

# ═══════════════════════════════════════════════════════════════════


# ═══════════════════  CAMERA  MANAGER  ═════════════════════════════
class CameraManager:
    """Detects all available camera indices."""

    @staticmethod
    def list_cameras(max_test: int = 8) -> list[int]:
        found = []
        for i in range(max_test):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                found.append(i)
                cap.release()
        return found or [0]
