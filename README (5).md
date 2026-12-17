# Wavelength to Frequency Converter

Assignment 6: Wavelength to Frequency Conversion (IR spectroscopy)

**Name:** Raghav Goyal
**Branch:** Computer Science and Engineering, Section B

## What it does
Takes a wavelength in micrometres and calculates the frequency (Hz) and
wavenumber (cm^-1).

## How to run
Requires Python 3.6 or later.

    python wavelength_converter.py

## Formulae
    frequency  = c / wavelength          (c = 299792458 m/s)
    wavenumber = 1 / wavelength          (= 10000 / wavelength in um, in cm^-1)

## Sample run
Input: 5 um
Output: frequency = 5.9958e+13 Hz, wavenumber = 2000.00 cm^-1
