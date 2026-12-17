# IR Functional Group Identifier

Assignment 8: IR Functional Group Identification

**Name:** Raghav Goyal
**Branch:** Computer Science and Engineering, Section B

## What it does
A menu-driven program that takes an IR peak (cm^-1) and displays the probable
functional group or groups. The ranges are stored in a list of tuples.

## How to run
Requires Python 3.6 or later.

    python ir_identifier.py

## Sample run
Input: 1700
Output: C=O (carbonyl)

## Note
The ranges are approximate and some overlap, so a peak can match more than one
group. The full IR spectrum is needed to confirm a group.
