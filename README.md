# Beyond Addition and Multiplication

## Exploring a Common Invariant Between Arithmetic and Harmonic Structures

[![DOI V2](https://zenodo.org/badge/DOI/10.5281/zenodo.25133097.svg)](https://doi.org/10.5281/zenodo.25133097)
[![DOI All Versions](https://zenodo.org/badge/DOI/10.5281/zenodo.25132202.svg)](https://doi.org/10.5281/zenodo.25132202)
[![License](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)

**Author:** Tennessee Lantuas  
**Version:** 2.0  
**Date:** December 12, 2026  
**Status:** Exploratory research preprint

---

## Research Question

> Does there exist a common invariant of additive,
> multiplicative, and harmonic structures,
> independent of their numerical representation?

## Abstract

This exploratory research investigates potential
connections between arithmetic structures,
prime factorization, logarithmic transformations,
musical intervals, and the abc conjecture.

Starting from the elementary identity:

$$
1+2^3=3^2
$$

the study develops a mathematical framework
and a reproducible computational protocol
for testing candidate invariants.

## Mathematical Framework

For primitive positive integer triples:

$$
a+b=c
$$

$$
\gcd(a,b)=1
$$

The abc quality is defined as:

$$
q=\frac{\ln(c)}{\mathrm{radlog}(abc)}
$$

where the denominator is defined by:

$$
\mathrm{radlog}(abc)=\ln(\mathrm{rad}(abc))
$$

The logarithmic radical excess is:

$$
D(c)=\ln\left(\frac{c}{\mathrm{rad}(c)}\right)
$$

The associated integer compression factor is:

$$
K(c)=\frac{c}{\mathrm{rad}(c)}
$$

Therefore:

$$
D(c)=\ln(K(c))
$$

## Harmonic Representation

Using the octave and the Pythagorean fifth:

$$
U=\ln(2)
$$

$$
V=\ln(3/2)
$$

The quality of the triple (1, 8, 9)
can be rewritten as:

$$
q=\frac{2(U+V)}{2U+V}
$$

This is an exact algebraic reformulation,
not a proof of a universal harmonic invariant.

## Generalization

For distinct primes p and r,
and positive integer exponents m and n:

$$
a=p^m
$$

$$
b=r^n
$$

$$
c=p^m+r^n
$$

The quality becomes:

$$
q=\frac{\ln(c)}
{\ln(p)+\ln(r)+\ln(\mathrm{rad}(c))}
$$

## Computational Methodology

The Python implementation uses:

- Direct radical computation
- Prime-power enumeration
- Coprimality verification
- Bounded result storage
- Pair and execution-time budgets
- Deterministic sampling
- Random seed: 69
- Timestamped TXT and CSV exports
- No external Python dependencies

## Experimental Results

| Parameter | Run A | Run B |
|---|---:|---:|
| Maximum c | 5,000 | 10,000 |
| Candidate pairs | 150,477 | 477,319 |
| Examined pairs | 150,477 | 300,000 |
| Valid pairs | 150,356 | 299,906 |
| Coverage | 100% | 62.851% |
| Reported runtime | 0.141 s | 0.282 s |
| Maximum observed q | 1.426565 | 1.426565 |

Runtime measurements were reported from
an Android device running Termux.

## Selected High-Quality Triples

| a | b | c | Quality q |
|---:|---:|---:|---:|
| 3 | 125 | 128 | 1.426565 |
| 625 | 2048 | 2673 | 1.360723 |
| 5 | 1024 | 1029 | 1.297214 |
| 13 | 243 | 256 | 1.272790 |
| 125 | 2187 | 2312 | 1.242438 |
| 64 | 6561 | 6625 | 1.193599 |

## Falsification Results

The experiments demonstrate that identical
logarithmic radical excess does not uniquely
determine abc quality.

For K(c) = 64:

| Triple | Quality q |
|---|---:|
| 3 + 125 = 128 | 1.426565 |
| 2441 + 2551 = 4992 | 0.425756 |
| 4889 + 4967 = 9856 | 0.417191 |

The largest observed quality difference
for this compression factor was:

$$
\Delta q \approx 1.009374
$$

Consequently, D(c) alone is insufficient
to determine abc quality.

## Epistemic Disclaimer

This work is an exploratory,
non-peer-reviewed mathematical preprint.

The computational results falsify the hypothesis
that D(c) alone uniquely determines abc quality.

They do not:

- Prove the abc conjecture.
- Establish a universal arithmetic invariant.
- Establish the proposed quality ceiling q <= 5/3.
- Demonstrate a universal connection between
  arithmetic and musical harmony.

The broader research question remains open.

## Repository Structure

```text
.
├── README.md
├── LICENSE
├── paper/
│   ├── Arithmetic_Harmonic_Invariants_V2.pdf
│   └── notes/
├── src/
│   └── abc_safe_v2.py
└── data/
    ├── abc_v2_runA_5000.csv
    └── abc_v2_runB_10000.csv
```

## Execution

Python 3.8 or later is required.

```bash
python src/abc_safe_v2.py
```

## Scientific References

The research draws conceptual inspiration from:

- Pythagorean musical intervals
- Euclidean arithmetic
- Euler's prime product
- Fermat's Last Theorem
- Catalan's conjecture and Mihailescu's theorem
- Erdos-Szemeredi sum-product phenomenon
- The abc conjecture of Masser and Oesterle

## Publication and Citation

Tennessee Lantuas (2026).

Beyond Addition and Multiplication:
Exploring a Common Invariant Between
Arithmetic and Harmonic Structures.

Version 2.0. Zenodo.

https://doi.org/10.5281/zenodo.25133097

## License

Creative Commons Attribution 4.0 International
(CC BY 4.0).

Copyright (c) 2026 Tennessee Lantuas.

Reuse, redistribution, and adaptation are
permitted under the terms of this license.

## Research Philosophy

The objective is not to defend an initial
hypothesis at all costs, but to expose it
to reproducible tests and potential falsification.

An unsuccessful hypothesis can still contribute
to mathematical understanding.
