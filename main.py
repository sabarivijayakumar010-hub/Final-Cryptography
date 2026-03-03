"""
Main Module - Hash Driven Integrity Validation Framework
"""

import os
from colorama import Fore, init
from monitor import create_baseline, check_integrity

init(autoreset=True)


def print_header():
    print(Fore.CYAN + "\nHASH DRIVEN INTEGRITY VALIDATION FRAMEWORK")
    print(Fore.CYAN + "For File Tampering Detection\n")


def display_menu():
    print(Fore.CYAN + "[ MENU ]")
    print("1. Create Baseline")
    print("2. Check Integrity")
    print("3. Exit")


def get_directory_path():
    directory_path = input("\nEnter directory path: ").strip()
    directory_path = directory_path.strip('"').strip("'")

    if not os.path.exists(directory_path):
        print(Fore.RED + "Error: Directory does not exist.")
        return None

    if not os.path.isdir(directory_path):
        print(Fore.RED + "Error: Path is not a directory.")
        return None

    print(Fore.GREEN + "Directory validated.")
    return directory_path


def main():
    print_header()

    while True:
        display_menu()
        choice = input("\nSelect an option (1-3): ").strip()

        if choice == "1":
            path = get_directory_path()
            if path:
                create_baseline(path)
                input("\nPress Enter to return to menu...")

        elif choice == "2":
            path = get_directory_path()
            if path:
                check_integrity(path)
                input("\nPress Enter to return to menu...")

        elif choice == "3":
            print(Fore.GREEN + "\nFramework terminated successfully.\n")
            break

        else:
            print(Fore.RED + "Invalid option. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()