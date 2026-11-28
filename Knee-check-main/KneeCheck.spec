# PyInstaller build recipe for the offline Windows desktop app.
from PyInstaller.utils.hooks import collect_data_files, collect_all

datas = collect_data_files(
    "mediapipe",
    includes=[
        "modules/pose_detection/pose_detection.tflite",
        "modules/pose_landmark/pose_landmark_cpu.binarypb",
        "modules/pose_landmark/pose_landmark_full.tflite",
        "modules/face_detection/face_detection_short_range_cpu.binarypb",
        "modules/face_detection/face_detection_short_range.tflite",
        "modules/face_landmark/face_landmark_front_cpu.binarypb",
        "modules/face_landmark/face_landmark_with_attention.tflite",
    ],
)
binaries = []
hiddenimports = [
    "gui.app",
    "gui.pages",
    "gui.widgets",
    "mediapipe.python.solutions.pose",
    "mediapipe.python.solutions.face_mesh",
    "mediapipe.python.solutions.drawing_utils",
]

for package in ("cv2", "customtkinter"):
    package_datas, package_binaries, package_hiddenimports = collect_all(package)
    datas += package_datas
    binaries += package_binaries
    hiddenimports += package_hiddenimports

a = Analysis(
    ["main.py"],
    pathex=["."],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["pytest", "IPython", "notebook", "jupyter"],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="KneeCheck",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="KneeCheck",
)
