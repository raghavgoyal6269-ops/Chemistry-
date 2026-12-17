# Water Quality Analysis Program

Assignment 1, Unit I (Water Chemistry): Water Analysis and Hardness Calculation

**Name:** Raghav Goyal
**Branch:** Computer Science and Engineering, Section B

## Features
1. Calculates total hardness in mg/L (ppm) as CaCO3 from EDTA titration data.
2. Displays the water hardness category.
3. Calculates the percentage contribution of temporary and permanent hardness.

## How to run
Requires Python 3.6 or later.

    python water_hardness.py

## Formula
    Hardness = (V x M x 100000) / S

V = volume of EDTA (mL), M = molarity of EDTA, S = volume of water sample (mL)

## Classification (USGS scale)
| Hardness (mg/L as CaCO3) | Category |
|---|---|
| 0 to 60 | Soft |
| Above 60, up to 120 | Moderately Hard |
| Above 120, up to 180 | Hard |
| Above 180 | Very Hard |

## Sample run
Input: sample = 50 mL, EDTA = 12.5 mL, molarity = 0.01 M
Output: 250.00 mg/L as CaCO3, Very Hard
