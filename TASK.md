# Task List: Numerical Methods Improvements

## Code Quality & Pythonic Standards

- [ ] **Remove MATLAB Comments**
  - **File:** All `.py` files
  - **Issue:** Large blocks of commented-out MATLAB code are present at the bottom of files.
  - **Fix:** Remove these blocks to keep the repository clean, or move them to a separate `reference/` folder if needed for comparison.

- [ ] **Rename Shadowed Variables**
  - **File:** `gauss_seidel.py`, `jacobi.py`, etc.
  - **Issue:** The variable name `iter` shadows the built-in Python function `iter()`.
  - **Fix:** Rename `iter` to `max_iter` or `iterations`.

- [ ] **Documentation**
  - **File:** All `.py` files
  - **Issue:** Missing function docstrings.
  - **Fix:** Add Python docstrings (`""" ... """`) explaining parameters and return values for functions like `f(x)`, `df(x)`.

- [ ] **Fix Typo**
  - **File:** `sabit_nokta.py`
  - **Issue:** Comment says "fonlsiyon" instead of "fonksiyon".
  - **Fix:** Correct the spelling.
