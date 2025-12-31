# Numerical Analysis Algorithms in Python

This repository contains Python implementations of various numerical analysis methods used for solving linear equations and finding roots of non-linear functions. These implementations are ported from MATLAB.

## Algorithms Implemented

### 1. Root Finding Methods
- **Bisection Method (`ikiye_bolme.py`):** Iteratively narrows down the interval [a, b] where the root lies.
- **Newton-Raphson Method (`newton_raphson.py`):** Uses the derivative of the function to converge quickly to a root.
- **Secant Method (`kiris_yontemi.py`):** Uses a succession of roots of secant lines to approximate the root.
- **Fixed-Point Iteration (`sabit_nokta.py`):** Solves equations of the form x = g(x).

### 2. Systems of Linear Equations
- **Jacobi Method (`jacobi.py`):** An iterative algorithm for determining the solutions of a strictly diagonally dominant system of linear equations.
- **Gauss-Seidel Method (`gauss_seidel.py`):** An iterative method similar to Jacobi but updates values immediately, often converging faster.

## Requirements

- Python 3.x
- NumPy

```bash
pip install numpy
```

## Usage

Each script is standalone. You can run them directly from the console:

```bash
python newton_raphson.py
```
