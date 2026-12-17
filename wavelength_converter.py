"""
Assignment 6: Wavelength to Frequency Conversion

Name    : Raghav Goyal
Branch  : Computer Science and Engineering, Section B
"""

import math

SPEED_OF_LIGHT = 299792458  # m/s


def frequency(wavelength_um):
    """Frequency in Hz from wavelength in micrometres."""
    return SPEED_OF_LIGHT / (wavelength_um * 1e-6)


def wavenumber(wavelength_um):
    """Wavenumber in cm^-1 from wavelength in micrometres (1 cm = 10000 um)."""
    return 10000 / wavelength_um


def read_wavelength():
    """Keep asking until the user enters a positive number."""
    while True:
        try:
            value = float(input("Enter wavelength in micrometres: "))
        except ValueError:
            print("  Invalid input. Please enter a number.")
            continue

        if math.isfinite(value) and value > 0:
            return value
        print("  Wavelength must be greater than zero.")


def main():
    print("===== WAVELENGTH TO FREQUENCY CONVERTER =====")
    while True:
        wavelength = read_wavelength()

        print(f"\nFrequency  : {frequency(wavelength):.4e} Hz")
        print(f"Wavenumber : {wavenumber(wavelength):.2f} cm^-1")

        again = input("\nCalculate another? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you!")
            break


if __name__ == "__main__":
    main()
