"""
Assignment 3: Lubricants and Their Properties
Unit III - Lubricants and Lubrication

Name    : Raghav Goyal
Branch  : Computer Science and Engineering, Section B

Viscosity index is calculated by the ASTM D2270 method.
  U = viscosity of the oil at 40 C
  Y = viscosity of the oil at 100 C
  L = viscosity at 40 C of a reference oil with VI = 0 and the same Y
  H = viscosity at 40 C of a reference oil with VI = 100 and the same Y
"""

import math


def read_number(prompt, minimum=None):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  Invalid input. Please enter a number.")
            continue

        if not math.isfinite(value):
            print("  Invalid input. Please enter a number.")
        elif minimum is not None and value < minimum:
            print(f"  Value must be at least {minimum}.")
        else:
            return value


def read_viscosities():
    """Read kinematic viscosity at 40 C and 100 C (mm2/s, same as cSt)."""
    while True:
        v40 = read_number("Kinematic viscosity at 40 C (cSt): ", minimum=2)
        v100 = read_number("Kinematic viscosity at 100 C (cSt): ", minimum=2)
        if v40 > v100:
            return v40, v100
        print("  Viscosity at 40 C must be greater than at 100 C. Enter again.")


def viscosity_index(v40, v100):
    """Return the viscosity index (ASTM D2270)."""
    if v100 > 70:
        h = 0.1684 * v100**2 + 11.85 * v100 - 97
    else:
        print(f"From the VI reference table, for viscosity {v100} cSt at 100 C:")
        h = read_number("  H value: ", minimum=2)

    # Method for oils with VI of 100 or more (needs only H)
    if v40 <= h:
        n = (math.log10(h) - math.log10(v40)) / math.log10(v100)
        return (10**n - 1) / 0.00715 + 100

    # Method for oils with VI below 100 (needs L and H)
    if v100 > 70:
        l = 0.8353 * v100**2 + 14.67 * v100 - 216
    else:
        l = read_number("  L value: ", minimum=2)
        while l <= h:
            print("  L must be greater than H. Check the table.")
            l = read_number("  L value: ", minimum=2)

    return (l - v40) / (l - h) * 100


def analyse_lubricant():
    print("\n--- Lubricant Property Analysis ---")
    v40, v100 = read_viscosities()
    vi = viscosity_index(v40, v100)

    flash = read_number("Flash point (C): ")
    fire = read_number("Fire point (C): ")
    cloud = read_number("Cloud point (C): ")
    pour = read_number("Pour point (C): ")

    print("\n===== RESULTS =====")
    print(f"Viscosity ratio (40 C / 100 C) : {v40 / v100:.2f}")
    print(f"Viscosity index                : {round(vi)}")
    print(f"Flash point                    : {flash:g} C")
    print(f"Fire point                     : {fire:g} C")
    if fire > flash:
        print("Fire point check               : OK, fire point is higher than flash point")
    else:
        print("Fire point check               : NOT OK, please check the readings")
    print(f"Cloud point                    : {cloud:g} C")
    print(f"Pour point                     : {pour:g} C")


def compare_lubricants():
    print("\n--- Compare Two Lubricants ---")
    results = []
    for number in (1, 2):
        print(f"\nLubricant {number}")
        name = input("Name: ").strip() or f"Lubricant {number}"
        v40, v100 = read_viscosities()
        results.append((name, round(viscosity_index(v40, v100))))

    (name1, vi1), (name2, vi2) = results
    print(f"\n{name1}: VI = {vi1}")
    print(f"{name2}: VI = {vi2}")

    if vi1 == vi2:
        print("Both lubricants have the same viscosity index.")
    else:
        better = name1 if vi1 > vi2 else name2
        print(f"{better} has the higher viscosity index.")
        print("Its viscosity changes less with temperature.")


def main():
    while True:
        print("\n===== LUBRICANT PROPERTY CALCULATOR =====")
        print("1. Analyse a lubricant")
        print("2. Compare two lubricants by viscosity index")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            analyse_lubricant()
        elif choice == "2":
            compare_lubricants()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
