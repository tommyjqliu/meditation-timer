import tkinter as tk
from timer import CountdownTimer
from audio import BowlSound
from records import load_records, save_record

PRESETS = [10, 20, 30]
DEFAULT_MINUTES = 20
FONT = "Microsoft YaHei"


class MeditationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("冥想计时器")
        self.root.resizable(False, False)
        self._current_minutes = DEFAULT_MINUTES
        self.timer = CountdownTimer(DEFAULT_MINUTES * 60)
        self.sound = BowlSound()
        self._build_ui()

    def _build_ui(self):
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True)

        left = tk.Frame(main_frame, padx=12)
        left.pack(side=tk.LEFT, fill=tk.Y)

        right = tk.Frame(main_frame, padx=12, pady=8, relief=tk.GROOVE, bd=1)
        right.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 12), pady=8)

        # --- Left panel ---
        tk.Label(left, text="冥想计时器", font=(FONT, 14, "bold")).pack(pady=(12, 4))

        preset_frame = tk.Frame(left)
        preset_frame.pack()
        for m in PRESETS:
            tk.Button(
                preset_frame, text=f"{m}分钟", width=7,
                command=lambda m=m: self._set_duration(m)
            ).pack(side=tk.LEFT, padx=3)

        custom_frame = tk.Frame(left)
        custom_frame.pack(pady=6)
        tk.Label(custom_frame, text="自定义:").pack(side=tk.LEFT)
        self.custom_var = tk.StringVar()
        tk.Entry(custom_frame, textvariable=self.custom_var, width=5).pack(side=tk.LEFT, padx=3)
        tk.Label(custom_frame, text="分钟").pack(side=tk.LEFT)
        tk.Button(custom_frame, text="设置", command=self._set_custom).pack(side=tk.LEFT, padx=5)

        self.display_var = tk.StringVar(value=self.timer.display)
        self.display_label = tk.Label(
            left, textvariable=self.display_var,
            font=(FONT, 52, "bold")
        )
        self.display_label.pack(pady=8)

        btn_frame = tk.Frame(left)
        btn_frame.pack(pady=(0, 12))
        self.start_btn = tk.Button(
            btn_frame, text="开始", width=9, command=self._toggle
        )
        self.start_btn.pack(side=tk.LEFT, padx=6)
        tk.Button(btn_frame, text="重置", width=9, command=self._reset).pack(side=tk.LEFT, padx=6)

        # --- Right panel ---
        tk.Label(right, text="冥想记录", font=(FONT, 12, "bold")).pack(anchor=tk.W)

        self.stats_var = tk.StringVar()
        tk.Label(right, textvariable=self.stats_var, font=(FONT, 9), fg="#555555").pack(anchor=tk.W, pady=(2, 6))

        tk.Frame(right, height=1, bg="#cccccc").pack(fill=tk.X, pady=(0, 4))

        self.records_frame = tk.Frame(right)
        self.records_frame.pack(fill=tk.BOTH, expand=True)

        self._refresh_records()

    def _refresh_records(self):
        records = load_records()

        total_sessions = len(records)
        total_minutes = sum(r["minutes"] for r in records)
        self.stats_var.set(f"总次数: {total_sessions}   总时长: {total_minutes} 分钟")

        for w in self.records_frame.winfo_children():
            w.destroy()

        recent = records[-8:][::-1]
        if not recent:
            tk.Label(self.records_frame, text="暂无记录", font=(FONT, 9), fg="#aaaaaa").pack(anchor=tk.W)
        for r in recent:
            tk.Label(
                self.records_frame,
                text=f"{r['date']}   {r['minutes']} 分钟",
                font=(FONT, 9)
            ).pack(anchor=tk.W, pady=1)

    def _set_duration(self, minutes):
        self._current_minutes = minutes
        self.timer = CountdownTimer(minutes * 60)
        self.display_var.set(self.timer.display)
        self.start_btn.config(text="开始")

    def _set_custom(self):
        try:
            minutes = int(self.custom_var.get())
            if minutes > 0:
                self._set_duration(minutes)
        except ValueError:
            pass

    def _toggle(self):
        if self.timer.is_done:
            return
        if not self.timer.running:
            self.timer.start()
            self.sound.play()
            self.start_btn.config(text="暂停")
            self._tick()
        else:
            self.timer.pause()
            self.start_btn.config(text="继续")

    def _reset(self):
        self.timer.reset()
        self.display_var.set(self.timer.display)
        self.display_label.config(font=(FONT, 52, "bold"))
        self.start_btn.config(text="开始")

    def _tick(self):
        if not self.timer.running:
            return
        self.timer.tick()
        self.display_var.set(self.timer.display)
        if self.timer.is_done:
            self.sound.play()
            self.display_var.set("冥想结束")
            self.display_label.config(font=(FONT, 36, "bold"))
            self.start_btn.config(text="开始")
            save_record(self._current_minutes)
            self._refresh_records()
        else:
            self.root.after(1000, self._tick)


if __name__ == "__main__":
    root = tk.Tk()
    MeditationApp(root)
    root.mainloop()
