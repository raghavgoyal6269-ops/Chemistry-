"""
Assignment 5: Periodic Properties and Electronic Configuration
Unit VII - Periodic Properties

Name    : Raghav Goyal
Branch  : Computer Science and Engineering, Section B
"""

SYMBOLS = (
    "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca "
    "Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr "
    "Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd "
    "Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg "
    "Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm "
    "Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og"
).split()

# Subshells in order of increasing (n + l), then n
AUFBAU_ORDER = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s", "4d",
                "5p", "6s", "4f", "5d", "6p", "7s", "5f", "6d", "7p"]
CAPACITY = {"s": 2, "p": 6, "d": 10, "f": 14}
NOBLE_GASES = {2: "He", 10: "Ne", 18: "Ar", 36: "Kr", 54: "Xe", 86: "Rn"}

# Elements whose observed configuration differs from the Aufbau prediction
EXCEPTIONS = {
    24: "[Ar] 3d5 4s1",        29: "[Ar] 3d10 4s1",
    41: "[Kr] 4d4 5s1",        42: "[Kr] 4d5 5s1",
    44: "[Kr] 4d7 5s1",        45: "[Kr] 4d8 5s1",
    46: "[Kr] 4d10",           47: "[Kr] 4d10 5s1",
    57: "[Xe] 5d1 6s2",        58: "[Xe] 4f1 5d1 6s2",
    64: "[Xe] 4f7 5d1 6s2",    78: "[Xe] 4f14 5d9 6s1",
    79: "[Xe] 4f14 5d10 6s1",  89: "[Rn] 6d1 7s2",
    90: "[Rn] 6d2 7s2",        91: "[Rn] 5f2 6d1 7s2",
    92: "[Rn] 5f3 6d1 7s2",    93: "[Rn] 5f4 6d1 7s2",
    96: "[Rn] 5f7 6d1 7s2",    103: "[Rn] 5f14 7s2 7p1",
}

# Database of the first 20 elements:
# (atomic number, symbol, name, configuration, valence electrons)
FIRST_20 = [
    (1, "H", "Hydrogen", "1s1", 1),
    (2, "He", "Helium", "1s2", 2),
    (3, "Li", "Lithium", "1s2 2s1", 1),
    (4, "Be", "Beryllium", "1s2 2s2", 2),
    (5, "B", "Boron", "1s2 2s2 2p1", 3),
    (6, "C", "Carbon", "1s2 2s2 2p2", 4),
    (7, "N", "Nitrogen", "1s2 2s2 2p3", 5),
    (8, "O", "Oxygen", "1s2 2s2 2p4", 6),
    (9, "F", "Fluorine", "1s2 2s2 2p5", 7),
    (10, "Ne", "Neon", "1s2 2s2 2p6", 8),
    (11, "Na", "Sodium", "1s2 2s2 2p6 3s1", 1),
    (12, "Mg", "Magnesium", "1s2 2s2 2p6 3s2", 2),
    (13, "Al", "Aluminium", "1s2 2s2 2p6 3s2 3p1", 3),
    (14, "Si", "Silicon", "1s2 2s2 2p6 3s2 3p2", 4),
    (15, "P", "Phosphorus", "1s2 2s2 2p6 3s2 3p3", 5),
    (16, "S", "Sulphur", "1s2 2s2 2p6 3s2 3p4", 6),
    (17, "Cl", "Chlorine", "1s2 2s2 2p6 3s2 3p5", 7),
    (18, "Ar", "Argon", "1s2 2s2 2p6 3s2 3p6", 8),
    (19, "K", "Potassium", "1s2 2s2 2p6 3s2 3p6 4s1", 1),
    (20, "Ca", "Calcium", "1s2 2s2 2p6 3s2 3p6 4s2", 2),
]


def aufbau_subshells(z):
    """Fill z electrons into subshells following the Aufbau principle."""
    filled = []
    remaining = z
    for subshell in AUFBAU_ORDER:
        if remaining == 0:
            break
        electrons = min(remaining, CAPACITY[subshell[1]])
        filled.append((subshell, electrons))
        remaining -= electrons
    return filled


