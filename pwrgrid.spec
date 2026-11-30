# PyInstaller recipe for PwrGrid.exe. Build the frontend first, then run:
#   uv run --with pyinstaller pyinstaller pwrgrid.spec
# The result is dist/PwrGrid.exe.

datas = [
    ("frontend/dist", "frontend/dist"),
    ("frontend/public/gridbalance.ico", "frontend/public"),
    ("data/peru", "data/peru"),
    ("cases", "cases"),
]

analysis = Analysis(
    ["src/gridbalance/__main__.py"],
    pathex=["src"],
    datas=datas,
    # Only used by the optional Graphviz drawings, not by the app.
    excludes=["graphviz", "tkinter"],
)

exe = EXE(
    PYZ(analysis.pure),
    analysis.scripts,
    analysis.binaries,
    analysis.datas,
    name="PwrGrid",
    icon="frontend/public/gridbalance.ico",
    console=False,
    upx=False,
)
