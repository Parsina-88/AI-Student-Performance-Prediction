import os
import sys
import subprocess
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

MAIN_FILE = BASE_DIR / "main.py"

ICON_FILE = BASE_DIR / "assets" / "app.ico"


def create_shortcut():

    desktop = Path.home() / "Desktop"

    shortcut_path = desktop / "AI Student Performance Prediction.lnk"

    python_path = Path(sys.executable)

    pythonw_path = python_path.with_name("pythonw.exe")

    if pythonw_path.exists():

        python_path = pythonw_path

    powershell_script = f"""

    $WshShell = New-Object -ComObject WScript.Shell

    $Shortcut = $WshShell.CreateShortcut("{shortcut_path}")

    $Shortcut.TargetPath = "{python_path}"

    $Shortcut.Arguments = '"{MAIN_FILE}"'

    $Shortcut.WorkingDirectory = "{BASE_DIR}"

    $Shortcut.IconLocation = "{ICON_FILE}"

    $Shortcut.Save()

    """

    subprocess.run(

        [
            "powershell",
            "-NoProfile",
            "-Command",
            powershell_script
        ],

        check=True

    )

    print("Desktop shortcut created successfully.")


if __name__ == "__main__":

    create_shortcut()