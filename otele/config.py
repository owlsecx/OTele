

from .protected_json import read_private, write_private
import warnings
from .constants import CONFIG_FILE

# ═══════════════════════════════════════════════════════════════════


# ══════════════════════  CONFIG  MANAGER  ══════════════════════════
class Config:
    _defaults = {
        "token"    : "",
        "chat_id"  : "",
        "interval" : 60,
        "duration" : 10,
        "cam_index": 0,
        "mp4"      : True,
        "motion"   : False,
        "caption"  : True,
        "audio"    : False,
        "proxy"    : "",
    }

    def __init__(self):
        self._data = dict(self._defaults)
        self.load()

    def load(self):
        if CONFIG_FILE.exists():
            try:
                raw = read_private(CONFIG_FILE)
                self._data.update({k: raw[k] for k in self._defaults if k in raw})
            except OSError as exc:
                warnings.warn(str(exc), RuntimeWarning)

    def save(self):
        try:
            write_private(CONFIG_FILE, self._data)
            return True
        except OSError:
            return False

    def __getitem__(self, k):  return self._data.get(k, self._defaults.get(k))
    def __setitem__(self, k, v): self._data[k] = v
