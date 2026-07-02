# Meditation Timer — Design Spec

Date: 2026-07-02

## Overview

A lightweight Windows desktop app for meditation countdown. Plays a singing bowl sound at start and end of each session. Distributed as a standalone `.exe`.

## Tech Stack

- **Language**: Python 3.11+
- **UI**: tkinter (stdlib, no extra deps)
- **Audio**: pygame.mixer
- **Packaging**: PyInstaller (single-file `.exe`)

## UI Layout

Fixed window, ~300×250px, non-resizable.

```
┌─────────────────────────────┐
│        冥想计时器             │
├─────────────────────────────┤
│  [ 5分钟 ]  [10分钟] [20分钟] │
│  自定义: [___] 分钟  [设置]   │
├─────────────────────────────┤
│          20:00               │  ← large font, MM:SS
├─────────────────────────────┤
│   [  开始  ]    [  重置  ]   │
└─────────────────────────────┘
```

States:
- **Idle**: Shows selected duration, Start enabled
- **Running**: Countdown ticking, Start→Pause, Reset enabled
- **Paused**: Countdown frozen, Pause→Continue, Reset enabled
- **Done**: Shows "冥想结束", bowl sound plays, Reset enabled

## Audio

- Source: single `.wav` file, CC0 license from Freesound.org (downloaded at build time, committed to repo)
- Trigger: play once on Start, play once on Done
- Library: `pygame.mixer.Sound` — non-blocking, doesn't block UI thread

## Countdown Logic

- `after()`-based polling loop (tkinter built-in, no threading needed)
- Tick every 1000ms, decrement remaining seconds
- On zero: stop loop, update label to "冥想结束", play bowl sound

## Packaging

- PyInstaller `--onefile --windowed --add-data "assets/bowl.wav;assets"`
- Output: `dist/meditation-timer.exe`
- Build script: `build.bat`

## File Structure

```
meditation-timer/
├── docs/
│   └── 2026-07-02-meditation-timer-design.md
├── assets/
│   └── bowl.wav          # CC0 singing bowl sound
├── main.py               # app entry point
├── requirements.txt      # pygame
├── build.bat             # PyInstaller build command
└── .gitignore
```

## Out of Scope

- System tray / minimize to tray
- Multiple simultaneous sounds
- Session history / statistics
