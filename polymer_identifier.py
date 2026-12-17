"""
Assignment 4: Polymer Classification and Identification
Unit IV - Polymer and Polymerization

Name    : Raghav Goyal
Branch  : Computer Science and Engineering, Section B
"""

THERMOPLASTIC = "Thermoplastic"
THERMOSETTING = "Thermosetting"
RUBBER = "Elastomer (synthetic rubber), thermosetting after vulcanisation"


def polymer(name, kind, monomers, properties, applications,
            aliases=(), biodegradable=False):
    """Create the record for one polymer."""
    return {
        "name": name,
        "kind": kind,
        "monomers": monomers,
        "properties": properties,
        "applications": applications,
        "aliases": aliases,
        "biodegradable": biodegradable,
    }


POLYMERS = [
    polymer("PVC", THERMOPLASTIC,
            "Vinyl chloride",
            ["Strong and durable", "Resists water, acids and alkalis",
             "Good electrical insulator", "Self-extinguishing"],
            ["Water pipes", "Cable insulation", "Flooring", "Window frames"],
            aliases=("Polyvinyl chloride",)),
    polymer("PMMA", THERMOPLASTIC,
            "Methyl methacrylate",
            ["Highly transparent", "Lighter than glass",
             "Good weather resistance"],
            ["Lenses", "Aircraft windows", "Vehicle tail lights", "Sign boards"],
            aliases=("Polymethyl methacrylate", "Plexiglas", "Acrylic")),
    polymer("Teflon", THERMOPLASTIC,
            "Tetrafluoroethylene",
            ["Chemically very inert", "High heat resistance",
             "Very low friction", "Excellent electrical insulator"],
            ["Non-stick coatings", "Gaskets and seals", "Bearings",
             "Wire insulation"],
            aliases=("PTFE", "Polytetrafluoroethylene")),
    polymer("Nylon-6", THERMOPLASTIC,
            "Caprolactam",
            ["Tough and elastic", "High tensile strength",
             "Resists abrasion"],
            ["Tyre cords", "Ropes", "Brush bristles", "Machine parts"]),
    polymer("Nylon-6,6", THERMOPLASTIC,
            "Hexamethylenediamine and adipic acid",
            ["High mechanical strength", "High melting point",
             "Resists abrasion"],
            ["Gears", "Bearings", "Textile fibres", "Parachutes"]),
    polymer("Polyester (PET)", THERMOPLASTIC,
            "Ethylene glycol and terephthalic acid",
            ["Strong and crease resistant", "Low water absorption",
             "Good chemical resistance"],
            ["Textile fibres", "Bottles", "Films", "Magnetic tapes"],
            aliases=("Polyester", "PET", "Terylene", "Dacron")),
    polymer("Phenol-formaldehyde resin", THERMOSETTING,
            "Phenol and formaldehyde",
            ["Hard and rigid", "Heat resistant",
             "Good electrical insulator"],
            ["Electrical switches and plugs", "Cooker handles", "Adhesives",
             "Brake linings"],
            aliases=("Phenol-formaldehyde", "PF", "PF resin", "Bakelite")),
    polymer("Urea-formaldehyde resin", THERMOSETTING,
            "Urea and formaldehyde",
            ["Hard and light coloured", "Good electrical insulator",
             "Resists oils and solvents"],
            ["Electrical fittings", "Plywood adhesive", "Laminates", "Buttons"],
            aliases=("Urea-formaldehyde", "UF", "UF resin")),
    polymer("Buna-N", RUBBER,
            "1,3-Butadiene and acrylonitrile",
            ["Excellent resistance to oils and fuels", "Heat resistant",
             "Resists abrasion"],
            ["Oil seals", "Fuel hoses", "Gaskets", "Fuel tank linings"],
            aliases=("Nitrile rubber", "NBR")),
    polymer("Buna-S", RUBBER,
            "1,3-Butadiene and styrene",
            ["High abrasion resistance", "Good load bearing capacity",
             "Good ageing resistance"],
            ["Vehicle tyres", "Shoe soles", "Conveyor belts",
             "Cable insulation"],
            aliases=("SBR", "Styrene butadiene rubber")),

    # Biodegradable polymers
    polymer("PHBV", THERMOPLASTIC,
            "3-Hydroxybutanoic acid and 3-hydroxypentanoic acid",
            ["Degraded by bacteria", "Tough and flexible"],
            ["Packaging", "Orthopaedic devices", "Controlled drug release"],
            biodegradable=True),
    polymer("Nylon-2-Nylon-6", THERMOPLASTIC,
            "Glycine and 6-aminohexanoic acid",
            ["Degraded by microorganisms", "Polyamide with alternating units"],
            ["Biomedical materials", "Degradable fibres and films"],
            biodegradable=True),
    polymer("PLA", THERMOPLASTIC,
            "Lactic acid",
            ["Compostable under industrial conditions", "Made from renewable sources",
             "Stiff and transparent"],
            ["Food packaging", "3D printing", "Medical implants"],
            aliases=("Polylactic acid",), biodegradable=True),
    polymer("PGA", THERMOPLASTIC,
            "Glycolic acid",
            ["Absorbed safely by the body", "High tensile strength"],
            ["Absorbable surgical stitches", "Tissue engineering"],
            aliases=("Polyglycolic acid",), biodegradable=True),
]


def simplify(text):
    """Ignore case, spaces and punctuation while matching names."""
    return "".join(ch for ch in text.lower() if ch.isalnum())


def find_polymer(user_input):
    key = simplify(user_input)
    for item in POLYMERS:
        names = (item["name"],) + item["aliases"]
        if key in [simplify(name) for name in names]:
            return item
    return None


def show_polymer(item):
    print(f"\n===== {item['name']} =====")
    print(f"Type          : {item['kind']}")
    print(f"Biodegradable : {'Yes' if item['biodegradable'] else 'No'}")
    print(f"Monomer(s)    : {item['monomers']}")
    print("Important properties:")
    for point in item["properties"]:
        print(f"  * {point}")
    print("Engineering applications:")
    for point in item["applications"]:
        print(f"  * {point}")


def list_polymers(biodegradable):
    title = "Biodegradable" if biodegradable else "Non-biodegradable"
    print(f"\n--- {title} Polymers ---")
    for item in POLYMERS:
        if item["biodegradable"] == biodegradable:
            print(f"  {item['name']:<27}{item['kind'].split(',')[0]}")


def search():
    name = input("Enter polymer name: ")
    item = find_polymer(name)
    if item:
        show_polymer(item)
    else:
        print("Polymer not found. Use option 2 or 3 to see available names.")


def main():
    while True:
        print("\n===== POLYMER IDENTIFICATION SYSTEM =====")
        print("1. Identify a polymer")
        print("2. List non-biodegradable polymers")
        print("3. List biodegradable polymers")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            search()
        elif choice == "2":
            list_polymers(biodegradable=False)
        elif choice == "3":
            list_polymers(biodegradable=True)
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
