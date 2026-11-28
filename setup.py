import json
import os
import subprocess
import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
VENV_DIR = BASE_DIR / ".venv"
DATA_DIR = BASE_DIR / "data"
CONFIG_FILE = BASE_DIR / "config.json"
REQUIREMENTS_FILE = BASE_DIR / "requirements.txt"
APP_FILE = BASE_DIR / "app.py"


def run_command(command):
    """Run a command and stop if it fails."""
    subprocess.run(command, check=True, cwd=BASE_DIR)


def main():
    print("=== Task Manager IaC Setup ===")

    # 1. Check that the required project files exist.
    for file_path in (REQUIREMENTS_FILE, APP_FILE):
        if not file_path.is_file():
            raise FileNotFoundError(
                f"Required file is missing: {file_path.name}"
            )

    # 2. Create the virtual environment only if it does not exist.
    if sys.platform == "win32":
        venv_python = VENV_DIR / "Scripts" / "python.exe"
    else:
        venv_python = VENV_DIR / "bin" / "python"

    if not venv_python.exists():
        print("Creating Python virtual environment...")
        run_command([sys.executable, "-m", "venv", str(VENV_DIR)])
    else:
        print("Virtual environment already exists.")

    # 3. Install or verify the required dependencies.
    print("Checking and installing dependencies...")
    run_command([
        str(venv_python),
        "-m",
        "pip",
        "install",
        "-r",
        str(REQUIREMENTS_FILE)
    ])

    # 4. Create the data folder if it does not already exist.
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # 5. Create the configuration file only if it is missing.
    if not CONFIG_FILE.exists():
        config = {
            "app_name": "Task Manager",
            "host": "127.0.0.1",
            "port": 5000
        }

        CONFIG_FILE.write_text(
            json.dumps(config, indent=2),
            encoding="utf-8"
        )
        print("Default configuration created.")
    else:
        print("Existing configuration preserved.")

    # 6. Configure the application's data-file location.
    environment = os.environ.copy()
    environment["TASK_DATA_FILE"] = str(DATA_DIR / "tasks.json")

    # 7. Start the application unless setup-only mode is requested.
    if "--setup-only" in sys.argv:
        print("IaC environment setup completed successfully.")
        print("Application startup will be handled by the CI/CD workflow.")
        return

    print("Starting the Task Manager...")
    print("Open http://127.0.0.1:5000 in your browser.")
    print("Press Ctrl+C in this terminal to stop the application.")

    subprocess.run(
        [str(venv_python), str(APP_FILE)],
        cwd=BASE_DIR,
        env=environment,
        check=True
    )

if __name__ == "__main__":
    try:
        main()
    except (subprocess.CalledProcessError, FileNotFoundError) as error:
        print(f"Setup failed: {error}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nTask Manager stopped.")