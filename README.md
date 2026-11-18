# Python-Basic-Code-
10 essential Python and DSA programs in a clean, interactive command-line menu.
# 🐍 Python Practice

> 10 essential Python & DSA programs wrapped in a clean, interactive command-line menu. Built with modular logic, safe input validation, and zero external dependencies.

---

## ✨ Key Highlights

- 🧩 Modular Architecture: Core algorithms are separated from CLI input/output for easy reuse and testing.
- 🛡️ Safe Input Handling: Built-in validation prevents crashes on invalid or empty entries.
- ⚡ Optimized Logic: Includes $O(\sqrt{n})$ prime checking and sign-preserving digit reversal.
- 📦 Zero Dependencies: Runs out of the box using only Python's standard library[cite: 3].

---

## 📋 Programs Included

| # | Program | What It Does | Time Complexity |
|:-:|---------|--------------|:---------------:|
| 1 | 🔢 Even or Odd | Checks whether an integer is even or odd. | $O(1)$ |
| 2 | 🏆 Largest of Three | Finds the maximum value among three numbers. | $O(1)$ |
| 3 | 🔍 Prime Number Check | Tests primality via optimized $6k \pm 1$ trial division. | $O(\sqrt{n})$ |
| 4 | ❗ Factorial | Computes $n!$ iteratively for non-negative integers. | $O(n)$ |
| 5 | 🌀 Fibonacci Series | Generates the first $n$ terms of the Fibonacci sequence. | $O(n)$ |
| 6 | 🔄 Reverse a Number | Reverses digits while keeping negative signs intact. | $O(\log_{10} n)$ |
| 7 | 🪞 Palindrome Check | Verifies if a non-negative integer reads the same backward. | $O(\log_{10} n)$ |
| 8 | ➕ Sum of List | Calculates the total of user-provided integers. | $O(n)$ |
| 9 | 📈 Largest in List | Finds the maximum element in a list via linear scan. | $O(n)$ |
| 10 | 🎯 Linear Search | Finds the first index of a target value (or returns `-1`). | $O(n)$ |

[cite: 3]

---

## 📁 Project Structure

```text
python-practice/
├── coding_practice_10_programs_2.py   # Core algorithms & interactive CLI menu
├── .gitignore                         # Standard Python ignore rules
└── README.md                          # Project documentation
