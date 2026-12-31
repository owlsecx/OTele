

from .deps import Path

# ═══════════════════════════  CONSTANTS  ═══════════════════════════
APP_NAME    = "Vision Monitor Pro"
VERSION     = "v2.0.0"
DEVELOPER   = "khaled.s.haddad"
WEBSITE     = "owlsec.org"
YEAR        = "2026"
CONFIG_FILE = Path.home() / ".owlos_vmon.json"

# ─── Palette ───────────────────────────────────────────────────────
C = {
    "bg"        : "#030303",
    "panel"     : "#0A0C0A",
    "card"      : "#0F120F",
    "border"    : "#1A2A1A",
    "primary"   : "#00FF41",   # Matrix green
    "dim"       : "#005A14",
    "accent"    : "#FF3C3C",
    "warn"      : "#FFB800",
    "info"      : "#00C8FF",
    "white"     : "#E8F0E8",
    "muted"     : "#3A4A3A",
    "success"   : "#00FF41",
    "fail"      : "#FF3C3C",
}
FONT        = "Courier New"
FONT_MONO   = "Courier New"
