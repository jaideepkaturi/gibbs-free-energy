# 24. Worked answers, glossary and further study

Use the answers to check reasoning as well as arithmetic. Small rounding differences are harmless; inconsistent units, a missing factor of two, or mixing a homogeneous quantity with a phase average are substantive differences.

## Worked answers

1. N = 100, x = 0.3 and y = 0.7. Nz = 600 directed observations represent Nz/2 = 300 undirected bonds. A literal finite cluster can have boundary corrections; the model uses a uniform bulk coordination.

2. The MF enthalpy is zε/4 = 1247.1693927 J/mol. The entropy is R ln 2 = 5.7631463 J mol⁻¹ K⁻¹. At 100 K, g ≈ 670.8547606 J/mol. At 300 K, g ≈ −481.7745038 J/mol. At 100 K phase separation lowers this homogeneous free energy.

3. The binodal reduced temperature is 4.8/ln 9 ≈ 2.18457414, giving T_bin ≈ 218.457414 K. The spinodal reduced temperature is 2zxy = 1.08, giving T_sp = 108 K. The binodal tests whether a finite phase split has lower free energy; the spinodal tests the sign of the response to infinitesimal composition changes.

4. For x̄ = 0.3, λ = (0.9 − 0.3)/0.8 = 0.75, so the A-poor phase contains 75 percent of the material and the A-rich phase 25 percent. For x̄ = 0.7 the fractions reverse. The endpoints stay fixed.

5. At x = 0.01, u = ln(0.01/0.99) ≈ −4.59511985. At 0.99 the value is +4.59511985. The coordinate conversion gives dT/du = 0.01 × 0.99 × dT/dx = 0.0099 × dT/dx at the A-poor point. The slope changes because its coordinate changed.

6. The weight is w = exp(−1) ≈ 0.36787944. Thus q = w/[2(1 + w)] ≈ 0.13447071. P_AB = P_BA = q. The conditional unlike probability is q/(1/2) = 0.26894142. Random contacts would give each unlike joint entry 0.25 and the conditional unlike probability 0.5. 

7. The derivation of B = L + J uses only P_ij = x_j C_(i|j) and Σ_i C_(i|j) = 1. Those properties hold for U. Interpreting B − 2L as mutual information with two bulk marginals additionally requires the neighbor marginal to equal x_i, which U generally does not satisfy. 

8. Ordinary criticality requires g_xx = g_xxx = 0, a positive stabilizing fourth derivative and a globally stable branch in this smooth ordinary case. Negative g_xxxx fails the local ordinary-critical test. Even a positive fourth derivative cannot prove that a distant phase split does not have lower free energy; the supporting envelope establishes that global condition.

9. The energy scale is multiplied by 1.5, so T_c becomes 245.6146224 K. Its critical compositions stay approximately 0.29758543 and 0.70241457 for the same z and model definition. The same r is preserved.

10. The enthalpy difference is T times the entropy difference: 80 J/mol. Both pairs still reconstruct the same g. The discrepancy shows that the inserted terms are not individually the full derivative-based thermodynamic components at that state.

11. The true endpoint may be below the numerical composition cutoff. You may not declare that the endpoint is exactly pure A-free material or that coexistence disappears below that temperature.

12. Three phase fractions give three unknowns. They sum to one and their composition-weighted sum equals x̄, giving two material constraints. When one supporting line touches all three phases, every admissible combination on that line has the same equilibrium g. Different fractions can yield different h and s while obeying g = h − Ts at the event temperature.

## A compact glossary

| Term | Meaning in this resource |
| Binodal | Boundary of globally supported two-phase coexistence |
| Boltzmann weight | Relative factor exp(−ε/RT) before local normalization |
| Censored endpoint | Endpoint limited by the numerical composition cutoff |
| Chemical potential | Free-energy change per mole of a species added at the stated constraints |
| Conditional probability | Neighbor probability given the central species |
| Conditional entropy | Uncertainty in the neighbor after the center species is specified |
| Contact closure | Explicit rule supplying local contact probabilities from x and T |
| Convex curve | Curve lying below its secants locally and globally on a convex interval |
| Convex envelope | Lowest free energy available by allowed homogeneous states and phase combinations |
| Critical point | Coalescence of equilibrium phases satisfying the stated ordinary-critical tests |
| Curvature | Second composition derivative of free energy |
| Dimensionless | Expressed as a ratio with physical units canceled |
| Equimolar | Equal mole fractions: x = y = 1/2 |
| Formula component | Energy or entropy term inserted into the explicit potential |
| Globally stable | On the lowest allowed free-energy envelope at the specified overall composition |
| Homogeneous | One macroscopic composition throughout the state under discussion |
| Lever rule | Material-balance relation giving amounts of coexisting endpoint phases |
| Local stability | Resistance to sufficiently small composition changes |
| Logit | Natural logarithm of x/(1 − x) |
| Mean field | Random independent contacts in this five-model comparison |
| Metastable | Locally stable but above some globally favorable phase combination |
| Mixing reference | Pure-component mixing contributions are assigned zero |
| Normalization | Requiring an exhaustive set of probabilities to sum to one |
| Reciprocity | Equal P_AB and P_BA for the reciprocal directed-bond population |
| Reentrance | Return of a phase region after an intervening range with different equilibrium topology |
| Residual | Difference between a computed value and a condition that should hold |
| Spinodal | Local curvature-zero boundary separating convex and concave behavior |
| Supporting tangent | A tangent line lying below the whole tested free-energy curve |
| Thermodynamic component | h or s obtained by the total temperature derivative of the chosen g |
| Three-phase event | One globally supporting line touching three compositions at the event temperature |

## Where to go next

First reproduce the MF benchmark values without looking at the answers. Then choose one pairwise comparison and explain it with the contact and entropy controls stated explicitly. Finally reproduce a research phase plot from the CSV, including the correct endpoint filters, and compare it with the explorer’s coarser estimate.

The equation crosswalk in guide/equation_coverage.json identifies the chapter containing every E group. The complete Eric report and its calculation files are preserved under reference/eric-report/. The student guide’s editable chapter sources are in chapters/, and reproducibility/build_guide.py rebuilds the illustrated PDF and offline HTML from them. The diagram builder separately regenerates S1–S8.

## Reference and scope

E. B. Sirota, Local-composition model notes (2026), unpublished research notes, is the approved underlying model material. The accompanying Eric-facing paper specifies the WM-1 five-potential calculation and its numerical checks. The counting arguments, algebra and calculus in this learning edition are local derivations of those definitions.

The illustrated arrangements are pedagogical schematics, not molecular simulations or experimental observations. No external research material, fitted dataset, additional physical interaction or new contact parameter has been introduced. The mathematical consequences are developed as far as the selected definitions support; alternative meanings of an entropy label would define a different model rather than an unannounced correction here.
