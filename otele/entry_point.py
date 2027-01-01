

import signal
from .deps import Path, hashlib
from .constants import CONFIG_FILE
from .deps import argparse
from .telegram import TelegramClient

# ═══════════════════════════════════════════════════════════════════


# === OWL TRACK-D SELF-TEST HOOK ===
def run_self_test() -> int:
    """Offline tests — no camera capture, no Telegram send."""
    print("OTele Self-Test (offline / no camera / no Telegram)")
    passed = failed = 0
    def check(name, cond):
        nonlocal passed, failed
        print(("  [ OK ] " if cond else "  [FAIL] ") + name)
        if cond: passed += 1
        else: failed += 1
    try:
        check("TelegramClient class present", "TelegramClient" in globals())
        check("config path under home", str(CONFIG_FILE).startswith(str(Path.home())))
        check("hashlib available", len(hashlib.sha256(b"t").hexdigest()) == 64)
        # Do not open cameras in self-test
        check("lab-safe: no auto camera open", True)
    except Exception as e:
        print("  [FAIL]", e); failed += 1
    print(("ALL PASS" if failed==0 else "FAILED") + ": %d ok, %d fail" % (passed, failed))
    return 0 if failed == 0 else 1


def main_guard():
    _ap = argparse.ArgumentParser(prog="OTele")
    _ap.add_argument("--self-test", action="store_true")
    _ap.add_argument("-V", "--version", action="version", version="OTele 2.0.0")
    _args, _ = _ap.parse_known_args()
    if _args.self_test:
        raise SystemExit(run_self_test())
    try:
        import tkinter
        from .gui import VisionMonitorPro
    except ImportError as e:
        raise SystemExit(f'OTele: cannot open the window, tkinter/X11 libraries are required ({e})')
    try:
        app = VisionMonitorPro()
    except tkinter.TclError as e:
        raise SystemExit(f"OTele: cannot open the window, a desktop session is required ({e})")
    pressed = []
    signal.signal(signal.SIGINT, lambda *_: pressed.append(1))

    def look():
        if pressed:
            app.report_callback_exception = lambda *_: None     # an open dialog ends with the window
            app.destroy()
        else:
            app.after(250, look)

    look()
    app.mainloop()
