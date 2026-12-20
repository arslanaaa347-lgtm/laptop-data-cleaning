# Laptop Data Cleaning

This project cleans a messy laptop price dataset using Python and pandas.

## Problem
The raw dataset (`laptopData.csv`) had 1303 rows, including a junk index 
column, 30 rows with missing values, and duplicate entries.

## Solution
`test.py` drops the junk column, removes rows with missing values, and 
removes duplicate rows using pandas.

## Result
The cleaned dataset (`laptop_cleaned.csv`) has 1244 rows, with no missing 
values or duplicates.
