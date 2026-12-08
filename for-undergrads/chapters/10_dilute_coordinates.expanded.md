# 10. Seeing dilute mixtures: research Figure 4

A linear composition axis treats the interval from 0.4 to 0.5 as equally wide as the interval from 0 to 0.1. But the change from one A in a million sites to one A in a thousand sites is also scientifically meaningful, even though both points crowd near zero on that axis.

## Odds and the logit coordinate

The ratio x/(1 − x) compares the abundance of A with B. It is sometimes called the odds of A. Taking its natural logarithm defines u. The inverse relation converts u back into x:

Equation E11

$$
u=\ln\frac{x}{1-x},\qquad x=\frac{1}{1+e^{-u}},\qquad x\leftrightarrow1-x\ \Longleftrightarrow\ u\leftrightarrow-u
$$

At x = 1/2 the odds are one and u = 0. For A-poor mixtures u is negative; for A-rich mixtures it is positive. Exchanging A and B replaces the odds by their reciprocal and therefore changes the sign of u. This is why the logit plot keeps symmetry about its center.

![Schematic S8: Changing coordinates does not change the mixture](../schematics/S08_logit.png)

Schematic S8. The same seven compositions are shown on linear and natural-logit axes. Equal logit steps correspond to equal ratios of x/(1 − x). Exchanging A and B changes u to −u, so equimolar composition is at u = 0.

The schematic plots the same seven compositions twice. No model parameter changes. A change of coordinate changes spacing on the page, not the physical sample or its phase boundary.

![Research Figure 4: Dilute wings on the natural-logit axis](../figures/04_phase_diagrams_logit.png)

Research Figure 4. Same data and conventions as Figure 3. The composition domain is 10^-10 to 1−10^-10; all mirror compositions are explicitly exported.

## Read Figure 4 from the center outward

Near u = 0, inspect the central phase structure. Far to the left and right, inspect dilute wings that were compressed in Figure 3. The data are the same coexistence and spinodal records; the natural-logit axis makes another part of their geometry visible.

The phase calculation uses a finite interval, x from 10⁻¹⁰ to 1 − 10⁻¹⁰. Mathematically, the pure endpoints would be at infinite negative and positive logit, so they cannot be plotted at finite u. Missing very-low-temperature tails may reflect this cutoff rather than disappearance of coexistence.

## How derivatives transform

Changing coordinates also changes numerical slopes. Differentiate u = ln x − ln(1 − x). The two terms add, because differentiating the second logarithm brings an additional minus sign.

Equation T16

$$
\frac{du}{dx}=\frac{1}{x}+\frac{1}{1-x}=\frac{1}{x(1-x)},\qquad\frac{dx}{du}=x(1-x)
$$

$$
x=0.01:\ u=\ln(1/99)=-4.595119850,\qquad x=1/2:\ u=0
$$

A small physical composition change near a dilute endpoint can correspond to a substantial change in u. For that reason dT/dx and dT/du have different numerical magnitudes and units of coordinate change. Neither is more correct. They answer different plotting questions, and Figure 10 supplies both.

> Calculator check. x = 0.01 gives u ≈ −4.59512; x = 0.99 gives +4.59512. Equal logit increments approximately multiply dilute concentrations by a fixed factor.
