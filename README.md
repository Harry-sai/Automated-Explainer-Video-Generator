# Auto Video Generator

Turn plain text into an explainer-style narrated video.

This project reads lines from `input/input.txt`, generates narration audio with gTTS, creates styled slides with Pillow, and combines everything into an MP4 using MoviePy.

## What This Project Does

- Reads scene text from an input file.
- Generates one narration audio file per scene.
- Generates one image slide per scene with themed backgrounds and centered text.
- Builds a final video with smooth crossfades and subtle motion.

## How It Works (Pipeline)

1. Parse input text into scenes (`utils/text_parser.py`).
2. Convert each scene into speech (`utils/tts_generator.py`).
3. Render one slide per scene (`utils/slide_generator.py`).
4. Combine slides and audio into a video (`utils/video_builder.py`).
5. Save final output to `output/explainer_video.mp4` (`main.py`).

## Project Structure

```text
auto_vid_generator/
|- main.py
|- requirements.txt
|- README.md
|- config/
|  |- settings.py
|- input/
|  |- input.txt
|- utils/
|  |- text_parser.py
|  |- tts_generator.py
|  |- slide_generator.py
|  |- video_builder.py
|- audio/                  # generated narration files (scene_0.mp3, ...)
|- slides/                 # generated slide images (slide_0.png, ...)
|- output/                 # final rendered videos
|- auto_vid_gen/           # optional local virtual environment (if present)
```

## File-by-File Explanation

- `main.py`
  - Entry point.
  - Defines default paths:
    - `input/input.txt`
    - `audio/`
    - `slides/`
    - `output/explainer_video.mp4`
  - Runs the full pipeline in order.

- `config/settings.py`
  - Central visual and video tuning settings.
  - Controls:
    - Resolution (`VIDEO_WIDTH`, `VIDEO_HEIGHT`)
    - Typography (`FONT_SIZE`, `TEXT_LINE_SPACING`, `TEXT_COLOR`)
    - Slide style (`BACKGROUND_THEMES`, `ACCENT_COLOR`, panel colors)
    - Motion and transitions (`SCENE_CROSSFADE`, `MOTION_ZOOM_SCALE`)
    - Output frame rate (`FPS`)

- `utils/text_parser.py`
  - Reads UTF-8 text.
  - Removes empty lines.
  - Returns a list of scenes (one scene per non-empty line).

- `utils/tts_generator.py`
  - Uses `gTTS` to create audio for each scene.
  - Writes files as `audio/scene_<index>.mp3`.
  - Logs errors per scene and continues.

- `utils/slide_generator.py`
  - Creates styled slides with Pillow.
  - Uses gradient background, color blobs, glow, grain, vignette, and a translucent text panel.
  - Wraps text by pixel width for cleaner layout.
  - Writes files as `slides/slide_<index>.png`.

- `utils/video_builder.py`
  - Uses MoviePy 2.x API.
  - Adds subtle zoom motion on each slide.
  - Uses overlap crossfades (streamlined transitions, no blink effect).
  - Matches slideshow timing with narration and exports MP4.

- `input/input.txt`
  - Source script.
  - One non-empty line equals one scene.

- `requirements.txt`
  - Core dependencies:
    - `moviepy`
    - `pillow`
    - `gtts`

## Requirements

- Python 3.10+ recommended.
  - Current local environment in this workspace: Python `3.14.3`.
- Internet connection for gTTS (text-to-speech API access).
- FFmpeg available to MoviePy (usually handled through MoviePy/ImageIO setup).

## Setup

1. Create a virtual environment.

```powershell
python -m venv .venv
```

2. Activate it.

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies.

```powershell
pip install -r requirements.txt
```

4. Make sure these folders exist.

```text
audio/
slides/
output/
input/
```

## Usage

1. Add your script to `input/input.txt` (one scene per line).
2. Run:

```powershell
python main.py
```

3. Check generated files:
  - Narration clips in `audio/`
  - Slide images in `slides/`
  - Final video in `output/explainer_video.mp4`

## Input Format Tips

- Keep one complete thought per line.
- Avoid very long single lines for better pacing.
- Use UTF-8 encoding for clean punctuation.
- If apostrophes or quotes look garbled, replace smart punctuation with plain ASCII characters.

Example:

```text
Welcome to our Python workshop.
In this session, you will learn variables and data types.
Now let's build your first mini project.
```

## Customization Guide

Edit `config/settings.py`:

- Visual style:
  - `BACKGROUND_THEMES`
  - `TEXT_COLOR`, `ACCENT_COLOR`, `PANEL_FILL`, `PANEL_BORDER_COLOR`
- Typography and layout:
  - `FONT_SIZE`, `TEXT_LINE_SPACING`, `SLIDE_PADDING`
- Video behavior:
  - `SCENE_CROSSFADE` for transition smoothness
  - `MOTION_ZOOM_SCALE` for motion intensity
  - `FPS` for frame rate
- Resolution:
  - `VIDEO_WIDTH`, `VIDEO_HEIGHT` (for 1080p: `1920`, `1080`)

## Troubleshooting

- `Input file not found`
  - Confirm `input/input.txt` exists.

- `Input text file is empty`
  - Add at least one non-empty line.

- `TTS generation failed`
  - Check internet connection.
  - Retry (temporary network/API issues can happen).

- Video rendering fails
  - Confirm audio files were generated in `audio/`.
  - Confirm `output/` exists.
  - Confirm dependencies are installed in the active environment.

- Garbled characters in voice/text
  - Re-save `input/input.txt` as UTF-8.
  - Replace smart punctuation with plain ASCII punctuation.

## Notes for New Contributors

- Generated assets are stored inside the project folders (`audio/`, `slides/`, `output/`).
- This workspace also contains a local venv folder (`auto_vid_gen/`).
- For cleaner source control, add a `.gitignore` for:
  - Virtual environment folders
  - Generated media (`audio/`, `slides/`, `output/`)
  - `__pycache__/`

## Quick Start (30 Seconds)

```powershell
pip install -r requirements.txt
python main.py
```

Then open `output/explainer_video.mp4`.
