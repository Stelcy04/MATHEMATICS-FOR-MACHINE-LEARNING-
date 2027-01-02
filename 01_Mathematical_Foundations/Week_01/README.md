# 📐 Week 01 — Mathematical Foundations

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.5-013243?logo=numpy&logoColor=white)

**[Topics](#topics) · [Environment](#computing-environment) · [Evidence](#evidence) · [Outcomes](#learning-outcomes)**

![A secant line approaching the tangent line](assets/secant_to_tangent.gif)

*As h approaches 0, the secant slope approaches f′(1) = 2.* ([Code](assets/secant_to_tangent.py))

```mermaid
flowchart LR
    A[Algebra] --> B[Limits] --> C[Derivatives] --> D[Python checks]
```

First week of building the mathematical foundations for Machine Learning: algebra, introductory differential calculus and Python.

## Learning Objectives

- Review factorization identities and binomial expansion.
- Understand the derivative as the slope of a tangent line.
- Apply the limit definition and basic differentiation rules.
- Set up a Python environment to check and visualize results.

## Topics

| Topic | Contents |
|-------|----------|
| [Factorization](Algebra/factorization.md) | Difference of squares, sum and difference of cubes, fourth powers, binomial expansion |
| [Definition of the derivative](Calculus/derivative_definition.md) | Slope, tangent line, limit definition, worked examples |
| [Study log, January 1, 2027](Calculus/study_log_2027-01-01.md) | Sum, difference and product rules |
| [Differentiation rules](Calculus/differentiation_rules.md) | Constant, identity, power, constant multiple, linearity |

## Computing Environment

- Windows 11, Visual Studio Code, Jupyter Notebook
- Python 3.12.16 (Anaconda, environment `ds-lab`)

| Library | Version |
|---------|---------|
| NumPy | 2.5.5 |
| Pandas | 3.1.0 |
| SciPy | 1.18.1 |
| Statsmodels | 0.15.0 |
| Scikit-learn | 1.9.1 |
| Matplotlib | version not recorded |

NumPy and Matplotlib were used for the visualization; the other libraries were imported to verify the installation.

## Evidence

### Environment

Python version, platform and interpreter.

![Python environment](Evidence/01_python_environment.png)

Installed scientific libraries.

![Scientific libraries](Evidence/02_scientific_libraries.png)

### Algebra

Difference of squares and sum of cubes.

![Algebra exercises](Evidence/03_algebra_exercises.png)

Cubic binomial expansion.

![Binomial expansion](Evidence/03b_binomial_expansion.png)

### Calculus in Python

Tangent line to $f(x)=x^3$ at $x=2$.

![Derivative visualization](Evidence/04_derivative_visualization.png)

Code for the plot.

![Visualization code](Evidence/04b_derivative_visualization_code.png)

Numerical approximation of the derivative.

![Derivative approximation](Evidence/04c_derivative_approximation.png)

### Handwritten Work

<details>
<summary>📓 View handwritten notes (in Spanish)</summary>

Slope, secant and tangent lines.

![Slope and tangent](Evidence/05_handwritten_exercises_01.jpg)

Limit definition and distributive property.

![Limit definition](Evidence/05_handwritten_exercises_02.jpg)

Derivative of $x^2$ from the definition.

![Derivative of x squared](Evidence/05_handwritten_exercises_03.jpg)

Constant and identity rules.

![Constant and identity rules](Evidence/05_handwritten_exercises_04.jpg)

Power rule and the start of the $6x^3$ derivation.

![Power rule](Evidence/05_handwritten_exercises_05.jpg)

Completion of the $6x^3$ derivation.

![Derivative of 6x cubed](Evidence/05_handwritten_exercises_06.jpg)

</details>

### Errata for the Handwritten Notes

The photographs are unedited apart from rotation.

- For $f(x)=x^2$, the numerator is $f(x+h)-f(x) = (x+h)^2 - x^2$, not $f(x+h)^2 - f(x)^2$.
- The limit expression defines $f'(x)$, not $f(x)$.
- The final line on the last page should read $\frac{d}{da}(a^n) = na^{n-1}$; for example, $\frac{d}{da}(3a^3) = 9a^2$.

## Challenges

- The distributive property needs further practice.

## Learning Outcomes

- Checked factorization and expansion identities numerically.
- Practised deriving $2x$ and $18x^2$ from the limit definition.
- Began applying basic differentiation rules.
- Visualized a tangent line and approximated a derivative in Python.

## Next Week

- Practise the distributive property.
- Practise the product rule and consolidate its proof from the limit definition.
