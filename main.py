import tkinter as tk
from timer import CountdownTimer
from audio import BowlSound

PRESETS = [5, 10, 20]
DEFAULT_MINUTES = 10
FONT = "Microsoft YaHei"


class MeditationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("冥想计时器")
        self.root.resizable(False, False)
        self.timer = CountdownTimer(DEFAULT_MINUTES * 60)
        self.sound = BowlSound()
        self._build_ui()

    def _build_ui(self):
        tk.Label(self.root, text="冥想计时器", font=(FONT, 14, "bold")).pack(pady=(12, 4))

        preset_frame = tk.Frame(self.root)
        preset_frame.pack()
        for m in PRESETS:
            tk.Button(
                preset_frame, text=f"{m}分钟", width=7,
                command=lambda m=m: self._set_duration(m)
            ).pack(side=tk.LEFT, padx=3)

        custom_frame = tk.Frame(self.root)
        custom_frame.pack(pady=6)
        tk.Label(custom_frame, text="自定义:").pack(side=tk.LEFT)
        self.custom_var = tk.StringVar()
        tk.Entry(custom_frame, textvariable=self.custom_var, width=5).pack(side=tk.LEFT, padx=3)
        tk.Label(custom_frame, text="分钟").pack(side=tk.LEFT)
        tk.Button(custom_frame, text="设置", command=self._set_custom).pack(side=tk.LEFT, padx=5)

        self.display_var = tk.StringVar(value=self.timer.display)
        self.display_label = tk.Label(
            self.root, textvariable=self.display_var,
            font=(FONT, 52, "bold")
        )
        self.display_label.pack(pady=8)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=(0, 12))
        self.start_btn = tk.Button(
            btn_frame, text="开始", width=9, command=self._toggle
        )
        self.start_btn.pack(side=tk.LEFT, padx=6)
        tk.Button(btn_frame, text="重置", width=9, command=self._reset).pack(side=tk.LEFT, padx=6)

    def _set_duration(self, minutes):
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
        else:
            self.root.after(1000, self._tick)


if __name__ == "__main__":
    root = tk.Tk()
    MeditationApp(root)
    root.mainloop()
