# Water Softening Requirement Program

Assignment 2, Unit II (Boiler Problems and Softening Methods): Boiler Water Treatment and Softening

**Name:** Raghav Goyal
**Branch:** Computer Science and Engineering, Section B

## Features
1. Calculates the theoretical lime and soda requirement for a given volume of water.
2. Explains the Lime-Soda, Zeolite and Ion Exchange processes.
3. Compares the three methods.

## How to run
Requires Python 3.6 or later.

    python water_softening.py

## Method
Each salt is converted to its CaCO3 equivalent: amount x 100 / molar mass.

    Lime (mg/L) = 74/100  x [temporary Ca + 2 x temporary Mg + permanent Mg]
    Soda (mg/L) = 106/100 x [permanent Ca + permanent Mg]

All terms in brackets are CaCO3 equivalents. Chemicals are assumed 100% pure.
Only calcium and magnesium salts are considered.

## Sample run
Volume: 10000 L; Ca(HCO3)2 = 162, Mg(HCO3)2 = 73, CaSO4 = 136, MgCl2 = 95 (mg/L)

Lime = 2.220 kg, Soda = 2.120 kg, Total = 4.340 kg
