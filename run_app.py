import streamlit.web.cli as stcli
import os, sys

def get_resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

if __name__ == "__main__":
    # Crucial: Change the working directory to the folder where the EXE lives
    # This ensures it can find ffmpeg.exe next to it
    if getattr(sys, 'frozen', False):
        os.chdir(os.path.dirname(sys.executable))

    file_path = get_resource_path("media_app.py")
    
    sys.argv = [
        "streamlit",
        "run",
        file_path,
        "--global.developmentMode=false",
    ]
    sys.exit(stcli.main())