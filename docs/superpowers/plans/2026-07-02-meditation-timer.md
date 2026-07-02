# Meditation Timer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Windows meditation countdown timer (.exe) that plays a Tibetan bowl sound at the start and end of each session.

**Architecture:** Pure-logic timer in `timer.py` (no UI deps, fully testable), audio wrapper in `audio.py` (pygame.mixer.music for MP3), tkinter UI in `main.py`. Sound file lives in `assets/`. PyInstaller packages everything into one `.exe`.

**Tech Stack:** Python 3.11+, tkinter (stdlib), pygame 2.x, PyInstaller 6.x

---

## File Map

| File | Role |
|------|------|
| `assets/bowl.mp3` | Bowl sound, moved from root |
| `timer.py` | CountdownTimer state machine — no UI, no audio |
| `audio.py` | BowlSound wrapper over pygame.mixer.music |
| `main.py` | tkinter UI, wires timer + audio together |
| `tests/test_timer.py` | Unit tests for timer.py |
| `requirements.txt` | pygame |
| `build.bat` | PyInstaller one-liner |
| `.gitignore` | Excludes dist/, build/, __pycache__ |

---

## Task 1: Project Scaffold

**Files:**
- Create: `assets/` (move MP3 here)
- Create: `requirements.txt`
- Create: `build.bat`
- Create: `.gitignore`
- Create: `tests/__init__.py`

- [ ] **Step 1: Move sound file and create assets folder**

```bash
mkdir assets
mv "MUSCInst_Tibetan bowl struck (ID 1110)_BigSoundBank.com.mp3" assets/bowl.mp3
```

- [ ] **Step 2: Create requirements.txt**

```
pygame>=2.5.0
```

- [ ] **Step 3: Create build.bat**

```bat
@echo off
pip install pyinstaller
pyinstaller --onefile --windowed --add-data "assets/bowl.mp3;assets" --name meditation-timer main.py
echo.
echo Build complete. Find meditation-timer.exe in dist/
```

- [ ] **Step 4: Create .gitignore**

```
__pycache__/
*.pyc
dist/
build/
*.spec
.venv/
venv/
```

- [ ] **Step 5: Create tests package**

```bash
mkdir tests
touch tests/__init__.py
```

- [ ] **Step 6: Install dependencies**

```bash
pip install pygame>=2.5.0
```

Expected: pygame installs without errors.

- [ ] **Step 7: Commit**

```bash
git add assets/bowl.mp3 requirements.txt build.bat .gitignore tests/__init__.py
git commit -m "chore: project scaffold and assets"
```

---

## Task 2: CountdownTimer (TDD)

**Files:**
- Create: `timer.py`
- Create: `tests/test_timer.py`

- [ ] **Step 1: Write the failing tests**

Create `tests/test_timer.py`:

```python
import pytest
from timer import CountdownTimer


def test_initial_remaining():
    t = CountdownTimer(300)
    assert t.remaining == 300


def test_initial_not_running():
    t = CountdownTimer(300)
    assert not t.running


def test_initial_not_done():
    t = CountdownTimer(300)
    assert not t.is_done


def test_display_minutes_seconds():
    t = CountdownTimer(305)
    assert t.display == "05:05"


def test_display_zero():
    t = CountdownTimer(0)
    assert t.display == "00:00"


def test_tick_when_running():
    t = CountdownTimer(300)
    t.start()
    t.tick()
    assert t.remaining == 299


def test_tick_when_not_running():
    t = CountdownTimer(300)
    t.tick()
    assert t.remaining == 300


def test_tick_stops_at_zero():
    t = CountdownTimer(1)
    t.start()
    t.tick()
    assert t.remaining == 0


def test_no_negative_remaining():
    t = CountdownTimer(1)
    t.start()
    t.tick()
    t.tick()
    assert t.remaining == 0


def test_is_done_when_zero():
    t = CountdownTimer(1)
    t.start()
    t.tick()
    assert t.is_done


def test_start_does_nothing_when_done():
    t = CountdownTimer(1)
    t.start()
    t.tick()
    t.start()
    assert t.remaining == 0
    assert not t.running


def test_pause():
    t = CountdownTimer(300)
    t.start()
    t.pause()
    assert not t.running


def test_reset_restores_total():
    t = CountdownTimer(300)
    t.start()
    t.tick()
    t.reset()
    assert t.remaining == 300


def test_reset_stops_running():
    t = CountdownTimer(300)
    t.start()
    t.reset()
    assert not t.running
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
cd /d/Users/Tommy/Documents/meditation-timer
python -m pytest tests/test_timer.py -v
```

