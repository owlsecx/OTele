

from .deps import requests

# ═══════════════════════════════════════════════════════════════════


# ══════════════════  TELEGRAM  CLIENT  ═════════════════════════════
class TelegramClient:
    BASE = "https://api.telegram.org/bot{token}/{method}"

    def __init__(self, token: str, chat_id: str, proxy: str = ""):
        self.token   = token.strip()
        self.chat_id = chat_id.strip()
        self.proxies = {"https": proxy, "http": proxy} if proxy else None

    def _url(self, method: str) -> str:
        return self.BASE.format(token=self.token, method=method)

    def _clean(self, e: Exception) -> str:
        return str(e).replace(self.token, "***") if self.token else str(e)

    def validate(self) -> tuple[bool, str]:
        """Test token by calling getMe."""
        try:
            r = requests.get(self._url("getMe"),
                             proxies=self.proxies, timeout=10)
            d = r.json()
            if d.get("ok"):
                name = d["result"].get("first_name", "Bot")
                return True, f"Connected as @{d['result']['username']} ({name})"
            return False, d.get("description", "Unknown error")
        except requests.exceptions.ConnectionError:
            return False, "No internet connection"
        except requests.exceptions.Timeout:
            return False, "Connection timed out"
        except Exception as e:
            return False, self._clean(e)

    def send_message(self, text: str) -> bool:
        try:
            r = requests.post(self._url("sendMessage"),
                              data={"chat_id": self.chat_id,
                                    "text": text,
                                    "parse_mode": "HTML"},
                              proxies=self.proxies, timeout=15)
            return r.status_code == 200
        except Exception:
            return False

    def send_video(self, filepath: str, caption: str = "",
                   filename: str = "capture.mp4") -> tuple[bool, str]:
        """Upload video file; returns (success, error_message)."""
        try:
            with open(filepath, "rb") as f:
                r = requests.post(
                    self._url("sendVideo"),
                    files={"video": (filename, f,
                                     "video/mp4" if filename.endswith(".mp4")
                                     else "video/avi")},
                    data={"chat_id": self.chat_id,
                          "caption" : caption[:1024],
                          "parse_mode": "HTML"},
                    proxies=self.proxies,
                    timeout=120,
                )
            if r.status_code == 200:
                return True, ""
            d = r.json()
            return False, d.get("description", f"HTTP {r.status_code}")
        except requests.exceptions.ConnectionError:
            return False, "No internet connection"
        except requests.exceptions.Timeout:
            return False, "Upload timed out (file too large?)"
        except Exception as e:
            return False, self._clean(e)

    def send_photo(self, filepath: str, caption: str = "") -> bool:
        try:
            with open(filepath, "rb") as f:
                r = requests.post(
                    self._url("sendPhoto"),
                    files={"photo": ("snapshot.jpg", f, "image/jpeg")},
                    data={"chat_id": self.chat_id,
                          "caption": caption[:1024]},
                    proxies=self.proxies,
                    timeout=30,
                )
            return r.status_code == 200
        except Exception:
            return False
