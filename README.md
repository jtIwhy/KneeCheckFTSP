# KneeCheck

KneeCheck is a Windows desktop prototype for recording knee movement during rehabilitation exercises. It uses a webcam and MediaPipe pose landmarks to estimate knee angles, count repetitions, and time balance holds. It can also compare facial movement during an exercise with a neutral-face baseline to calculate an experimental pain-level estimate.

> **Research prototype:** KneeCheck is not a medical device and does not diagnose injuries or replace advice from a qualified clinician. Angle and facial-expression estimates can be affected by camera position, lighting, clothing, and tracking quality.

## Features

- **Sit to Stand**, **Knee Bends (range of motion)**, and **Single Leg Stance** activities.
- Live webcam preview with pose overlay, selected-knee angle, exercise progress, and tracking guidance.
- New and returning user profiles, including a neutral-face baseline scan.
- Session summaries with repetition or hold results, knee-angle statistics, and difficulty rating.
- Optional video recording. Video capture is off by default; the app can save landmark and session data without saving video.
- Local session and profile storage. The app is designed to run offline after its dependencies are installed.

## Requirements

- Windows 10 or later
- Python 3.11
- A webcam

## Install and run

The application source is in `Knee-check-main`. Open PowerShell in the repository folder and run:

```powershell
Set-Location .\Knee-check-main
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

You can also launch the app with `KneeCheck.bat` from `Knee-check-main`; it starts the app with the Python 3.11 launcher. If PowerShell blocks virtual-environment activation, run the app with the virtual-environment interpreter directly:

```powershell
.\venv\Scripts\python.exe main.py
```

## Build the Windows app

With the project environment created and dependencies installed, run this from `Knee-check-main`:

```powershell
.\build_windows.ps1
```

The script builds the app with PyInstaller. If Inno Setup 6 is installed, it also creates `dist\KneeCheck-Setup18.exe`; otherwise, it leaves the packaged app in `dist\KneeCheck`.

## Using the app

1. Create a profile or choose a returning user. New profiles can complete a short neutral-face scan; returning users load their saved baseline.
2. Select an activity and configure the target leg, sets, repetitions, or hold duration.
3. Position yourself so the selected leg and upper body are visible in the camera preview, then follow the on-screen prompts.
4. Review the session summary when finished. You can stop early; completed work is still summarized.

The camera preview is mirrored by default. Left and right labels refer to the user's anatomical sides.

## Saved data and privacy

Profiles and session records are stored locally. A session can include:

| File | Contents |
| --- | --- |
| `frames.csv` | Frame-level timing, knee angle, exercise progress, pain estimate, and tracking status |
| `face_points.csv` | Face landmark coordinates used during the session |
| `summary.csv` | Session summary fields |
| `capture.mp4` | Recorded video, only when video capture was enabled |

On an installed Windows build, writable app data is stored under `%LOCALAPPDATA%\KneeCheck`. In a source run, session and profile data are stored in the project data locations. Review the selected recording option before starting a session, especially when using a shared computer.

## Project layout

```text
Knee-check-main/
  main.py        Application entry point
  gui/           Pages and interface widgets
  vision.py      Camera capture, pose tracking, and drawing
  metrics.py     Knee-angle and facial-feature calculations
  exercises.py   Repetition counters and hold timing
  session.py     Live session state and summaries
  records.py     Profiles and saved session records
  settings.py    Exercise thresholds and application settings
  profiles/      Example and local profile data
```

## Configuration

Exercise thresholds, display settings, and related constants are defined in [`Knee-check-main/settings.py`](Knee-check-main/settings.py). Change them carefully and validate any settings used in a research or clinical workflow.


[Download the KneeCheck app]([YOUR_GOOGLE_DRIVE_LIN](https://drive.google.com/file/d/1Uhu5F9D1E7GDS4rp_pCEpU03j7g9KtR_/view?usp=sharing)K)
