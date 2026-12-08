# 21. Derive the contact-temperature response

This optional chapter supplies the calculus behind the contact response used in the thermodynamic components and the browser explorer. It uses b = 1/r as inverse reduced temperature. Here b is not a coexistence endpoint.

## Reciprocal contacts: logarithmic differentiation

Start from the odds relation q²/[(x − q)(y − q)] = exp(−2b). Taking logarithms turns the product and quotient into sums. At fixed x, both x and y stay constant, while q changes with b. Differentiating a term −ln(x − q) gives a positive q_b/(x − q), because its inner derivative is −q_b.

Equation T27

$$
2\ln q-\ln(x-q)-\ln(y-q)=-2b
$$

$$
\left(\frac{2}{q}+\frac{1}{x-q}+\frac{1}{y-q}\right)q_b=-2
$$

$$
\frac{db}{dT}=-\frac{b}{T},\qquad\frac{db}{dr}=-\frac{1}{r^2}
$$

Solve the middle line for q_b. The denominator is positive for interior positive probabilities, so q_b is negative. Increasing inverse reduced temperature corresponds to decreasing T, and it reduces reciprocal unlike contacts as expected from their positive energy cost.

The last line converts derivatives in b to derivatives in T or r. It follows from b = ε/(RT) with ε held fixed. The negative sign is essential: b decreases as temperature rises.

## Independently normalized contacts: a logistic derivative

For a central A, the unlike conditional fraction is u_A = yw/(x + yw). For a central B it is u_B = xw/(y + xw). These u_A and u_B are temporary contact-fraction symbols, not the logit coordinate u from Figure 4.

Because w = exp(−b), dw/db = −w. Apply the quotient rule to either fraction. The resulting numerator factors into the unlike probability times its complementary like probability:

Equation E26

$$
\frac{\partial q}{\partial b}=-\frac{2}{2/q+1/(x-q)+1/(y-q)}
$$

$$
u_A=C^U_{B\mid A},\quad u_B=C^U_{A\mid B},\qquad\frac{\partial u_j}{\partial b}=-u_j(1-u_j)
$$

Both unlike conditional fractions therefore decrease as b increases. The derivative has largest magnitude near a conditional probability of one half and becomes small near zero or one. The contact construction stays normalized under differentiation because the two conditional derivatives in a column add to zero.

## Translate response into h and s

Begin with g = h_form(b) − T s_form(b), still at fixed composition. Differentiating with respect to T gives h_form,T − s_form − T s_form,T. The derivative-based entropy is the negative of this expression. Replace each temperature derivative of a contact-dependent term using db/dT = −b/T.

Equation E27

$$
s=s_{\rm form}+\frac{b}{T}\frac{\partial h_{\rm form}}{\partial b}-b\frac{\partial s_{\rm form}}{\partial b}
$$

$$
h=h_{\rm form}+b\frac{\partial h_{\rm form}}{\partial b}-Tb\frac{\partial s_{\rm form}}{\partial b}
$$

$$
\frac{\partial s_C}{\partial b}=-R\sum_{ij}\frac{\partial P_{ij}}{\partial b}\ln C_{i\mid j}
$$

The first line is the resulting entropy. Substituting it into h = g + Ts gives the second line. Both are exactly the same total derivatives as s = −RF_r and h = ε(F − rF_r), simply expressed through b for convenient browser evaluation.

To obtain the last line, differentiate s_C = −RΣ P ln C. The derivative produces a P_b ln C term plus P C_b/C. Since P = x_j C, the latter sums to Σ_j x_j Σ_i C_b, which vanishes because each conditional column remains normalized. What remains is the explicit weighted-log expression shown.

## Check the meaning of a derivative numerically

At a chosen x and r, evaluate the complete free energy at two nearby temperatures, recomputing contacts both times. Divide their difference by the temperature difference. The negative of this slope should approach the thermodynamic entropy as the spacing becomes small enough to control truncation error but not so small that roundoff dominates.

Repeat the same finite difference while artificially freezing the original contacts. The result generally differs. This experiment demonstrates the chain rule in the actual model, rather than merely naming it.

> Sign check. At fixed x, q_b < 0 and db/dT < 0, so q_T > 0. The reciprocal unlike-contact fraction rises with temperature. This does not imply that the thermodynamic enthalpy is simply zεq: the response of the chosen entropy functional still enters the derivative-based decomposition.
