
import os
import sys
import subprocess
from pathlib import Path

# ==============================
# CONFIGURATION
# ==============================

TOTAL_PROFILES = 10

BASE_DIR = Path(__file__).resolve().parent
PROFILES_DIR = BASE_DIR / "Chrome Profiles"

PROFILES_DIR.mkdir(exist_ok=True)

# Find Chrome
CHROME_PATHS = [
    os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
    os.path.expandvars(r"%PROGRAMFILES(X86)%\Google\Chrome\Application\chrome.exe"),
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe")
]

CHROME = next((p for p in CHROME_PATHS if os.path.isfile(p)), None)

if not CHROME:
    print("Chrome installation not found!")
    input("Press Enter to exit...")
    raise SystemExit


# ==============================
# PROFILE FUNCTIONS
# ==============================

def profile_path(number):
    return PROFILES_DIR / f"Profile {number}"


def open_profile(number):
    if number < 1:
        print("Profile number must be at least 1.")
        return

    folder = profile_path(number)
    folder.mkdir(parents=True, exist_ok=True)

    print(f"\nOpening Chrome Profile {number}...")

    try:
        subprocess.Popen([
            CHROME,
            f"--user-data-dir={folder}",
            "--no-first-run",
            "--no-default-browser-check",
            "--new-window",
            "https://claude.ai"
        ])

        print(f"Profile {number} launched successfully!")

    except Exception as e:
        print(f"Error opening profile: {e}")


def add_profile():
    global TOTAL_PROFILES

    try:
        number = int(input("\nEnter the new profile number: "))

        if number <= TOTAL_PROFILES:
            print("That profile number is already in the available range.")
            return

        TOTAL_PROFILES = number

        profile_path(number).mkdir(parents=True, exist_ok=True)

        print(f"\nProfile {number} created!")
        open_profile(number)

    except ValueError:
        print("Please enter a valid number.")


# ==============================
# MAIN MENU
# ==============================

def main():
    print("=" * 40)
    print("       CHROME PROFILE MANAGER")
    print("=" * 40)

    print(f"\nAvailable profiles: 1 - {TOTAL_PROFILES}")

    while True:
        print("\n" + "-" * 40)

        answer = input(
            "Do you want to add a new profile? (yes/no): "
        ).strip().lower()

        if answer in ["yes", "y"]:
            add_profile()

        elif answer in ["no", "n"]:
            print("\nAvailable profiles:")

            for i in range(1, TOTAL_PROFILES + 1):
                status = "Created" if profile_path(i).exists() else "Not created"
                print(f"  {i}. Profile {i} [{status}]")

            try:
                number = int(input("\nWhich profile do you want to open? "))

                if 1 <= number <= TOTAL_PROFILES:
                    open_profile(number)
                else:
                    print("Invalid profile number!")

            except ValueError:
                print("Please enter a valid number.")

        elif answer in ["exit", "quit"]:
            print("\nClosing Profile Manager...")
            break

        else:
            print("Please enter yes, no, or exit.")


# ==============================
# ENTRY POINT
# ==============================

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            number = int(sys.argv[1])
            open_profile(number)
        except ValueError:
            print("Usage: cld [profile_number]")
    else:
        main()
