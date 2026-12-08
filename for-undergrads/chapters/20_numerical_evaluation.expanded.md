# 20. How a correct formula can be evaluated inaccurately

The research equations define continuous mathematical functions, but a computer stores numbers with finite precision. This chapter explains two practical issues: subtracting nearly equal numbers and searching for all coexistence intervals. These are numerical questions, distinct from changing the physics of the model.

## Cancellation in the reciprocal root

The direct quadratic formula for q contains D − 1. At high temperature K is close to one, so D is close to one too. If two rounded numbers agree in their leading digits, subtracting them can lose the small difference we need. Rationalizing the numerator replaces that subtraction by a division involving 1 + D.

Chapter 4 derived q = 2xy/(1 + D). For very small w, a second algebraically equivalent expression scales the denominator by w rather than constructing a large K. Like-contact entries such as x − q can also suffer cancellation in dilute cases. The report supplies positive-term alternatives:

Equation E24

$$
q=\frac{2wxy}{w+\sqrt{w^2+4(1-w^2)xy}}
$$

$$
d_0=1+D,\quad P_{AA}=\frac{2x^2}{d_0}\left(1+\frac{2(K-1)y}{d_0}\right)
$$

$$
P_{BB}=\frac{2y^2}{d_0}\left(1+\frac{2(K-1)x}{d_0}\right)
$$

The first line follows by multiplying the numerator and denominator of the D expression by w, using K = w⁻². The next lines avoid directly subtracting q from x or y. These formulas describe the same probabilities; they are not new contact models.

No finite-precision formula solves every possible extreme parameter range. The expressions involving K still require K to be representable; the w-scaled form is useful when K would become large. The calculation’s domain and parameter limits are recorded rather than replaced by unsupported infinite-range claims.

## A convex hull is a geometric search tool

Imagine sampling g at many compositions and stretching a string underneath the plotted points. The lower convex hull identifies which sampled points support the lowest piecewise-linear boundary. Long hull edges that skip intermediate sampled points bracket possible two-phase gaps.

The engine then refines the two endpoints by solving the common-tangent equations. It keeps endpoints distinct to avoid the trivial solution a = b, checks their tangent residuals, and tests whether the supporting line stays below the sampled curve. A numerical root is accepted as an equilibrium candidate only after those additional checks.

Multiple gaps are allowed from the beginning. This matters for the R-S and U-S reentrant regions and the off-center critical pairs. Searching only for one symmetric outer pair would miss part of the specified models’ behavior.

## Understand a status flag before plotting a row

A censored interval touches the composition cutoff, so its true endpoint may lie beyond the numerical domain. An unrefined interval did not meet the desired tangent-refinement threshold. Such records are useful diagnostics, but they are filtered out of the precision binodal plots.

The production CSV includes 112 cutoff-limited intervals and 24 uncensored endpoint rows that fail the refinement threshold. Keeping those records makes it possible to see where the numerical calculation becomes limited. Their presence does not authorize interpreting them as precise phase boundaries.

> Practical rule. For a precision coexistence plot, select rows with censored=False and refined=True. Use gap_id only within a temperature; it is a local interval label, not a permanent branch identity across mergers or splits. Both endpoint sides and all mirrored compositions are already present.

## What a grid check can and cannot establish

Doubling the composition grid changes the accepted endpoints by at most about 8.56 × 10⁻¹⁰ in eleven selected cases. That is useful evidence that those resolved endpoints are converged. It is not a proof that every possible narrow gap at every possible parameter value has been found. Global support is assessed on a finite sampled domain.

Scientific reporting should separate the exact model definition, the numerical procedure and the demonstrated accuracy. An algebraic identity can be exact while a plotted curve still has sampling and refinement limits.
