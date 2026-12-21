

from .deps import json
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
        try:
            if CONFIG_FILE.exists():
                raw = json.loads(CONFIG_FILE.read_text())
                self._data.update({k: raw[k] for k in self._defaults if k in raw})
        except Exception:
            pass

    def save(self):
        try:
            CONFIG_FILE.write_text(json.dumps(self._data, indent=2))
        except Exception:
            pass

    def __getitem__(self, k):  return self._data.get(k, self._defaults.get(k))
    def __setitem__(self, k, v): self._data[k] = v
