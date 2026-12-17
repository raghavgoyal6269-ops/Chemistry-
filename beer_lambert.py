"""
Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy)

Name    : Raghav Goyal
Branch  : Computer Science and Engineering, Section B
"""

import math


def concentration(absorbance, epsilon, path_length):
    """Concentration in mol/L from A = epsilon * c * l."""
    return absorbance / (epsilon * path_length)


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


def main():
    print("===== BEER-LAMBERT LAW CALCULATOR =====")
    while True:
        absorbance = read_number("Absorbance (A): ", allow_zero=True)
        epsilon = read_number("Molar absorptivity (L mol^-1 cm^-1): ")
        path_length = read_number("Path length (cm): ")

        result = concentration(absorbance, epsilon, path_length)
        print(f"\nConcentration : {result:.4e} mol/L")

        again = input("\nCalculate another? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you!")
            break


if __name__ == "__main__":
    main()
