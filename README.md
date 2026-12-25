# Interactive Calculator & Unit Converter

A menu-driven command-line program written in Python 3.10+.

## Run

    python calculator.py

## Features

- Add, subtract, multiply and divide
- Conversions: km to miles, Celsius to Fahrenheit, kg to pounds, USD to INR
- Re-asks on invalid or empty input; handles division by zero

The USD to INR rate is a fixed, approximate value (December 2026), not a live rate.
Edit it in the `FACTORS` dictionary.

## Tests tried

Text input, empty input, negative numbers, division by zero, `nan`, an invalid
menu choice and Ctrl+D.
