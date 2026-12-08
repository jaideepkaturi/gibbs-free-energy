# 16. Follow the curves into a dilute limit: research Figure 11

A dilute limit is not simply a very small plotted number. It is an approximation obtained by identifying which terms dominate as x approaches zero within a stated temperature regime. A good asymptotic formula explains a trend and gives a check on the numerical solution, while making its range of validity explicit.

## Start with the mean-field stationarity equation

For the symmetric outer pair, the common tangent is horizontal, so F_x = 0. In the A-poor wing, x is much smaller than one. Then 1 − 2x is close to one and ln[x/(1 − x)] is close to ln x.

Equation T21

$$
0=F_x=z(1-2x)+r\ln[x/(1-x)]\quad{\rm (symmetric\ outer\ tangent)}
$$

$$
x\ll1:\quad1-2x\simeq1,\quad\ln[x/(1-x)]\simeq\ln x
$$

$$
r_{\rm bin}\simeq\frac{z}{\ln(1/x)},\qquad x_{\rm bin}\simeq e^{-z/r}
$$

Solving gives r_bin approximately z/ln(1/x), or equivalently x_bin approximately exp(−z/r). The approximation improves in the dilute regime; it is not intended to reproduce the entire coexistence curve or its near-critical composition.

At r = 1 and z = 6, the leading approximation is x ≈ exp(−6) ≈ 0.00247875. The exact MF endpoint is close, but not identical, because the neglected terms are still finite. The scalar equation F_x = 0 can be solved to quantify that difference.

## U-C has a different asymptotic structure

The U probabilities contain denominators involving both x and the weight w. An expansion requiring x much smaller than w is therefore more restrictive than merely x much smaller than one. In this regime the U-C potential has a leading term proportional to x times a constant plus x ln x:

Equation T22

$$
x\ll w:\quad F_{\rm U-C}\simeq x[A(r)+rw\ln x]
$$

$$
A(r)=\frac{z(1+w)}{2}-w(1+r)
$$

$$
F_x\simeq A(r)+rw(\ln x+1)=0
$$

$$
\ln x\simeq-1-\frac{A(r)}{rw}=\frac{1}{r}-\frac{z(1+w)}{2rw}
$$

Differentiate with respect to x at fixed r and set the result to zero for the dilute member of the symmetric outer pair. The extra +1 comes from the derivative of x ln x. Retaining that term is necessary to obtain the stated exponent correctly.

Equation E20

$$
r_{{\rm bin},{\rm MF}}\sim\frac{z}{\ln(1/x)}\quad (x\to0)
$$

$$
F_{\rm U-C}\sim x\left[\frac{z(1+w)}{2}-w(1+r)+rw\ln x\right]\quad(x\ll w)
$$

$$
\ln x_{{\rm bin},{\rm U-C}}\sim\frac{1}{r}-\frac{z(1+w)}{2rw}
$$

The first line summarizes the MF result. The next two state the U-C expansion and its endpoint consequence. As r decreases, w = exp(−1/r) becomes very small; the term involving 1/(rw) drives ln x to a very large negative value. Thus x becomes double-exponentially small in the low-temperature asymptotic sense, much more rapidly than the MF exponential tail.

![Research Figure 11: Dilute coexistence wings and the mean-field logarithmic limit](../figures/11_dilute_wings_and_asymptote.png)

Research Figure 11. Only resolved endpoints x<0.02. Dashed MF asymptote follows the stated regular-solution model. No shared low-temperature asymptote is imposed on the other four free energies. Domain-censored intervals are documented in phase_census.csv.

## Separate an analytic limit from a numerical cutoff

Figure 11 plots resolved numerical endpoints with x < 0.02. The dashed MF line is the stated asymptote. No common asymptotic law is assigned to all five models. The U-C analysis explains why a finite composition grid may lose the outer tail early even when the mathematical model continues to predict it.

The production domain stops at x = 10⁻¹⁰ and its mirror. A solution touching that edge is recorded as censored: the calculation has run out of composition range. It is not reported as an exact pure phase. Keeping that distinction prevents a numerical limitation from becoming a false physical conclusion.

The limits also have an order. An expansion at fixed positive r with x tending to zero is not automatically uniform as r tends to zero too, because w changes at the same time. The requirement x much smaller than w tells you what must be checked when interpreting the U-C expression.

> Reading task. Compare the left and right panels of Figure 11. Ask which differences are coordinate effects and which are model-dependent tails. Use the asymptotic expression only in the wing for which its small-parameter conditions apply.
