# Definition of the Derivative

## Slope

The slope of a line through two points measures the change in $y$ per unit change in $x$:

$$m = \frac{y_1 - y_0}{x_1 - x_0} = \frac{\Delta y}{\Delta x}$$

A secant line passes through two points of a curve. The derivative at a point is the slope of the tangent line there.

## Limit Definition

$$f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}$$

The limit studies the quotient as $h$ approaches zero, with $h \neq 0$.

## Example 1: f(x) = x²

$$f'(x) = \lim_{h \to 0} \frac{(x+h)^2 - x^2}{h} = \lim_{h \to 0} \frac{h(2x+h)}{h} = \lim_{h \to 0} (2x+h) = 2x$$

## Example 2: f(x) = 6x³

$$f'(x) = \lim_{h \to 0} \frac{6(x+h)^3 - 6x^3}{h} = \lim_{h \to 0} (18x^2 + 18xh + 6h^2) = 18x^2$$

## Numerical Approximation

For $f(x)=x^3$ at $x=2$ with $h=10^{-6}$, Python gives approximately 12.000006; the exact value is 12.
