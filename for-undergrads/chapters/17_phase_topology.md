# 17. Reentrance, three phases and off-center criticality: research Figure 12

A familiar sketch of a symmetric phase diagram has one dome centered at x = 1/2. The five specified functions show why symmetry alone does not require that topology. To understand the richer cases, distinguish a local minimum, a globally stable homogeneous phase and a coexistence interval.

## A local expansion around the center

Let δ be the displacement x − 1/2. Since each potential is symmetric, odd powers about the center vanish. The first terms of the expansion are:

!D landau

The quadratic coefficient is the center curvature. If it is positive, sufficiently small deviations cost free energy. If it is negative, they lower it. At a zero quadratic coefficient, the fourth-order term matters. A negative fourth derivative does not give the usual ordinary critical stabilization. More distant parts of the curve can still lie below the center, so this local series never replaces the global support test.

## Analytic center-curvature checks

For R, q_x vanishes at the center and q_xx = −2w. In J_R = B_R − L, first differentiate at fixed q and then add the q response. At the center, the fixed-q second derivative is 4w and J_q = −2/r. Their combination gives J_R,xx below. For U, collect its two normalization denominators into Z_A and Z_B, and write Q for its total unlike fraction. The logarithmic sum simplifies before differentiating:

!D center_steps

Here the comma in J_R,xx denotes the total composition derivative of the R entropy function. M_A is the actual U neighbor-A marginal, generally different from x. The symbols Z_A, Z_B, M_A and Q are temporary algebraic abbreviations, not new model parameters. Differentiate at fixed r, so w is constant in this calculation. Combining zq_xx or zQ_xx/2 with r times the appropriate entropy curvature gives the four report expressions:

!E centercurvature

These four expressions follow by differentiating the explicit reciprocal or U contacts and then evaluating at x = 1/2. They are useful checks on the numerical derivatives. For R-C, w is positive at positive temperature, so its center-curvature zero occurs at r = z/2 − 1. With z = 6 this is r = 2, or 200 K, and in this case it is the globally stable centered ordinary critical point.

The other models can have several center thresholds, or off-center criticality at a higher temperature. A zero from one of these expressions must therefore be classified using the higher derivatives and the supporting envelope before assigning it an equilibrium meaning.

!F 12

## Follow R-S through temperature

Just below its upper critical temperature, R-S has two separate coexistence gaps related by reflection. They are separated by a stable central homogeneous interval. At about 162.562 K, the side gaps join in a three-phase event involving a central composition of 1/2 and two outer compositions. Below that event, one outer gap spans the center.

At about 48.0895 K a second three-phase event changes the topology again. Below it a central stable region reappears, with coexistence gaps on its sides. This return of a stable central mixture after an intervening temperature range of demixing is reentrance.

U-S also has a stable central region at sufficiently low temperature, below its event near 48.0139 K. U-C instead has side gaps that merge near 165.122 K. Its low-temperature central positive curvature describes a locally stable but globally metastable branch, rather than the same central equilibrium remixing.

## Derive the R-S off-center critical relation

It helps to introduce v = xy because the reciprocal contact solution depends on composition through this product. Differentiating q gives q_x = (1 − 2x)/D. A further derivative produces the first expression below. The third derivative factors into a symmetry factor 1 − 2x and a bracket.

!D offcenterderive

At an off-center critical point, 1 − 2x is not zero, so the bracket must vanish. Combine that condition with F_xx = 0. Eliminating r gives D² = 6(K − 1)v. But the definition of D also gives D² = 1 + 4(K − 1)v, so v_c = 1/[2(K − 1)]. Substitution into the curvature condition yields the compact research relation:

!E offcenter

Once r_c is found from the first line, compute v_c and solve x(1 − x) = v_c for the mirrored compositions. The requirement v_c < 1/4 makes them genuinely off center. The accepted solution still needs the positive-fourth-derivative and global-support tests; algebraic candidate conditions alone do not establish equilibrium.

## Numerical landmarks

| Model and event | Temperature and coexisting or critical compositions |
| R-S upper critical pair | 163.743082 K; x ≈ 0.297585 and 0.702415 |
| U-C upper critical pair | 200.058592 K; x ≈ 0.156606 and 0.843394 |
| R-S lower three-phase event | 48.089522 K; x ≈ 0.00000383781, 0.5, 0.99999616219 |
| R-S upper three-phase event | 162.561816 K; x ≈ 0.1922112181, 0.5, 0.8077887819 |
| U-S three-phase event | 48.013892 K; x ≈ 0.0009776252, 0.5, 0.9990223748 |
| U-C three-phase event | 165.122378 K; x ≈ 0.0203189636, 0.5, 0.9796810364 |

The negative-fourth-derivative center thresholds occur at 66.131681 and 161.534895 K for R-S, 67.878098 K for U-S, and 53.571872 and 122.770696 K for U-C. They are separate entries in the event data, rather than additional ordinary critical temperatures.

## Why three-phase amounts can be nonunique

At a three-phase event, one supporting line touches three compositions. Three phase fractions must add to one and must reproduce the overall A fraction. Those are two constraints on three unknown fractions. Without an additional specification, more than one set of amounts can satisfy them. All yield the same equilibrium g on the supporting line, but their enthalpy and entropy averages can differ while continuing to obey g = h − Ts at that temperature.

> Concept check. Does a symmetric curve force its only critical composition to be 1/2? No. Symmetry allows two mirrored off-center critical points. Does a positive center curvature prove a stable central phase? No. Check whether the center is on the global lower envelope.
