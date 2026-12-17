"""
Assignment 2: Boiler Water Treatment and Softening
Unit II - Boiler Problems and Softening Methods

Name    : Raghav Goyal
Branch  : Computer Science and Engineering, Section B
"""

import math

# name: (molar mass in g/mol, lime factor, soda factor)
# Lime factor = moles of Ca(OH)2 needed per mole of salt
# Soda factor = moles of Na2CO3 needed per mole of salt
SALTS = {
    "Ca(HCO3)2": (162, 1, 0),
    "Mg(HCO3)2": (146, 2, 0),
    "CaSO4":     (136, 0, 1),
    "CaCl2":     (111, 0, 1),
    "Ca(NO3)2":  (164, 0, 1),
    "MgSO4":     (120, 1, 1),
    "MgCl2":     (95, 1, 1),
    "Mg(NO3)2":  (148, 1, 1),
}

METHODS = {
    "2": {
        "name": "Lime-Soda Process",
        "principle": [
            "Calculated amounts of lime, Ca(OH)2, and soda, Na2CO3, are added",
            "to water. Soluble calcium and magnesium salts change into insoluble",
            "CaCO3 and Mg(OH)2, which are removed by settling and filtration.",
        ],
        "advantages": [
            "Economical for treating large quantities of water",
            "Raises the pH of water, which reduces corrosion",
            "Also helps remove some iron, manganese and bacteria",
            "Lowers the total dissolved solids, mainly by removing bicarbonates",
        ],
    },
    "3": {
        "name": "Zeolite (Permutit) Process",
        "principle": [
            "Hard water passes through a bed of sodium zeolite (Na2Ze), where",
            "Ca2+ and Mg2+ ions are exchanged for Na+ ions.",
            "    Na2Ze + Ca2+  ->  CaZe + 2Na+",
            "The exhausted zeolite is regenerated with 10% NaCl (brine).",
        ],
        "advantages": [
            "Reduces hardness to about 10 ppm",
            "Compact equipment that is easy to operate",
            "No sludge is formed during softening",
            "Adjusts itself to water of varying hardness",
        ],
    },
    "4": {
        "name": "Ion Exchange (Demineralisation) Process",
        "principle": [
            "Water passes through a cation exchange resin, which replaces all",
            "cations with H+, and then through an anion exchange resin, which",
            "replaces all anions with OH-. The H+ and OH- combine to form water.",
            "Resins are regenerated with dilute acid (cation) and dilute NaOH",
            "(anion).",
        ],
        "advantages": [
            "Gives water with very low hardness, about 0 to 2 ppm",
            "Removes both cations and anions",
            "Can treat highly acidic or alkaline water",
            "Suitable for high-pressure boilers",
        ],
    },
}

COMPARISON = [
    ("Feature", "Lime-Soda", "Zeolite", "Ion Exchange"),
    ("Chemical/medium", "Lime and soda", "Sodium zeolite", "Resins"),
    ("Residual hardness", "15-60 ppm", "About 10 ppm", "0-2 ppm"),
    ("Sludge formed", "Yes", "No", "No"),
    ("Regeneration", "Not applicable", "Brine (NaCl)", "Acid and alkali"),
    ("Ions removed", "Mainly Ca, Mg", "Ca, Mg", "All ions"),
    ("Equipment cost", "Low", "Moderate", "High"),
    ("Main limitation", "Sludge disposal", "Adds Na+ salts", "Costly resins"),
]


def read_number(prompt, allow_zero=False):
    """Keep asking until the user enters a valid number."""
    while True:
        text = input(prompt).strip()
        if text == "" and allow_zero:
            return 0.0
        try:
            value = float(text)
        except ValueError:
            print("  Invalid input. Please enter a number.")
            continue

        if not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
            limit = "zero or more" if allow_zero else "greater than zero"
            print(f"  Value must be {limit}.")
            continue
        return value


def chemical_requirement(volume, salts):
    """
    volume : litres of water
    salts  : {salt name: concentration in mg/L}
    Returns (lime, soda) in kg, assuming 100% pure chemicals.
    """
    lime_eq = 0.0   # mg/L as CaCO3
    soda_eq = 0.0   # mg/L as CaCO3
    for name, amount in salts.items():
        molar_mass, lime_factor, soda_factor = SALTS[name]
        caco3_eq = amount * 100 / molar_mass
        lime_eq += lime_factor * caco3_eq
        soda_eq += soda_factor * caco3_eq

    lime = (74 / 100) * lime_eq * volume / 1_000_000
    soda = (106 / 100) * soda_eq * volume / 1_000_000
    return lime, soda


def calculate():
    print("\n--- Lime-Soda Chemical Requirement ---")
    volume = read_number("Volume of water to be treated (litres): ")

    print("\nEnter each salt in mg/L (press Enter if absent).")
    salts = {name: read_number(f"  {name:<10}: ", allow_zero=True) for name in SALTS}

    lime, soda = chemical_requirement(volume, salts)

    print(f"\nLime required, Ca(OH)2  : {lime:.3f} kg")
    print(f"Soda required, Na2CO3   : {soda:.3f} kg")
    print(f"Total chemical required : {lime + soda:.3f} kg")


def explain(method):
    print(f"\n--- {method['name']} ---")
    print("Working principle:")
    for line in method["principle"]:
        print(f"  {line}")
    print("Major advantages:")
    for point in method["advantages"]:
        print(f"  * {point}")


def compare():
    print("\n--- Comparison of Softening Methods ---")
    for number, row in enumerate(COMPARISON):
        print("{:<19}{:<17}{:<16}{}".format(*row))
        if number == 0:
            print("-" * 68)


def main():
    while True:
        print("\n===== BOILER WATER SOFTENING PROGRAM =====")
        print("1. Calculate lime and soda requirement")
        print("2. Explain Lime-Soda process")
        print("3. Explain Zeolite process")
        print("4. Explain Ion Exchange process")
        print("5. Compare all three methods")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            calculate()
        elif choice in METHODS:
            explain(METHODS[choice])
        elif choice == "5":
            compare()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
