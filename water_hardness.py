"""
Assignment 1: Water Analysis and Hardness Calculation
Unit I - Water Chemistry

Name    : Raghav Goyal
Branch  : Computer Science and Engineering, Section B
"""

import math


def read_number(prompt, allow_zero=False):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  Invalid input. Please enter a number.")
            continue

        if not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
            limit = "zero or more" if allow_zero else "greater than zero"
            print(f"  Value must be {limit}.")
            continue
        return value


def total_hardness(edta_volume, molarity, sample_volume):
    """Total hardness in mg/L (ppm) as CaCO3."""
    return (edta_volume * molarity * 100000) / sample_volume


def hardness_category(hardness):
    """Classify water using the USGS hardness scale."""
    if hardness <= 60:
        return "Soft"
    elif hardness <= 120:
        return "Moderately Hard"
    elif hardness <= 180:
        return "Hard"
    else:
        return "Very Hard"


def analyse_sample():
    print("\n--- Total Hardness by EDTA Titration ---")
    sample_volume = read_number("Volume of water sample (mL): ")
    edta_volume = read_number("Volume of EDTA consumed (mL): ", allow_zero=True)
    molarity = read_number("Molarity of EDTA (M): ")

    hardness = total_hardness(edta_volume, molarity, sample_volume)

    print(f"\nTotal Hardness : {hardness:.2f} mg/L (ppm) as CaCO3")
    print(f"Water Category : {hardness_category(hardness)}")


def hardness_contribution():
    print("\n--- Temporary and Permanent Hardness Contribution ---")
    temporary = read_number("Temporary hardness (mg/L as CaCO3): ", allow_zero=True)
    permanent = read_number("Permanent hardness (mg/L as CaCO3): ", allow_zero=True)

    total = temporary + permanent
    if total == 0:
        print("\nTotal hardness is zero, so percentages cannot be calculated.")
        return

    print(f"\nTotal Hardness         : {total:.2f} mg/L as CaCO3")
    print(f"Temporary Contribution : {temporary / total * 100:.2f} %")
    print(f"Permanent Contribution : {permanent / total * 100:.2f} %")
    print(f"Water Category         : {hardness_category(total)}")


def main():
    while True:
        print("\n===== WATER QUALITY ANALYSIS PROGRAM =====")
        print("1. Calculate total hardness (EDTA titration)")
        print("2. Temporary and permanent hardness percentage")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            analyse_sample()
        elif choice == "2":
            hardness_contribution()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
