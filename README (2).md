# Lubricant Property Calculator

Assignment 3, Unit III (Lubricants and Lubrication): Lubricants and Their Properties

**Name:** Raghav Goyal
**Branch:** Computer Science and Engineering, Section B

## Features
1. Calculates viscosity ratio and viscosity index (ASTM D2270 method).
2. Checks that the fire point is higher than the flash point.
3. Displays cloud point and pour point.
4. Compares two lubricants by viscosity index.

## How to run
Requires Python 3.6 or later.

    python lubricant_calculator.py

## Viscosity index
U = viscosity at 40 C, Y = viscosity at 100 C, L and H = reference oil values.

    If U > H :  VI = (L - U) / (L - H) x 100
    If U <= H:  N = (log H - log U) / log Y
                VI = (10^N - 1) / 0.00715 + 100

For Y up to 70 cSt, enter L and H from the ASTM D2270 reference table.
Above 70 cSt the program calculates them:

    L = 0.8353 Y^2 + 14.67 Y - 216
    H = 0.1684 Y^2 + 11.85 Y - 97

## Sample run
U = 73.3, Y = 8.86, H = 69.48, L = 119.94 gives VI = 92
