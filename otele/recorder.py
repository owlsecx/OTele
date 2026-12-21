

from .deps import Optional, Path, cv2, np, os, subprocess, tempfile, time

# ═══════════════════════════════════════════════════════════════════


# ════════════════════  VIDEO  RECORDER  ════════════════════════════
class VideoRecorder:
    """Handles capture, optional MP4 conversion, motion detection."""

    def __init__(self, cam_index: int = 0):
        self.cam_index = cam_index

    # ── Capture raw frames ──────────────────────────────────────────
    def capture(self, duration: int, running_flag,
                use_mp4: bool = True,
                motion_only: bool = False) -> Optional[str]:
        """
        Record `duration` seconds.
        Returns path to video file or None.
        """
        cap = cv2.VideoCapture(self.cam_index)
        if not cap.isOpened():
            return None

        w   = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))  or 640
        h   = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) or 480
        fps = cap.get(cv2.CAP_PROP_FPS) or 20.0
        fps = max(5.0, min(fps, 60.0))

        suffix = ".avi"
        fourcc = cv2.VideoWriter_fourcc(*"XVID")

        tmp  = tempfile.NamedTemporaryFile(suffix=suffix, delete=False)
        path = tmp.name
        tmp.close()

        out = cv2.VideoWriter(path, fourcc, fps, (w, h))
        if not out.isOpened():
            cap.release()
            try: os.remove(path)
            except: pass
            return None

        start     = time.time()
        frames    = 0
        prev_gray = None
        motion_detected = False

        while time.time() - start < duration and running_flag():
            ret, frame = cap.read()
            if not ret:
                break

            if motion_only:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                gray = cv2.GaussianBlur(gray, (21, 21), 0)
                if prev_gray is not None:
                    delta = cv2.absdiff(prev_gray, gray)
                    thresh = cv2.threshold(delta, 25, 255, cv2.THRESH_BINARY)[1]
                    if thresh.sum() > 5_000:
                        motion_detected = True
                prev_gray = gray

            out.write(frame)
            frames += 1

        cap.release()
        out.release()

        if frames == 0:
            try: os.remove(path)
            except: pass
            return None

        if motion_only and not motion_detected:
            try: os.remove(path)
            except: pass
            return None          # No motion — skip sending

        if use_mp4:
            mp4_path = path.replace(".avi", ".mp4")
            converted = self._to_mp4(path, mp4_path)
            try: os.remove(path)
            except: pass
            return mp4_path if converted else None

        return path

    @staticmethod
    def _to_mp4(src: str, dst: str) -> bool:
        """Convert AVI → MP4 via ffmpeg if available, else rename."""
        try:
            result = subprocess.run(
                ["ffmpeg", "-y", "-i", src,
                 "-vcodec", "libx264", "-crf", "28",
                 "-preset", "ultrafast", "-an", dst],
                capture_output=True, timeout=120
            )
            return result.returncode == 0 and Path(dst).stat().st_size > 0
        except (FileNotFoundError, subprocess.TimeoutExpired):
            # ffmpeg not available — keep avi, just copy path
            try:
                import shutil
                shutil.copy2(src, dst)
                return True
            except Exception:
                return False

    @staticmethod
    def blank(duration: int) -> str:
        """Generate silent black-frame video as fallback."""
        w, h, fps = 640, 480, 20
        frame   = np.zeros((h, w, 3), dtype=np.uint8)
        fourcc  = cv2.VideoWriter_fourcc(*"XVID")
        tmp     = tempfile.NamedTemporaryFile(suffix=".avi", delete=False)
        path    = tmp.name
        tmp.close()
        out = cv2.VideoWriter(path, fourcc, float(fps), (w, h))
        for _ in range(fps * duration):
            out.write(frame)
        out.release()
        return path

    @staticmethod
    def snapshot(cam_index: int = 0) -> Optional[str]:
        """Capture a single JPEG frame."""
        cap = cv2.VideoCapture(cam_index)
        if not cap.isOpened():
            return None
        time.sleep(0.3)  # Allow sensor warm-up
        ret, frame = cap.read()
        cap.release()
        if not ret:
            return None
        tmp = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
        cv2.imwrite(tmp.name, frame)
        tmp.close()
        return tmp.name
