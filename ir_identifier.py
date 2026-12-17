"""
Assignment 8: IR Functional Group Identification

Name    : Raghav Goyal
Branch  : Computer Science and Engineering, Section B
"""

import math

# Each entry: (lowest wavenumber, highest wavenumber, functional group)
# Wavenumbers are approximate and in cm^-1.
IR_TABLE = [
    (3200, 3600, "O-H (alcohol or phenol)"),
    (3300, 3500, "N-H (amine or amide)"),
    (3000, 3100, "=C-H (alkene or aromatic)"),
    (2850, 3000, "C-H (alkane)"),
    (2500, 3300, "O-H (carboxylic acid, very broad)"),
    (2210, 2260, "C\u2261N (nitrile)"),
    (2100, 2260, "C\u2261C (alkyne)"),
    (1670, 1780, "C=O (carbonyl)"),
    (1600, 1680, "C=C (alkene)"),
    (1000, 1300, "C-O (alcohol, ether or ester)"),
    (600, 800, "C-Cl (alkyl halide)"),
]


def identify(peak):
    """Return every functional group whose range contains the peak."""
    return [group for low, high, group in IR_TABLE if low <= peak <= high]


def identify_peak():
    try:
        peak = float(input("Enter IR peak (cm^-1): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if not math.isfinite(peak) or peak <= 0:
        print("Wavenumber must be greater than zero.")
        return

    matches = identify(peak)
    if matches:
        print(f"\nProbable functional group(s) at {peak:g} cm^-1:")
        for group in matches:
            print(f"  * {group}")
    else:
        print(f"\nNo functional group in the table matches {peak:g} cm^-1.")


def show_table():
    print(f"\n{'Range (cm^-1)':<16}Functional group")
    print("-" * 50)
    for low, high, group in sorted(IR_TABLE, reverse=True):
        print(f"{f'{low}-{high}':<16}{group}")


def main():
    while True:
        print("\n===== IR FUNCTIONAL GROUP IDENTIFIER =====")
        print("1. Identify functional group from IR peak")
        print("2. Show IR reference table")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            identify_peak()
        elif choice == "2":
            show_table()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    # Lets the triple bond symbol print on older Windows consoles
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    main()
