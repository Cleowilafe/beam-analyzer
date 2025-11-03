# Beam Analyzer

**Beam Analyzer** is a Python-based structural analysis tool designed to compute support reactions, shear forces, and bending moments for 2D beams under static loading.  
The project bridges classical engineering methods with computational modeling by implementing static equilibrium analysis using NumPy and Matplotlib.

---

## Overview

This tool performs static analysis for simply supported beams subjected to concentrated loads.  
It calculates the vertical reactions at the supports and generates shear force and bending moment diagrams along the beam’s length.

The implementation is modular, allowing future extensions such as distributed loads, additional support conditions, and symbolic solutions.

---

## Core Methodology

The analysis is based on classical equations of static equilibrium:

\[
\sum F_y = 0 \quad \Rightarrow \quad R_A + R_B = \sum_i P_i
\]

\[
\sum M_A = 0 \quad \Rightarrow \quad R_B \cdot L = \sum_i P_i \cdot a_i
\]

where  
- \(R_A\) and \(R_B\) are the vertical reactions at the supports,  
- \(P_i\) is the magnitude of each applied load,  
- \(a_i\) is the distance of each load from the left support, and  
- \(L\) is the total beam length.

For any position \(x\) along the beam:

\[
V(x) = R_A - \sum_{i} P_i \ \text{for} \ a_i < x
\]

\[
M(x) = R_A \cdot x - \sum_{i} P_i (x - a_i) \ \text{for} \ a_i < x
\]

These relationships are evaluated numerically over a discretized domain to construct the shear and moment diagrams.

---



