

from .deps import tk
from .constants import C, FONT_MONO

# ═══════════════════════════════════════════════════════════════════


# ════════════════════  CUSTOM  WIDGETS  ════════════════════════════
class GlowButton(tk.Canvas):
    """Animated glowing button."""

    def __init__(self, parent, text: str, color: str,
                 command=None, width: int = 200, height: int = 34, **kw):
        super().__init__(parent, width=width, height=height,
                         bg=C["panel"], highlightthickness=0, **kw)
        self._text    = text
        self._color   = color
        self._command = command
        self._hover   = False
        self._pressed = False
        self._glow    = 0
        self._glow_dir = 1

        self.bind("<Enter>",         self._on_enter)
        self.bind("<Leave>",         self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)
        self._draw()
        self._animate()

    def _draw(self):
        self.delete("all")
        w, h = int(self["width"]), int(self["height"])
        alpha = 0.35 + 0.65 * (self._glow / 100)

        # Border / glow
        c = self._color if self._hover else self._dim(self._color, 0.4)
        self.create_rectangle(1, 1, w-2, h-2,
                              outline=c, fill=self._dim(self._color, 0.06),
                              width=2 if self._hover else 1)
        # Corner accents
        s = 7
        self.create_line(1, 1, 1+s, 1, fill=self._color, width=2)
        self.create_line(1, 1, 1, 1+s, fill=self._color, width=2)
        self.create_line(w-2, 1, w-2-s, 1, fill=self._color, width=2)
        self.create_line(w-2, 1, w-2, 1+s, fill=self._color, width=2)
        self.create_line(1, h-2, 1+s, h-2, fill=self._color, width=2)
        self.create_line(1, h-2, 1, h-2-s, fill=self._color, width=2)
        self.create_line(w-2, h-2, w-2-s, h-2, fill=self._color, width=2)
        self.create_line(w-2, h-2, w-2, h-2-s, fill=self._color, width=2)

        fg = self._color if not self._pressed else C["bg"]
        self.create_text(w//2, h//2, text=self._text,
                         fill=fg, font=(FONT_MONO, 9, "bold"))

    @staticmethod
    def _dim(hex_color: str, factor: float) -> str:
        c = hex_color.lstrip("#")
        r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
        r, g, b = int(r*factor), int(g*factor), int(b*factor)
        return f"#{r:02x}{g:02x}{b:02x}"

    def _animate(self):
        if self._hover:
            self._glow += self._glow_dir * 8
            if self._glow >= 100: self._glow_dir = -1
            if self._glow <= 0:   self._glow_dir =  1
            self._draw()
        self.after(60, self._animate)

    def _on_enter(self, _=None): self._hover = True;  self._draw()
    def _on_leave(self, _=None): self._hover = False; self._draw()
    def _on_press(self, _=None): self._pressed = True; self._draw()
    def _on_release(self, _=None):
        self._pressed = False
        self._draw()
        if self._command: self._command()

    def config_state(self, enabled: bool):
        self._command = None if not enabled else self._command
        self._color   = C["primary"] if enabled else C["muted"]
        self._draw()


class LEDIndicator(tk.Canvas):
    """Blinking LED status dot."""

    def __init__(self, parent, color: str = C["primary"], **kw):
        super().__init__(parent, width=14, height=14,
                         bg=C["panel"], highlightthickness=0, **kw)
        self._color   = color
        self._on      = True
        self._blinking = False
        self._draw()

    def _draw(self):
        self.delete("all")
        c = self._color if self._on else C["muted"]
        self.create_oval(2, 2, 12, 12, fill=c, outline=c)
        if self._on and self._blinking:
            # inner glow
            self.create_oval(4, 4, 10, 10, fill="white", outline="")

    def start_blink(self, color: str = None):
        if color: self._color = color
        self._blinking = True
        self._blink_step()

    def stop_blink(self, color: str = C["muted"]):
        self._blinking = False
        self._color    = color
        self._on       = True
        self._draw()

    def _blink_step(self):
        if not self._blinking: return
        self._on = not self._on
        self._draw()
        self.after(600, self._blink_step)


class ScanlineCanvas(tk.Canvas):
    """Decorative scanline overlay."""

    def __init__(self, parent, **kw):
        super().__init__(parent, highlightthickness=0, **kw)
        self.bind("<Configure>", self._redraw)

    def _redraw(self, _=None):
        self.delete("scanline")
        w = self.winfo_width()
        for y in range(0, self.winfo_height(), 4):
            self.create_line(0, y, w, y,
                             fill="#001500", tags="scanline")
