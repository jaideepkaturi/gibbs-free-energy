# 22. Numerical derivatives and reproducible benchmarks

The final methods equations can look formidable because they compress a numerical procedure into a few lines. This chapter unpacks them. The goal is not to require programming experience; it is to understand what is being approximated and why independent checks matter.

## Finite differences come from a local series

A Taylor series approximates a smooth function near a point by a polynomial. Evaluating that polynomial at r + d and r − d cancels some terms in their difference. This produces the familiar centered slope estimate. A suitable combination at spacings d and 2d cancels more error terms:

Equation T28

$$
f(r+d)=f(r)+d f^{\prime}(r)+\frac{d^2}{2}f^{\prime\prime}(r)+\cdots
$$

$$
\frac{f(r+d)-f(r-d)}{2d}=f^{\prime}(r)+O(d^2)
$$

$$
\frac{-f(r+2d)+8f(r+d)-8f(r-d)+f(r-2d)}{12d}=f^{\prime}(r)+O(d^4)
$$

The notation O(d²) means the leading remaining error scales like d squared as d becomes small, under the smoothness assumptions of the expansion. The fourth-order combination has leading truncation error scaling as d to the fourth power. It does not mean every computed value has four correct decimal places.

The report applies this stencil to F_x as a function of r, at a fixed endpoint composition, to obtain the mixed derivative F_xr used in the slope formula:

Equation E25

$$
F_{xr}\simeq\frac{-F_x(r+2d)+8F_x(r+d)-8F_x(r-d)+F_x(r-2d)}{12d}
$$

$$
d=\max(10^{-5},10^{-4}r)
$$

The step is max(10⁻⁵, 10⁻⁴r). A smaller step reduces truncation error only until finite-precision subtraction becomes important. The chosen stencil is checked against an independent complex-step evaluation in the numerical validation; the latter is a separate mathematical differentiation technique and is not required to follow the phase-diagram derivation.

## Curvature on a nonuniform grid

Near the pure-component endpoints the grid has closely spaced logarithmic points, while the center uses a more nearly uniform spacing. A simple equal-spacing second-difference formula would be inappropriate across changing spacings. Instead compare the two neighboring secant slopes and divide by an average distance:

Equation E28

$$
g_{xx,i}\simeq\frac{2}{x_{i+1}-x_{i-1}}\left[\frac{g_{i+1}-g_i}{x_{i+1}-x_i}-\frac{g_i-g_{i-1}}{x_i-x_{i-1}}\right]
$$

This estimate locates sign changes in the explorer’s sampled curvature and hence its spinodal overlay. It is a finite-grid approximation. The precision numerical engine uses propagated derivatives of the explicit functions, so the explorer overlay and the refined research traces have different numerical roles.

## Taylor coefficients as a bookkeeping device

Suppose a function is stored locally as polynomial coefficients a_0, a_1, a_2 and so forth. The coefficients include factorial denominators, so the second coefficient is half the second derivative. Products of two polynomials automatically collect terms of the same power:

Equation T29

$$
f(x+d)=a_0+a_1d+a_2d^2+\cdots,\quad a_0=f(x),\quad a_1=f_x(x),\quad a_2=f_{xx}(x)/2
$$

$$
(1+2d)(3+4d)=3+10d+8d^2
$$

The small multiplication in the second line gives a concrete example: the coefficient of d is 1 × 4 + 2 × 3 = 10. For a quotient, choose its coefficients so multiplying back by the denominator reproduces the numerator. Exponentials and logarithms follow from their derivative identities. These rules lead to the engine’s recurrences:

Equation E29

$$
a_n=\frac{f^{(n)}}{n!},\qquad (ab)_n=\sum_{k=0}^n a_kb_{n-k}
$$

$$
c=a/b:\quad c_0=a_0/b_0,\quad c_n=\frac{a_n-\sum_{k=1}^n b_kc_{n-k}}{b_0}
$$

$$
c=e^a:\quad c_0=e^{a_0},\quad c_n=\frac{1}{n}\sum_{k=1}^n ka_kc_{n-k}
$$

$$
c=\ln a:\quad c_0=\ln a_0,\quad c^{\prime}=a^{\prime}/a,\qquad\sqrt{a}=e^{(\ln a)/2}
$$

Read the first line as the product rule for entire truncated polynomials. In the quotient recurrence, c_n is solved using already known lower coefficients. For the exponential recurrence, the identity (e^a)′ = a′e^a supplies the coefficients. The logarithm uses c′ = a′/a, and the square root is computed as exp[(ln a)/2].

Multiplying coefficient n by n! recovers the nth derivative. The method propagates derivatives through the same explicit contact functions as the function values, up to the required order. It avoids inventing a separate free-energy formula for the derivatives. The mixed slope derivative F_xr still uses the explicit finite-difference stencil stated above.

## What has been checked

| Check | Recorded result for the research calculation |
| Main numerical checks | 42 out of 42 pass |
| Selected grid-doubling cases | Maximum endpoint shift about 8.56 × 10⁻¹⁰ |
| Accepted tangent residual | Maximum 1.505 × 10⁻⁷ in dimensionless F_x |
| Endpoint slope comparison | 30 endpoints; scaled error at most 2.30 × 10⁻⁶ |
| Mixed derivative comparison | Scaled error at most 3.75 × 10⁻¹² |
| Python/browser scalar agreement | 135 comparisons; maximum scaled difference 1.48 × 10⁻¹³ |
| Browser multi-gap fixtures | 6 out of 6 pass |

The research validation scripts define the scaling and thresholds for each test. Read a residual together with its units, scaling and acceptance criterion. A small number without that context is not an accuracy claim.

For a simple independent scalar comparison, you can use absolute error or the following explicitly defined scaled error:

Equation T30

$$
e_{\rm abs}=|v_{\rm computed}-v_{\rm reference}|,\qquad e_{\rm scaled}=\frac{|v_{\rm computed}-v_{\rm reference}|}{\max(1,|v_{\rm reference}|)}
$$

The denominator avoids dividing by a reference value close to zero. This teaching definition illustrates one common convention; the supplied research test records remain authoritative for the conventions used in each of their checks.

## Reproduce a benchmark before drawing a conclusion

Use the MF values from E30 in Chapter 9: the binodal and spinodal at x = 0.1, and g, h and s at x = 1/2 and 300 K. Then compare contact normalization, reciprocity and the identity g = h − Ts as separate tests. Passing one does not automatically establish the others.

The reference package includes validation_benchmarks.csv and slope_validation.csv so these checks can be made without reading values from an image. The undergraduate edition preserves every research CSV byte-for-byte. Teaching schematics and extra derivations have their own checks and never replace the precision dataset.