def to_text(subshells):
    return " ".join(f"{name}{count}" for name, count in subshells)


def short_form(z):
    """Configuration written with the preceding noble gas in brackets."""
    core = max((n for n in NOBLE_GASES if n < z), default=0)
    if core == 0:
        return to_text(aufbau_subshells(z))
    outer = aufbau_subshells(z)[len(aufbau_subshells(core)):]
    return f"[{NOBLE_GASES[core]}] {to_text(outer)}"


def observed_subshells(z):
    """Ground state subshells, including the known exceptions."""
    if z not in EXCEPTIONS:
        return aufbau_subshells(z)
    core, *outer = EXCEPTIONS[z].split()
    core_z = next(n for n, sym in NOBLE_GASES.items() if core == f"[{sym}]")
    return aufbau_subshells(core_z) + [(t[:2], int(t[2:])) for t in outer]


def period_of(z):
    for period, last in enumerate((2, 10, 18, 36, 54, 86, 118), start=1):
        if z <= last:
            return period


def block_of(z):
    if z == 2:
        return "s"
    if 58 <= z <= 71 or 90 <= z <= 103:
        return "f"
    last_of_previous = max((n for n in NOBLE_GASES if n < z), default=0)
    if z - last_of_previous <= 2:
        return "s"
    last_of_period = (2, 10, 18, 36, 54, 86, 118)[period_of(z) - 1]
    if period_of(z) > 1 and last_of_period - z <= 5:
        return "p"
    return "d"


def valence_electrons(z):
    """
    s and p block : electrons in the outermost shell
    d and f block : electrons outside the noble gas core,
                    not counting a completely filled f subshell
    """
    subshells = observed_subshells(z)
    if block_of(z) in ("s", "p"):
        outer_shell = max(int(name[0]) for name, _ in subshells)
        return sum(c for name, c in subshells if int(name[0]) == outer_shell)

    core = max(n for n in NOBLE_GASES if n < z)
    outside = subshells[len(aufbau_subshells(core)):]
    return sum(c for name, c in outside if not (name[1] == "f" and c == 14))


def classify(z):
    if z in NOBLE_GASES or z == 118:
        return "Noble gas (group 18)"
    block = block_of(z)
    if block == "f":
        return "Inner-transition element"
    if block == "d":
        if z in (30, 48, 80, 112):
            return "d-block element (not a true transition element, full d10)"
        return "Transition element"
    return "Representative element"


def analyse():
    text = input("Enter atomic number (1-118): ").strip()
    try:
        z = int(text)
    except ValueError:
        print("Please enter a whole number.")
        return
    if not 1 <= z <= 118:
        print("Atomic number must be from 1 to 118.")
        return

    print(f"\n===== Element {SYMBOLS[z - 1]} (Z = {z}) =====")
    print(f"Configuration (Aufbau) : {to_text(aufbau_subshells(z))}")
    print(f"Short form             : {short_form(z)}")
    if z in EXCEPTIONS:
        print(f"Observed (exception)   : {EXCEPTIONS[z]}")
    print(f"Period                 : {period_of(z)}")
    print(f"Block                  : {block_of(z)}")
    print(f"Valence electrons      : {valence_electrons(z)}")
    print(f"Classification         : {classify(z)}")


def show_database():
    print(f"\n{'Z':<4}{'Symbol':<8}{'Name':<12}{'Configuration':<28}Valence e-")
    print("-" * 62)
    for z, symbol, name, config, valence in FIRST_20:
        print(f"{z:<4}{symbol:<8}{name:<12}{config:<28}{valence}")


def main():
    while True:
        print("\n===== PERIODIC PROPERTIES CALCULATOR =====")
        print("1. Find properties from atomic number")
        print("2. Show database of the first 20 elements")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            analyse()
        elif choice == "2":
            show_database()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
