# 11. Two ways to compare temperatures: research Figures 5 and 6

A model comparison can answer two different questions. What happens at the same physical interaction energy? And what differences remain after each model’s upper critical temperature is used as its own reference? The plots use separate axes to keep these questions distinct.

## Figure 5: hold the contact-energy scale fixed

The reduced temperature is r = RT/ε. In the default comparison, all models share ε/R = 100 K, so T = 100r K. Replacing T by r therefore just divides every vertical coordinate by 100. Relative shifts between models remain intact.

!F 5

The mean-field maximum is r_c = 3. R-S ends much lower, at r_c ≈ 1.63743. Those values are not fitted independently: they follow from different functions F(x,r,z) with the same interaction parameter. The reduced-energy plot is therefore a fair common-energy comparison of those specified functions.

## Figure 6: let each model define its own critical scale

Suppose instead that we shift and divide temperature by each model’s highest ordinary critical temperature. The quantity t is zero at that model’s upper critical point and is negative below it.

!E critical_scale

This operation aligns the upper critical temperatures. It does not move critical compositions toward 1/2 or remove additional transition events. A curve that ends off center still ends off center. A model that has several coexistence intervals can retain those intervals after the temperature normalization.

!F 6

The term upper matters because some models have other center thresholds and three-phase events at lower temperatures. T_c here always means the highest globally stable ordinary critical temperature used for the normalization, not any arbitrary root of a curvature equation.

| Model | Upper critical T and critical composition |
| MF | 300.000000 K at x = 0.500000 |
| R-S | 163.743082 K at x ≈ 0.297585 and 0.702415 |
| R-C | 200.000000 K at x = 0.500000 |
| U-S | 222.150935 K at x = 0.500000 |
| U-C | 200.058592 K at x ≈ 0.156606 and 0.843394 |

## A worked normalization

For MF at 250 K, t = (250 − 300)/300 = −1/6. For R-C at that same physical temperature, t = (250 − 200)/200 = 0.25. Equal physical temperature is therefore not equal distance from the two critical points.

Conversely, t = −0.5 means 150 K for MF but 100 K for R-C under the common ε calibration. Always state the temperature coordinate before comparing curves. Otherwise a shape difference and a scale difference can become confused.

> Reading question. R-C and U-C have upper critical temperatures differing by only about 0.059 K. Does Figure 6 make their phase diagrams identical? No. Their critical compositions and lower-temperature gap structure differ. Matching a single temperature cannot make two different free-energy functions equivalent.
