# ASCII Pixel Art Video Player

A small Python project that plays a video as ASCII art in a Pygame window. Each video frame is downsampled into a character grid, brightness is mapped to an ASCII density ramp (` .:-=+*#%@`), and the result is rendered in real time.

Before playback starts, the first frame is revealed with a short "pixel assemble" intro (characters pop in randomly until the image forms).

## Files

- `eye.py` - monochrome ASCII playback (white characters on black)
- `colour_eye.py` - color ASCII playback (each character uses the original pixel color)
- `eye.mp4` - sample input video

## Requirements

- Python 3.10+ (tested with Python 3.14)
- Dependencies in `requirements.txt` (`opencv-python`, `numpy`, `pygame-ce`)

> Note: `pygame-ce` is used as a drop-in replacement for `pygame` (same `import pygame`) and provides wheels for newer Python versions.

## Setup

```powershell
uv venv
.venv\Scripts\activate
uv pip install -r requirements.txt
```

## Run

Run from this directory (the scripts load `eye.mp4` from the current working directory):

```powershell
python eye.py
# or
python colour_eye.py
```

Press `Esc` or close the window to quit.

## How it works

1. Opens `eye.mp4` with OpenCV and reads frames at the source FPS.
2. Resizes each frame to a character grid (`COLS` wide; rows are computed to preserve aspect ratio and font cell proportions).
3. Maps pixel brightness (0-255) to an ASCII character from `" .:-=+*#%@"`.
4. Renders characters with a monospace Pygame font:
   - `eye.py`: grayscale + per-frame normalization, white text.
   - `colour_eye.py`: grayscale for character selection, original RGB for color.
