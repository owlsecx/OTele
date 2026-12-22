

from .deps import Optional, Path, cv2, datetime, deque, filedialog, messagebox, os, platform, scrolledtext, sys, threading, time, tk, ttk
from .camera import CameraManager
from .config import Config
from .constants import APP_NAME, C, CONFIG_FILE, DEVELOPER, FONT, FONT_MONO, VERSION, WEBSITE, YEAR
from .recorder import VideoRecorder
from .telegram import TelegramClient
from .widgets import GlowButton, LEDIndicator

# ═══════════════════════════════════════════════════════════════════


# ══════════════════════  MAIN  APP  ════════════════════════════════
class VisionMonitorPro(tk.Tk):
    def __init__(self):
        super().__init__()
        self.cfg         = Config()
        self.is_running  = False
        self._thread: Optional[threading.Thread] = None
        self._tg: Optional[TelegramClient] = None
        self.video_count = 0
        self.fail_count  = 0
        self.start_time  = None
        self._uptime_id  = None
        self._log_buf    = deque(maxlen=500)
        self._cameras    = []

        self._setup_window()
        self._build_style()
        self._build_ui()
        self._load_config_to_ui()
        self._detect_cameras()
        self._boot_sequence()

    # ── Window ────────────────────────────────────────────────────
    def _setup_window(self):
        self.title(f"OWL OS  ◈  {APP_NAME}  {VERSION}")
        self.configure(bg=C["bg"])
        try:
            if platform.system() != "Windows":
                self.attributes("-zoomed", True)
            else:
                self.state("zoomed")
        except Exception:
            self.geometry("1400x860")
        self.minsize(1100, 680)
        self.protocol("WM_DELETE_WINDOW", self._safe_exit)
        # Custom icon using canvas-rendered emoji
        try:
            icon = tk.PhotoImage(width=32, height=32)
            self.iconphoto(True, icon)
        except Exception:
            pass

    # ── ttk Style ─────────────────────────────────────────────────
    def _build_style(self):
        s = ttk.Style()
        try: s.theme_use("clam")
        except Exception: pass
        s.configure("Treeview",
                    background=C["card"], foreground=C["primary"],
                    fieldbackground=C["card"], rowheight=24, borderwidth=0)
        s.configure("Treeview.Heading",
                    background=C["panel"], foreground=C["primary"],
                    font=(FONT_MONO, 9, "bold"), relief="flat")
        s.map("Treeview",
              background=[("selected", "#001F00")],
              foreground=[("selected", C["primary"])])
        s.configure("TSeparator", background=C["border"])
        s.configure("TScrollbar",
                    background=C["panel"], troughcolor=C["bg"],
                    arrowcolor=C["dim"])

    # ── UI Root ───────────────────────────────────────────────────
    def _build_ui(self):
        self._build_topbar()
        content = tk.Frame(self, bg=C["bg"])
        content.pack(expand=True, fill="both")
        self._build_sidebar(content)
        self._build_main(content)
        self._build_statusbar()

    # ── Top Bar ───────────────────────────────────────────────────
    def _build_topbar(self):
        bar = tk.Frame(self, bg=C["panel"],
                       highlightthickness=1,
                       highlightbackground=C["border"])
        bar.pack(fill="x")

        # Logo / title
        logo_f = tk.Frame(bar, bg=C["panel"])
        logo_f.pack(side="left", padx=12, pady=6)
        tk.Label(logo_f, text="🦉", fg=C["primary"], bg=C["panel"],
                 font=(FONT, 18)).pack(side="left")
        title_f = tk.Frame(logo_f, bg=C["panel"])
        title_f.pack(side="left", padx=8)
        tk.Label(title_f, text=APP_NAME.upper(), fg=C["primary"],
                 bg=C["panel"], font=(FONT_MONO, 11, "bold")).pack(anchor="w")
        tk.Label(title_f,
                 text=f"{VERSION}  ◈  {DEVELOPER}  ◈  {WEBSITE}",
                 fg=C["dim"], bg=C["panel"],
                 font=(FONT_MONO, 7)).pack(anchor="w")

        # Right controls
        rc = tk.Frame(bar, bg=C["panel"])
        rc.pack(side="right", padx=12)

        # Live indicator
        self._led = LEDIndicator(rc, color=C["muted"])
        self._led.pack(side="left", padx=(0,6))

        self._status_lbl = tk.Label(rc, text="IDLE",
                                     fg=C["muted"], bg=C["panel"],
                                     font=(FONT_MONO, 9, "bold"), width=10,
                                     anchor="w")
        self._status_lbl.pack(side="left", padx=(0, 16))

        tk.Button(rc, text="?  HELP", fg=C["primary"], bg=C["panel"],
                  relief=tk.FLAT, activebackground=C["card"],
                  activeforeground=C["primary"],
                  highlightthickness=1, highlightbackground=C["dim"],
                  font=(FONT_MONO, 8, "bold"),
                  command=self._show_help).pack(side="left", padx=4)

        tk.Button(rc, text="⚙  SETTINGS", fg=C["primary"], bg=C["panel"],
                  relief=tk.FLAT, activebackground=C["card"],
                  activeforeground=C["primary"],
                  highlightthickness=1, highlightbackground=C["dim"],
                  font=(FONT_MONO, 8, "bold"),
                  command=self._show_settings).pack(side="left", padx=4)

    # ── Sidebar ───────────────────────────────────────────────────
    def _build_sidebar(self, parent):
        sidebar = tk.Frame(parent, bg=C["panel"], width=290,
                           highlightthickness=1,
                           highlightbackground=C["border"])
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        def section(label: str):
            tk.Label(sidebar, text=f"  {label}", fg=C["dim"],
                     bg=C["panel"], font=(FONT_MONO, 8, "bold"),
                     anchor="w").pack(fill="x", pady=(14, 2))
            ttk.Separator(sidebar, orient="horizontal").pack(fill="x", padx=10)

        def field(label: str) -> tk.Entry:
            tk.Label(sidebar, text=f"  {label}", fg=C["primary"],
                     bg=C["panel"], font=(FONT_MONO, 8),
                     anchor="w").pack(fill="x", padx=10, pady=(8, 1))
            e = tk.Entry(sidebar, bg=C["card"], fg=C["primary"],
                         insertbackground=C["primary"],
                         relief=tk.FLAT, font=(FONT_MONO, 9),
                         highlightthickness=1,
                         highlightbackground=C["border"],
                         highlightcolor=C["primary"])
            e.pack(fill="x", padx=10)
            return e

        def spin(label: str, var, lo, hi) -> tk.Spinbox:
            tk.Label(sidebar, text=f"  {label}", fg=C["primary"],
                     bg=C["panel"], font=(FONT_MONO, 8),
                     anchor="w").pack(fill="x", padx=10, pady=(8, 1))
            sp = tk.Spinbox(sidebar, from_=lo, to=hi, textvariable=var,
                            bg=C["card"], fg=C["primary"],
                            buttonbackground=C["panel"],
                            insertbackground=C["primary"],
                            relief=tk.FLAT, font=(FONT_MONO, 9), width=10,
                            highlightthickness=1,
                            highlightbackground=C["border"],
                            highlightcolor=C["primary"])
            sp.pack(anchor="w", padx=10)
            return sp

        # ── Credentials ──────────────────────────────────────────
        section("CREDENTIALS")

        self._token_entry = field("Bot Token")
        self._token_entry.config(show="●")
        tok_f = tk.Frame(sidebar, bg=C["panel"])
        tok_f.pack(fill="x", padx=10)
        self._show_tok = tk.BooleanVar(value=False)
        tk.Checkbutton(tok_f, text="Show token",
                       variable=self._show_tok, bg=C["panel"],
                       fg=C["muted"], selectcolor=C["card"],
                       activebackground=C["panel"],
                       font=(FONT_MONO, 7),
                       command=lambda: self._token_entry.config(
                           show="" if self._show_tok.get() else "●")
                       ).pack(side="left")

        self._chat_entry = field("Chat ID / Channel")

        # Validate button (inline)
        self._val_lbl = tk.Label(sidebar, text="",
                                  fg=C["muted"], bg=C["panel"],
                                  font=(FONT_MONO, 7), anchor="w",
                                  wraplength=260)
        self._val_lbl.pack(fill="x", padx=10)
        tk.Button(sidebar, text="◈ VALIDATE CONNECTION",
                  fg=C["info"], bg=C["panel"],
                  relief=tk.FLAT, activebackground=C["card"],
                  activeforeground=C["info"],
                  font=(FONT_MONO, 8, "bold"),
                  command=self._validate_async).pack(fill="x", padx=10, pady=(4, 0))

        # ── Capture Settings ──────────────────────────────────────
        section("CAPTURE SETTINGS")

        self._interval_var = tk.IntVar(value=self.cfg["interval"])
        self._duration_var = tk.IntVar(value=self.cfg["duration"])
        spin("Interval (seconds)", self._interval_var, 10, 86400)
        spin("Clip Duration (s)",  self._duration_var, 3,  600)

        tk.Label(sidebar, text="  Camera Source", fg=C["primary"],
                 bg=C["panel"], font=(FONT_MONO, 8),
                 anchor="w").pack(fill="x", padx=10, pady=(8, 1))
        self._cam_var = tk.IntVar(value=self.cfg["cam_index"])
        self._cam_combo = ttk.Combobox(sidebar, textvariable=self._cam_var,
                                        font=(FONT_MONO, 9), state="readonly",
                                        width=18)
        self._cam_combo.pack(anchor="w", padx=10)

        # ── Options ───────────────────────────────────────────────
        section("OPTIONS")

        def chk(label, var):
            tk.Checkbutton(sidebar, text=f"  {label}", variable=var,
                           bg=C["panel"], fg=C["primary"],
                           selectcolor=C["card"],
                           activebackground=C["panel"],
                           activeforeground=C["primary"],
                           font=(FONT_MONO, 8)).pack(anchor="w", padx=10, pady=2)

        self._mp4_var    = tk.BooleanVar(value=self.cfg["mp4"])
        self._motion_var = tk.BooleanVar(value=self.cfg["motion"])
        self._caption_var= tk.BooleanVar(value=self.cfg["caption"])
        chk("Convert to MP4 (ffmpeg)", self._mp4_var)
        chk("Motion-triggered only",   self._motion_var)
        chk("Add caption to video",    self._caption_var)

        # ── Control Buttons ───────────────────────────────────────
        section("CONTROL")

        btn_f = tk.Frame(sidebar, bg=C["panel"])
        btn_f.pack(fill="x", padx=10, pady=8)

        self._start_btn = GlowButton(btn_f, "▶  START MONITORING",
                                      C["primary"], command=self._start,
                                      width=266, height=38)
        self._start_btn.pack(pady=(0, 4))

        self._stop_btn = GlowButton(btn_f, "■  STOP",
                                     C["accent"], command=self._stop,
                                     width=266, height=38)
        self._stop_btn.pack(pady=(0, 4))

        self._snap_btn = GlowButton(btn_f, "📷  SEND SNAPSHOT",
                                     C["info"], command=self._snapshot_now,
                                     width=266, height=32)
        self._snap_btn.pack()

        # ── Stats ─────────────────────────────────────────────────
        section("SESSION STATS")
        stats_f = tk.Frame(sidebar, bg=C["panel"])
        stats_f.pack(fill="x", padx=14, pady=4)

        def stat_row(label):
            f = tk.Frame(stats_f, bg=C["panel"])
            f.pack(fill="x", pady=1)
            tk.Label(f, text=label, fg=C["dim"], bg=C["panel"],
                     font=(FONT_MONO, 8), width=12, anchor="w").pack(side="left")
            v = tk.Label(f, text="—", fg=C["primary"], bg=C["panel"],
                         font=(FONT_MONO, 8), anchor="w")
            v.pack(side="left")
            return v

        self._stat_sent   = stat_row("SENT")
        self._stat_failed = stat_row("FAILED")
        self._stat_uptime = stat_row("UPTIME")
        self._stat_size   = stat_row("TOTAL MB")

        self._total_bytes = 0

    # ── Main Panel ────────────────────────────────────────────────
    def _build_main(self, parent):
        main = tk.Frame(parent, bg=C["bg"])
        main.pack(side="left", expand=True, fill="both")

        # Tab bar
        tab_bar = tk.Frame(main, bg=C["panel"],
                           highlightthickness=1,
                           highlightbackground=C["border"])
        tab_bar.pack(fill="x")

        self._nb = ttk.Notebook(main)
        self._nb.pack(expand=True, fill="both", padx=6, pady=6)

        # Patch notebook style
        s = ttk.Style()
        s.configure("TNotebook", background=C["bg"], borderwidth=0)
        s.configure("TNotebook.Tab",
                    background=C["panel"], foreground=C["dim"],
                    font=(FONT_MONO, 9, "bold"), padding=(14, 6))
        s.map("TNotebook.Tab",
              background=[("selected", C["card"])],
              foreground=[("selected", C["primary"])])

        self._tab_events  = tk.Frame(self._nb, bg=C["bg"])
        self._tab_log     = tk.Frame(self._nb, bg=C["bg"])

        self._nb.add(self._tab_events, text=" ◉ EVENT LOG ")
        self._nb.add(self._tab_log,    text=" ◎ CONSOLE   ")

        self._build_event_tab()
        self._build_console_tab()

    def _build_event_tab(self):
        p = self._tab_events

        cols = ("Timestamp", "Status", "Size", "Detail")
        self._tree = ttk.Treeview(p, columns=cols, show="headings")
        for col, w, anchor in [
            ("Timestamp", 160, "w"),
            ("Status",    110, "center"),
            ("Size",       80, "e"),
            ("Detail",    400, "w"),
        ]:
            self._tree.heading(col, text=col.upper())
            self._tree.column(col, width=w, anchor=anchor, minwidth=60)

        # Tag colours
        self._tree.tag_configure("ok",   foreground=C["success"])
        self._tree.tag_configure("fail", foreground=C["fail"])
        self._tree.tag_configure("warn", foreground=C["warn"])
        self._tree.tag_configure("info", foreground=C["info"])

        vsb = ttk.Scrollbar(p, orient="vertical", command=self._tree.yview)
        hsb = ttk.Scrollbar(p, orient="horizontal", command=self._tree.xview)
        self._tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        vsb.pack(side="right", fill="y")
        hsb.pack(side="bottom", fill="x")
        self._tree.pack(expand=True, fill="both")

        # Context menu
        self._tree_menu = tk.Menu(self._tree, tearoff=0,
                                   bg=C["card"], fg=C["primary"],
                                   activebackground=C["border"],
                                   font=(FONT_MONO, 8))
        self._tree_menu.add_command(label="Clear All Events",
                                     command=self._clear_events)
        self._tree.bind("<Button-3>", self._show_tree_menu)

    def _build_console_tab(self):
        p  = self._tab_log
        hdr= tk.Frame(p, bg=C["bg"])
        hdr.pack(fill="x", padx=6, pady=(6, 0))
        tk.Label(hdr, text="CONSOLE OUTPUT", fg=C["dim"], bg=C["bg"],
                 font=(FONT_MONO, 8, "bold")).pack(side="left")
        tk.Button(hdr, text="CLEAR", fg=C["muted"], bg=C["bg"],
                  relief=tk.FLAT, font=(FONT_MONO, 7),
                  command=self._clear_console).pack(side="right")
        tk.Button(hdr, text="EXPORT", fg=C["muted"], bg=C["bg"],
                  relief=tk.FLAT, font=(FONT_MONO, 7),
                  command=self._export_log).pack(side="right", padx=6)

        self._console = scrolledtext.ScrolledText(
            p, bg=C["bg"], fg=C["primary"],
            insertbackground=C["primary"],
            font=(FONT_MONO, 9),
            borderwidth=0, relief=tk.FLAT,
            wrap="word", state=tk.DISABLED,
        )
        self._console.pack(expand=True, fill="both", padx=6, pady=6)

        # Colour tags
        self._console.tag_config("ok",   foreground=C["success"])
        self._console.tag_config("fail", foreground=C["fail"])
        self._console.tag_config("warn", foreground=C["warn"])
        self._console.tag_config("info", foreground=C["info"])
        self._console.tag_config("dim",  foreground=C["dim"])
        self._console.tag_config("ts",   foreground=C["muted"])

    # ── Status Bar ────────────────────────────────────────────────
    def _build_statusbar(self):
        bar = tk.Frame(self, bg=C["panel"], height=22,
                       highlightthickness=1,
                       highlightbackground=C["border"])
        bar.pack(side="bottom", fill="x")
        bar.pack_propagate(False)

        self._sb_left = tk.Label(bar, text="Ready",
                                  fg=C["muted"], bg=C["panel"],
                                  font=(FONT_MONO, 7), anchor="w")
        self._sb_left.pack(side="left", padx=10)

        tk.Label(bar,
                 text=f"{DEVELOPER}  ◈  {WEBSITE}  ◈  © {YEAR}",
                 fg=C["border"], bg=C["panel"],
                 font=(FONT_MONO, 7)).pack(side="right", padx=10)

        self._sb_clock = tk.Label(bar, text="", fg=C["dim"], bg=C["panel"],
                                   font=(FONT_MONO, 7))
        self._sb_clock.pack(side="right", padx=20)
        self._tick_clock()

    # ── Helpers ───────────────────────────────────────────────────
    def _tick_clock(self):
        self._sb_clock.config(text=datetime.now().strftime("%Y-%m-%d  %H:%M:%S"))
        self.after(1000, self._tick_clock)

    def _detect_cameras(self):
        def _worker():
            cams = CameraManager.list_cameras()
            self._cameras = cams
            labels = [f"Camera {i}" for i in cams]
            self.after(0, lambda: (
                self._cam_combo.config(values=labels),
                self._cam_combo.set(labels[0] if labels else "No camera"),
            ))
        threading.Thread(target=_worker, daemon=True).start()

    def _load_config_to_ui(self):
        self._token_entry.insert(0, self.cfg["token"])
        self._chat_entry.insert(0,  self.cfg["chat_id"])

    def _save_config(self):
        self.cfg["token"]    = self._token_entry.get().strip()
        self.cfg["chat_id"]  = self._chat_entry.get().strip()
        self.cfg["interval"] = self._interval_var.get()
        self.cfg["duration"] = self._duration_var.get()
        idx = self._cam_combo.current()
        self.cfg["cam_index"] = self._cameras[idx] if idx >= 0 and self._cameras else 0
        self.cfg["mp4"]       = self._mp4_var.get()
        self.cfg["motion"]    = self._motion_var.get()
        self.cfg["caption"]   = self._caption_var.get()
        if not self.cfg.save():
            self.log("Settings not saved. Check cryptography, file permissions and the original key.", "warn")

    # ── Logging ───────────────────────────────────────────────────
    def log(self, msg: str, level: str = "info"):
        ts = datetime.now().strftime("%H:%M:%S")
        self._log_buf.append(f"[{ts}] {msg}")
        self.after(0, lambda: self._append_console(ts, msg, level))

    def _append_console(self, ts: str, msg: str, level: str):
        self._console.config(state=tk.NORMAL)
        self._console.insert(tk.END, f"[{ts}] ", "ts")
        self._console.insert(tk.END, msg + "\n", level)
        self._console.see(tk.END)
        self._console.config(state=tk.DISABLED)
        # Mirror last message in status bar
        self._sb_left.config(text=msg[:90])

    def _add_event(self, status: str, detail: str,
                   size_kb: int = 0, tag: str = "info"):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        size_str = f"{size_kb} KB" if size_kb else "—"
        self.after(0, lambda s=status, d=detail, t=ts, k=size_str, tg=tag:
                   self._tree.insert("", 0, values=(t, s, k, d), tags=(tg,)))

    def _clear_events(self):
        for i in self._tree.get_children():
            self._tree.delete(i)

    def _clear_console(self):
        self._console.config(state=tk.NORMAL)
        self._console.delete("1.0", tk.END)
        self._console.config(state=tk.DISABLED)
        self._log_buf.clear()

    def _show_tree_menu(self, event):
        try: self._tree_menu.tk_popup(event.x_root, event.y_root)
        finally: self._tree_menu.grab_release()

    def _export_log(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text", "*.txt"), ("All", "*.*")],
            title="Export Console Log",
        )
        if path:
            try:
                Path(path).write_text("\n".join(self._log_buf))
                self.log(f"[+] Log exported → {path}", "ok")
            except Exception as e:
                self.log(f"[-] Export failed: {e}", "fail")

    # ── State Management ──────────────────────────────────────────
    def _set_running(self, running: bool):
        self.is_running = running
        if running:
            self._led.start_blink(C["accent"])
            self._status_lbl.config(text="● LIVE", fg=C["accent"])
            self._start_btn.config_state(False)
            self._stop_btn.config_state(True)
            self._tick_uptime()
        else:
            self._led.stop_blink(C["muted"])
            self._status_lbl.config(text="  IDLE", fg=C["muted"])
            self._start_btn.config_state(True)
            self._stop_btn.config_state(False)
            if self._uptime_id:
                self.after_cancel(self._uptime_id)
                self._uptime_id = None
            self._update_stats()

    def _tick_uptime(self):
        if not self.is_running: return
        self._update_stats()
        self._uptime_id = self.after(1000, self._tick_uptime)

    def _update_stats(self):
        self._stat_sent.config(text=str(self.video_count))
        self._stat_failed.config(text=str(self.fail_count))
        if self.start_time:
            elapsed = int(time.time() - self.start_time)
            h, r = divmod(elapsed, 3600)
            m, s = divmod(r, 60)
            self._stat_uptime.config(text=f"{h:02d}:{m:02d}:{s:02d}")
        self._stat_size.config(text=f"{self._total_bytes / 1_048_576:.1f}")

    # ── Boot Sequence ─────────────────────────────────────────────
    def _boot_sequence(self):
        msgs = [
            ("OWL OS Vision Monitor Pro initialised.", "dim"),
            (f"Version {VERSION}  ◈  {DEVELOPER}  ◈  {WEBSITE}", "dim"),
            ("─" * 55, "dim"),
            ("Awaiting credentials and START command.", "info"),
        ]
        for i, (msg, lvl) in enumerate(msgs):
            self.after(i * 180, lambda m=msg, l=lvl: self.log(m, l))

    # ── Validation ────────────────────────────────────────────────
    def _validate_async(self):
        token = self._token_entry.get().strip()
        chat  = self._chat_entry.get().strip()
        if not token or not chat:
            self._val_lbl.config(text="Enter token and chat ID first.",
                                  fg=C["warn"])
            return
        self._val_lbl.config(text="Connecting...", fg=C["muted"])
        self.log("[~] Validating Telegram credentials...", "info")

        def _worker():
            tg  = TelegramClient(token, chat)
            ok, msg = tg.validate()
            color = C["success"] if ok else C["fail"]
            prefix = "[+]" if ok else "[-]"
            self.after(0, lambda: self._val_lbl.config(text=msg, fg=color))
            self.log(f"{prefix} {msg}", "ok" if ok else "fail")

        threading.Thread(target=_worker, daemon=True).start()

    # ── Start / Stop ──────────────────────────────────────────────
    def _start(self):
        token = self._token_entry.get().strip()
        chat  = self._chat_entry.get().strip()

        if not token or not chat:
            messagebox.showwarning("Missing Credentials",
                                   "Please enter Bot Token and Chat ID.",
                                   parent=self)
            return
        if ":" not in token:
            messagebox.showwarning("Invalid Token",
                                   "Token format invalid.\nExpected: 123456789:ABCdef...",
                                   parent=self)
            return

        self._save_config()
        self._tg         = TelegramClient(token, chat,
                                          proxy=self.cfg["proxy"])
        self.video_count = 0
        self.fail_count  = 0
        self._total_bytes= 0
        self.start_time  = time.time()
        self._set_running(True)

        interval = self._interval_var.get()
        duration = self._duration_var.get()
        self.log(f"[!] Monitoring started  interval={interval}s  duration={duration}s",
                 "ok")
        self._add_event("▶ STARTED",
                        f"Interval={interval}s  Duration={duration}s  "
                        f"MP4={'on' if self._mp4_var.get() else 'off'}  "
                        f"Motion={'on' if self._motion_var.get() else 'off'}",
                        tag="info")

        # Optional startup message
        try:
            host = platform.node()
            self._tg.send_message(
                f"🦉 <b>Vision Monitor</b> started on <code>{host}</code>\n"
                f"Interval: {interval}s  |  Duration: {duration}s\n"
                f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            )
        except Exception:
            pass

        self._thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self._thread.start()

    def _stop(self):
        if not self.is_running:
            return
        self.is_running = False
        self.log("[!] Stop requested — finishing current cycle...", "warn")
        self._add_event("■ STOPPED", "User requested stop", tag="warn")

    # ── Monitor Loop ──────────────────────────────────────────────
    def _monitor_loop(self):
        while self.is_running:
            self._cycle()
            # Interruptible sleep
            interval = self._interval_var.get()
            for _ in range(interval):
                if not self.is_running:
                    break
                time.sleep(1)
        self.after(0, lambda: self._set_running(False))

    def _cycle(self):
        duration   = self._duration_var.get()
        use_mp4    = self._mp4_var.get()
        use_motion = self._motion_var.get()
        use_caption= self._caption_var.get()
        idx = self._cam_combo.current()
        cam = self._cameras[idx] if idx >= 0 and self._cameras else 0

        action_label = "motion-triggered" if use_motion else "timed"
        self.log(f"[~] Capturing {duration}s {action_label} clip (cam {cam})...",
                 "info")
        self._add_event("◷ CAPTURING", f"{duration}s clip  cam={cam}", tag="info")

        recorder = VideoRecorder(cam)
        path = recorder.capture(duration,
                                running_flag=lambda: self.is_running,
                                use_mp4=use_mp4,
                                motion_only=use_motion)
        blank = False

        if path is None and use_motion:
            self.log("[~] No motion detected — skipping.", "dim")
            self._add_event("⊘ SKIPPED", "No motion detected", tag="warn")
            return

        if path is None:
            self.log("[~] Camera unavailable — sending blank video.", "warn")
            path  = recorder.blank(duration)
            blank = True

        size_bytes = 0
        try:
            size_bytes = os.path.getsize(path)
            self._total_bytes += size_bytes
        except Exception:
            pass

        size_kb = size_bytes // 1024
        ext     = Path(path).suffix
        fname   = f"capture_{datetime.now().strftime('%Y%m%d_%H%M%S')}{ext}"

        caption = ""
        if use_caption:
            caption = (
                f"🦉 <b>Vision Monitor</b>\n"
                f"Host: <code>{platform.node()}</code>\n"
                f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                f"Cam: {cam}  |  Size: {size_kb} KB"
                + ("  |  <i>BLANK</i>" if blank else "")
            )

        self.log(f"[~] Uploading {fname} ({size_kb} KB)...", "info")
        ok, err = self._tg.send_video(path, caption=caption, filename=fname)

        try: os.remove(path)
        except Exception: pass

        if ok:
            self.video_count += 1
            label = "BLANK" if blank else "CAMERA"
            self.log(f"[+] Sent  #{self.video_count}  {fname}  {size_kb} KB",
                     "ok")
            self._add_event("✔ SENT",
                            f"{'[BLANK] ' if blank else ''}{fname}  #{self.video_count}",
                            size_kb=size_kb, tag="ok")
        else:
            self.fail_count += 1
            self.log(f"[-] Send failed: {err}", "fail")
            self._add_event("✘ FAILED", err[:80], tag="fail")

    # ── Snapshot ──────────────────────────────────────────────────
    def _snapshot_now(self):
        if not self._tg:
            token = self._token_entry.get().strip()
            chat  = self._chat_entry.get().strip()
            if not token or not chat:
                messagebox.showwarning("No Credentials",
                                       "Enter token and chat ID first.",
                                       parent=self)
                return
            self._tg = TelegramClient(token, chat, proxy=self.cfg["proxy"])

        def _worker():
            self.log("[~] Taking snapshot...", "info")
            idx = self._cam_combo.current()
            cam = self._cameras[idx] if idx >= 0 and self._cameras else 0
            path = VideoRecorder.snapshot(cam)
            if path is None:
                self.log("[-] Snapshot failed — no camera.", "fail")
                return
            cap = (f"🦉 Snapshot  {platform.node()}  "
                   f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            ok = self._tg.send_photo(path, caption=cap)
            try: os.remove(path)
            except: pass
            if ok:
                self.log("[+] Snapshot sent.", "ok")
                self._add_event("📷 SNAPSHOT", "Single frame sent", tag="ok")
            else:
                self.log("[-] Snapshot send failed.", "fail")

        threading.Thread(target=_worker, daemon=True).start()

    # ── Settings Window ───────────────────────────────────────────
    def _show_settings(self):
        win = tk.Toplevel(self)
        win.title("Settings")
        win.geometry("440x320")
        win.configure(bg=C["bg"])
        win.resizable(False, False)
        win.grab_set()

        tk.Label(win, text="PROXY (optional)",
                 fg=C["primary"], bg=C["bg"],
                 font=(FONT_MONO, 9)).pack(anchor="w", padx=20, pady=(20, 4))
        proxy_e = tk.Entry(win, bg=C["card"], fg=C["primary"],
                            insertbackground=C["primary"],
                            font=(FONT_MONO, 9),
                            highlightthickness=1,
                            highlightbackground=C["border"])
        proxy_e.insert(0, self.cfg["proxy"])
        proxy_e.pack(fill="x", padx=20)
        tk.Label(win, text="e.g. http://127.0.0.1:8080",
                 fg=C["muted"], bg=C["bg"],
                 font=(FONT_MONO, 7)).pack(anchor="w", padx=20)

        def _save():
            self.cfg["proxy"] = proxy_e.get().strip()
            if not self.cfg.save():
                messagebox.showwarning("Settings", "Settings not saved. Check the private key and file permissions.", parent=win)
                return
            self.log("[+] Settings saved.", "ok")
            win.destroy()

        tk.Button(win, text="SAVE & CLOSE",
                  bg=C["primary"], fg=C["bg"],
                  font=(FONT_MONO, 9, "bold"),
                  command=_save).pack(pady=20)

        tk.Label(win,
                 text=(f"Config: {CONFIG_FILE}\n"
                       f"Python: {sys.version.split()[0]}  "
                       f"OpenCV: {cv2.__version__}"),
                 fg=C["muted"], bg=C["bg"],
                 font=(FONT_MONO, 7)).pack()

    # ── Help Window ───────────────────────────────────────────────
    def _show_help(self):
        win = tk.Toplevel(self)
        win.title("How to Use")
        win.geometry("580x520")
        win.configure(bg=C["bg"])
        win.resizable(False, False)
        win.grab_set()

        txt = tk.Text(win, bg=C["bg"], fg=C["primary"],
                      font=(FONT_MONO, 9),
                      padx=24, pady=16, borderwidth=0,
                      wrap="word", relief=tk.FLAT)
        txt.pack(expand=True, fill="both")
        content = f"""
🦉  {APP_NAME}  {VERSION}  —  User Manual
{"═"*50}

QUICK START
{"─"*50}
 1. Create a Telegram bot via @BotFather
    and copy the token (format: 123:ABC...)

 2. Paste the token in "Bot Token".
    Use @userinfobot to find your Chat ID.

 3. Click  ◈ VALIDATE CONNECTION  to test.

 4. Adjust Interval and Clip Duration.

 5. Click  ▶ START MONITORING  to begin.
    Click  ■ STOP  to end the session.

 6. Use  📷 SEND SNAPSHOT  for a single frame.

OPTIONS
{"─"*50}
 Convert to MP4   — requires ffmpeg in PATH.
                    Produces smaller files.
 Motion-triggered — skips clips with no movement.
                    Reduces Telegram traffic.
 Add caption      — attaches host/time metadata.

ADVANCED
{"─"*50}
 Proxy            — HTTP proxy for Telegram API.
 Config saved to  {CONFIG_FILE}
 Export console   — saves full session log.

{"═"*50}
⚠  LEGAL NOTICE
{"─"*50}
This tool is for EDUCATIONAL PURPOSES and
authorized security testing ONLY.
Unauthorized surveillance is ILLEGAL.
{"═"*50}
"""
        txt.insert(tk.END, content)
        txt.config(state=tk.DISABLED)
        tk.Button(win, text="CLOSE", bg=C["primary"], fg=C["bg"],
                  font=(FONT_MONO, 9, "bold"),
                  command=win.destroy).pack(pady=10)

    # ── Exit ──────────────────────────────────────────────────────
    def _safe_exit(self):
        if self.is_running:
            if not messagebox.askyesno(
                "Confirm Exit",
                f"Monitoring is active.\nExit {APP_NAME}?",
                parent=self
            ):
                return
        else:
            if not messagebox.askyesno("Exit", f"Exit {APP_NAME}?", parent=self):
                return
        self._save_config()
        self.is_running = False
        if self._uptime_id:
            try: self.after_cancel(self._uptime_id)
            except Exception: pass
        self.destroy()