Expected: `ModuleNotFoundError: No module named 'timer'`

- [ ] **Step 3: Implement timer.py**

Create `timer.py`:

```python
class CountdownTimer:
    def __init__(self, total_seconds):
        self.total_seconds = total_seconds
        self.remaining = total_seconds
        self.running = False

    def start(self):
        if not self.is_done:
            self.running = True

    def pause(self):
        self.running = False

    def reset(self):
        self.running = False
        self.remaining = self.total_seconds

    def tick(self):
        if self.running and self.remaining > 0:
            self.remaining -= 1

    @property
    def is_done(self):
        return self.remaining == 0

    @property
    def display(self):
        m, s = divmod(self.remaining, 60)
        return f"{m:02d}:{s:02d}"
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
python -m pytest tests/test_timer.py -v
```

Expected: 14 passed

- [ ] **Step 5: Commit**

```bash
git add timer.py tests/test_timer.py
git commit -m "feat: add CountdownTimer with tests"
```

---

## Task 3: Audio Module

**Files:**
- Create: `audio.py`

No unit tests — pygame.mixer requires an audio device. Manual test happens in Task 5.

- [ ] **Step 1: Create audio.py**

```python
import os
import sys
import pygame


def _asset_path(filename):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, 'assets', filename)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', filename)


class BowlSound:
    def __init__(self):
        pygame.mixer.init()
        self._path = _asset_path('bowl.mp3')

    def play(self):
        pygame.mixer.music.load(self._path)
        pygame.mixer.music.play()
```

- [ ] **Step 2: Commit**

```bash
git add audio.py
git commit -m "feat: add BowlSound audio module"
```

---

## Task 4: tkinter UI

**Files:**
- Create: `main.py`

- [ ] **Step 1: Create main.py**

```python
import tkinter as tk
from timer import CountdownTimer
from audio import BowlSound

PRESETS = [5, 10, 20]
DEFAULT_MINUTES = 10


class MeditationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("冥想计时器")
        self.root.resizable(False, False)
        self.timer = CountdownTimer(DEFAULT_MINUTES * 60)
        self.sound = BowlSound()
        self._build_ui()

    def _build_ui(self):
        tk.Label(self.root, text="冥想计时器", font=("Arial", 14, "bold")).pack(pady=(12, 4))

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
        tk.Label(
            self.root, textvariable=self.display_var,
            font=("Arial", 52, "bold")
        ).pack(pady=8)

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
        self.start_btn.config(text="开始")

    def _tick(self):
        if not self.timer.running:
            return
        self.timer.tick()
        self.display_var.set(self.timer.display)
        if self.timer.is_done:
            self.sound.play()
            self.display_var.set("冥想结束")
            self.start_btn.config(text="开始")
        else:
            self.root.after(1000, self._tick)


if __name__ == "__main__":
    root = tk.Tk()
    MeditationApp(root)
    root.mainloop()
```

- [ ] **Step 2: Run the app manually to verify**

```bash
cd /d/Users/Tommy/Documents/meditation-timer
python main.py
```

Verify:
- Window opens with title "冥想计时器"
- Preset buttons (5/10/20分钟) update the display
- Custom input works
- "开始" plays bowl sound, countdown ticks
- "暂停" / "继续" works
- "重置" restores time
- When countdown hits 0: shows "冥想结束" and plays bowl sound

- [ ] **Step 3: Commit**

```bash
git add main.py
git commit -m "feat: add tkinter UI"
```

---

## Task 5: Build .exe

**Files:**
- No code changes

- [ ] **Step 1: Run build**

```bash
cd /d/Users/Tommy/Documents/meditation-timer
build.bat
```

Expected last lines:
```
14 INFO: Building EXE from EXE-00.toc
...
Build complete. Find meditation-timer.exe in dist/
```

- [ ] **Step 2: Test the .exe**

Double-click `dist/meditation-timer.exe`. Repeat the manual checks from Task 4 Step 2.

- [ ] **Step 3: Commit**

```bash
git add build.bat
git commit -m "chore: add build script"
```

(Do not commit `dist/` — it's in .gitignore)
