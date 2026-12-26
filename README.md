# Calculus Explorer

A Python command-line tool for exploring polynomial functions.

## Features

- Evaluate a polynomial at a given x-value
- Calculate first and second derivatives
- Find real critical numbers
- Analyze increasing and decreasing intervals
- Classify local extrema
- Find absolute extrema on a closed interval
- Plot the function with endpoints and critical points

## Installation

Requires Python 3 and the dependencies listed in requirements.txt.

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python project.py
```

Enter coefficients from the highest power to the constant term,
separated by spaces. Include zeros for missing terms.

For example, `1 0 -3 0` represents x³ − 3x.

The program then asks for an x-value and a closed interval.

## Limitations

Currently supports polynomials with numerical coefficients.
Graphs use 500 evenly spaced sample points.
If the solver cannot enumerate all real critical numbers,
the program reports that the analysis is incomplete.

## Built with

Python, SymPy, NumPy, and Matplotlib.

Developed as a learning project.
