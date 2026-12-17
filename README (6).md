# Beer-Lambert Law Calculator

Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy)

**Name:** Raghav Goyal
**Branch:** Computer Science and Engineering, Section B

## What it does
Calculates the concentration of a solution from its absorbance, molar
absorptivity and path length.

## How to run
Requires Python 3.6 or later.

    python beer_lambert.py

## Formula
    A = e x c x l        so        c = A / (e x l)

| Symbol | Meaning | Unit |
|---|---|---|
| A | Absorbance | none |
| e | Molar absorptivity | L mol^-1 cm^-1 |
| c | Concentration | mol/L |
| l | Path length | cm |

## Sample run
Input: A = 0.5, e = 5000, l = 1
Output: c = 1.0000e-04 mol/L
