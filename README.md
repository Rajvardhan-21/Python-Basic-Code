# Python Basic Code

**10 foundational Python & Data Structures/Algorithms programs wrapped in a clean, modular, zero-dependency interactive CLI.**

---

## Key Highlights

- **Modular Design:** Core functions separated from interactive CLI I/O for reusability and testing.
- **Safe Input Validation:** Helper utilities (`get_int_input`, `get_int_list_input`) prevent crashes on invalid or empty entries.
- **Optimized Algorithms:** Includes `O(√n)` primality checking and sign-preserving digit reversal.
- **Zero External Dependencies:** Runs using only Python's standard library.

## Programs Included

| # | Program | Description | Time Complexity |
| :-: | :--- | :--- | :-: |
| 1 | Even or Odd | Checks parity of an integer | `O(1)` |
| 2 | Largest of Three | Finds maximum among three numbers | `O(1)` |
| 3 | Prime Number Check | Optimized `6k ± 1` trial division | `O(√n)` |
| 4 | Factorial | Iterative `n!` for non-negative integers | `O(n)` |
| 5 | Fibonacci Series | Generates first `n` Fibonacci terms | `O(n)` |
| 6 | Reverse a Number | Reverses digits while preserving sign | `O(log₁₀ n)` |
| 7 | Palindrome Check | Checks non-negative integer palindrome | `O(log₁₀ n)` |
| 8 | Sum of List | Totals space-separated integers | `O(n)` |
| 9 | Largest in List | Linear-scan maximum | `O(n)` |
| 10 | Linear Search | Returns first matching index or `-1` | `O(n)` |

## Installation & Execution

```bash
git clone https://github.com/Rajvardhan-21/Python-Basic-Code.git
cd Python-Basic-Code
python coding_practice_10_programs.py
```

## Project Structure

```text
Python-Basic-Code/
├── coding_practice_10_programs.py   # Core algorithms & interactive CLI menu
├── .gitignore
├── LICENSE
├── .github/workflows/ci.yml
└── README.md
```

## Author & License

**Rajvardhan Yadav** · B.Sc. Data Science Student, VSIT Mumbai · [GitHub](https://github.com/Rajvardhan-21)  
Licensed under the [MIT License](./LICENSE).
