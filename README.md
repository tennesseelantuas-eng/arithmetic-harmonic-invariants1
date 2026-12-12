# arithmetic-harmonic-invariants1
Open research project exploring common invariants between additive, multiplicative, and harmonic structures (abc conjecture &amp; prime powers)
# Beyond Addition and Multiplication: Exploring a Common Invariant Between Arithmetic and Harmonic Structures

[![DOI (v2.0)](https://zenodo.org/badge/DOI/10.5281/zenodo.25133097.svg)](https://doi.org/10.5281/zenodo.25133097)
[![DOI (All Versions)](https://zenodo.org/badge/DOI/10.5281/zenodo.25132202.svg)](https://doi.org/10.5281/zenodo.25132202)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Companion repository for the exploratory research preprint **"Beyond Addition and Multiplication: Exploring a Common Invariant Between Arithmetic and Harmonic Structures" (Version 2.0)** by Tennessee Lantuas.

> **Research Question:** *Does there exist a common invariant of additive, multiplicative, and harmonic structures, independent of their numerical representation?*

---

## Overview & Scope

This project reconstructs an exploratory mathematical inquiry moving from elementary additive triples ($1 + 8 = 9$) and Pythagorean musical intervals (octave $\ln 2$ and just fifth $\ln(3/2)$) to the *abc* conjecture, Fermat's Last Theorem, sum–product growth, and harmonic analysis.

To test whether the **logarithmic radical excess** of a sum alone determines *abc* quality:

$$D(c) = \ln\!\left(\frac{c}{\operatorname{rad}(c)}\right) = \ln(\operatorname{core}(c)), \qquad \operatorname{core}(c) = \frac{c}{\operatorname{rad}(c)}$$

this repository provides a deterministic, memory-bounded Python audit (`abc_safe_v2.py`) restricted to primitive prime-power pairs $(a, b) = (p^m, r^n)$ with $\gcd(a, b) = 1$.

**Epistemic Disclaimer:** This work is an exploratory, non-peer-reviewed preprint. The computational runs falsify a scalar $D(c)$-only sufficiency hypothesis; they do not prove the *abc* conjecture nor establish the proposed quality ceiling $q \le 5/3$.

---

## Repository Structure

```text
.
├── README.md
├── LICENSE                         # Creative Commons Attribution 4.0 (CC BY 4.0)
├── paper/
│   ├── Arithmetic_Harmonic_Invariants_V2.pdf
│   └── notes/                      # Original handwritten worksheets
├── src/
│   └── abc_safe_v2.py              # Deterministic falsification audit script (seed = 69)
└── data/
    ├── abc_v2_runA_5000.csv        # Exhaustive sweep results (c <= 5,000)
    └── abc_v2_runB_10000.csv       # Deterministic sampled sweep results (c <= 10,000)
