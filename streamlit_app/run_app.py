import pathlib
import sys


BASE = pathlib.Path(__file__).resolve().parent
VENDOR = BASE / ".vendor"

if VENDOR.exists():
    sys.path.insert(0, str(VENDOR))

try:
    from streamlit.web.cli import main
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Streamlit is not installed. Run:\n"
        f"  {sys.executable} -m pip install --target {VENDOR} -r {BASE / 'requirements.txt'}\n"
        f"  {sys.executable} {BASE / 'run_app.py'}"
    ) from exc


if __name__ == "__main__":
    sys.argv = [
        "streamlit",
        "run",
        "--global.developmentMode=false",
        "--server.headless=true",
        "--server.port=8501",
        str(BASE / "app.py"),
    ]
    main()
