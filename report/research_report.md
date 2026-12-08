# Local composition, entropy and phase equilibrium

Working interpretations authorized by Jaideep; model terminology has not been confirmed by Eric.

Research report WM-1 | 7 December 2026

Prepared for Eric B. Sirota and Jaideep Katuri. All scientific results in this release are conditional on the explicitly declared WM-1 interpretations.

Companion assets: CSV data, separate PDF/SVG/PNG plots, an offline HTML explorer, complete equations, source photographs, reproduction code and validation records.

This is a complete first working-model research package. It is ready for equation review and numerical exploration; it does not claim final confirmation of the source terminology.

## Abstract

Five explicit symmetric binary mixing free energies are constructed from the supplied local-composition model and email requirements. Single entropy is interpreted as ideal site entropy, corrected entropy as conditional neighbor entropy, renormalized contacts as the reciprocal Boltzmann construction, and the NRTL-labelled comparator as the photographed unbalanced two-fluid construction. The default coordination is z=6 and the unlike-contact energy is epsilon/R=100 K, giving a 300 K mean-field critical temperature. All interpretations are provisional and authorized for this exploratory comparison.

The highest ordinary critical temperatures are 300.000 K (MF), 163.743 K (R-S), 200.000 K (R-C), 222.151 K (U-S) and 200.059 K (U-C). R-S and U-C have paired off-center critical compositions. R-S exhibits upper and lower three-phase degeneracies, and U-S exhibits a lower three-phase degeneracy. These features are missed by a solver restricted to one symmetric coexistence gap. Center-curvature zeros with negative fourth derivative are local stability thresholds rather than ordinary critical points.

Temperature-dependent contacts also make the assigned contact energy and inserted entropy differ from thermodynamic enthalpy and entropy derived from the same free energy. That distinction is retained in every dataset. Forty-two numerical checks pass; independent source-only derivations reproduce the principal critical and triple-event values. The production domain is 15-360 K with composition tails down to 10^-10. Censored tails and failed endpoint refinements are explicit. Fourteen plot families, full-precision CSVs and an offline parameter explorer accompany the report.

## Reading map

| Part | What it establishes |
|---|---|
| Specification | Background, units, contact probabilities, five scalar potentials and their source-to-interpretation mapping. |
| Thermodynamics and methods | Temperature derivatives, common tangents, global convexification, critical classification and numerical tolerances. |
| Results | Critical/triple events, model comparisons, component consistency, dilute behavior and temperature scaling. |
| Figure atlas | Every report plot with its source CSV and interpretation. Separate vector/raster files are provided. |
| Reproduction and provenance | Validation records, CSV dictionary, widget usage, assumptions and actual research references. |

## Purpose, scope and interpretation status

This report turns the photographed local-composition model and Eric's plotting request into five explicit, reproducible scalar free-energy models. Its purpose is to compare how contact renormalization and the chosen entropy expression alter homogeneous free energies, global phase equilibria, critical behavior and dilute limits. The accompanying data files and offline explorer use the same working definitions.

The source material does not uniquely define the terms single entropy, corrected entropy or NRTL for this comparison. Jaideep authorized best-guess definitions on 7 December 2026, provided they are stated explicitly. WM-1 is that declared interpretation. Results are conditional mathematical predictions of these equations, not confirmation that they are the equations Eric intended or a validated description of an experimental material.

The five labels are MF (mean field), R-S (renormalized contacts with single-site ideal entropy), R-C (renormalized contacts with conditional neighbor entropy), U-S and U-C (the photographed unbalanced two-fluid construction with the respective entropies). U is called the two-fluid NRTL interpretation throughout. It is not presented as the canonical published NRTL excess-Gibbs model. No undocumented nonrandomness parameter is introduced.

Only the supplied model photographs, Eric's photographed email and independently derived mathematics are used as research inputs. The literature discussed inside the photographs was not independently consulted. The references section identifies the actual sources used, rather than importing unverified literature claims.

## Background and scientific questions

In a randomly mixed equal-size binary system, the probability of finding species i next to species j is the bulk fraction of i. Energetic preferences change local neighbor populations. A local-composition approximation must distinguish normalization of each neighbor distribution from conservation of the bulk composition and reciprocity of physical A-B contacts.

The photographed model introduces availability corrections to restore the appropriate bulk marginals. It contrasts this construction with a separately normalized two-fluid approximation. It also replaces the bulk ideal entropy with a conditional local-neighbor expression. Those two operations are logically distinct: a balanced contact population does not automatically minimize whichever free-energy function is subsequently assigned to it.

Eric's central question is how renormalization changes phase-boundary values and slopes across composition regimes. His email also requests five variants, linear and logit composition views, dilute wings, absolute and scaled temperatures, critical-temperature comparisons, energy/entropy decompositions, machine-readable data and a secondary look toward zero temperature. Here both coexistence boundaries and spinodals are included, with their different physical meanings stated.

## Notation, units and reference state

x is the mole fraction of A, and 1-x that of B. Equal molecular sizes allow mole, volume and site fractions to coincide in this working example. C(i|j) means the probability of neighbor i conditioned on center j; the second index labels the column. P_ij is the probability of an oriented contact. All logarithms are natural. Endpoint terms use the continuous convention 0 ln 0=0.

epsilon is the positive unlike-contact energy in joules per mole of contacts. Like-contact energies are explicitly chosen to be zero. z is the number of contacts per site; the default z=6 is an illustrative cube-based choice motivated by the photographed discussion, not a measured parameter. The factor z/2 prevents double counting physical bonds. Self-contact terms have not been discarded from an arbitrary interaction matrix: zero is the specified like-contact reference of this symmetric example.

The scalar g is a mixing free energy per mole of sites or molecules. Pure-component mixing references are zero. We use Gibbs notation for the equal-size incompressible comparison, with no modeled excess mixing volume or pressure dependence. Under other constraints the appropriate Helmholtz/internal-energy interpretation would need to be specified. No claim about a full pressure-dependent equation of state is made.

The default contact energy is chosen so that the mean-field critical temperature is 300 K. The same physical epsilon and z are used for all five variants. A separate normalization by each model's upper ordinary critical temperature is a presentation choice, not a recalibration of its interaction energy.

```text
(E1)
x_A=x; x_B=1-x; P_ij=x_j C(i|j)
```

```text
(E2)
R=8.31446261815324 J mol^-1 K^-1
r=RT/epsilon; b=1/r; w=exp(-1/r); F=g/epsilon
```

```text
(E3)
z=6; epsilon=100 R=831.446261815324 J/mol contacts
Omega=z epsilon; T_c,MF=Omega/(2R)=300 K
```

```text
(E4)
L=x ln(x)+(1-x) ln(1-x)
B=sum_ij P_ij ln(P_ij)
J=sum_j x_j sum_i C(i|j) ln[C(i|j)]=B-L
```

## Contact models and probability constraints

For a reciprocal physical contact population, the conditional probabilities normalize, both marginals of P equal the bulk fractions, and P is symmetric. In the binary case these constraints leave one independent unlike-contact variable q. The random limit is q=x(1-x). The total oriented unlike weight is 2q, which is why a factor-of-two convention must accompany any contact energy.

WM-1 chooses the symmetric Boltzmann kernel with like weights one and unlike weight exp(-epsilon/RT). A multiplicative renormalization enforcing both marginals gives the binary odds relation below. The rationalized positive root is used; subtracting nearly equal quadratic roots would be inaccurate in dilute or weak-interaction limits. Algebraically equivalent stable formulas evaluate x-q and 1-x-q in the implementation.

The odds exponent is derived from this declared kernel. It is not asserted to resolve the different Delta and energy-counting conventions on photographed pages 7-8. That convention ambiguity is preserved as a source-to-interpretation distinction.

For the two-fluid interpretation, each center's neighbor distribution is normalized using bulk availability directly. The columns normalize, but the other bulk marginal and A-B reciprocity generally fail away from the equimolar composition. These failures are diagnostics of the chosen approximation. They are not repaired secretly, since doing so would turn it into a different contact model.

```text
(E5)
sum_i C(i|j)=1; sum_j x_j C(i|j)=x_i
P_ij=P_ji
```

```text
(E6)
P_AA=x-q; P_AB=P_BA=q; P_BB=1-x-q
0 <= q <= min(x,1-x)
```

```text
(E7)
q^2/[(x-q)(1-x-q)]=exp(-2/r)
K=exp(2/r); D=sqrt[1+4(K-1)x(1-x)]
q=2x(1-x)/(1+D); C(i|j)=P_ij/x_j
```

```text
(E8)
C_U(A|A)=x/[x+(1-x)w]
C_U(B|A)=(1-x)w/[x+(1-x)w]
C_U(A|B)=xw/[1-x+xw]
C_U(B|B)=(1-x)/[1-x+xw]
P_U,ij=x_j C_U(i|j)
```

```text
(E9)
delta_balance=P_AA+P_AB-x
delta_reciprocity=P_AB-P_BA
```

## The five complete free-energy definitions

Single entropy is interpreted as the ideal one-site mixing entropy -R L. Corrected entropy is interpreted as the conditional neighbor entropy -R J visibly used in the source. This is the closest literal working interpretation of the photographed logarithms. It is not a statement that the entropy has been proved to count the correct configurations of a z=6 lattice.

The four local-composition potentials combine the same contact-energy rule with one of those two entropy choices. Mean field uses random contacts and ideal entropy. All five are symmetric under exchange of A and B. The table and formulas fully specify the equations used for every default result.

For balanced R contacts the conditional entropy can be written s_cond=s_ideal-R I with I=B-2L, the pair mutual information. For U contacts J=B-L still holds because the center marginal is x, but I=B-2L is not the corresponding mutual information of a balanced pair population. This distinction matters when interpreting the entropy correction.

An alternative pair-counting entropy, s_pair/R=-(z/2)B+(z-1)L, would make the chosen R contact closure stationary for the corresponding energy. It is a plausible alternative reading of corrected entropy, but it is not substituted into WM-1. A comparison using that alternative requires a separately named definition/version.

```text
(E10)
h_form=(z epsilon/2)(P_AB+P_BA)
s_form,S=-R L; s_form,C=-R J
g=h_form-T s_form
```

```text
(E11)
F_MF=z x(1-x)+r L
F_R-S=z q+r L
F_R-C=z q+r J_R
F_U-S=(z/2)(P_U,AB+P_U,BA)+r L
F_U-C=(z/2)(P_U,AB+P_U,BA)+r J_U
```

```text
(E12)
I_R=B_R-2L >= 0
s_cond,R=s_ideal-R I_R
s_pair/R=-(z/2)B+(z-1)L  [alternative, not WM-1]
```

## Thermodynamic consistency and reported components

The symbols h_form and s_form identify the algebraic ingredients assigned to the free-energy expression. Because the contact probabilities depend on temperature, those ingredients need not equal the thermodynamic enthalpy and entropy obtained by differentiation. Reporting them as interchangeable would conceal a central limitation of the working construction.

All phase equilibria use g. Thermodynamic entropy and enthalpy are obtained from total derivatives of that same g at fixed composition, epsilon and z. The derivative includes the temperature response of the contact closure. The report and CSVs retain both sets of components, label them distinctly and show their discrepancies. Each pair reconstructs g algebraically, but only h_th and s_th follow the stated thermodynamic derivative definition.

The R-C contact odds imply that the derivative of F with respect to q, at fixed composition and r, is z-2. Thus the default z=6 contact closure is not stationary for this particular conditional entropy. At z=2 the mismatch vanishes for R-C, but its finite positive demixing critical temperature also disappears. The default choice is retained as a literal source-motivated hypothesis; its inconsistency with a variational contact interpretation is reported rather than suppressed.

This distinction does not prevent calculation of the convex envelope of the explicit scalar free energy. It limits physical interpretation of contact energy and combinatorial entropy as a temperature-independent microscopic Hamiltonian model. All numerical claims here are conditional on the scalar functions in E11.

```text
(E13)
s_th=-(partial g/partial T)_x,epsilon,z=-R F_r
h_th=g+T s_th=epsilon(F-r F_r)
```

```text
(E14)
F=H+r J; H=h_form/epsilon
(s_th-s_form)/R=-H_r-r J_r
(h_th-h_form)/epsilon=-r H_r-r^2 J_r
```

```text
(E15)
(partial F_R-C/partial q)_x,r
 = z+r ln[q^2/((x-q)(1-x-q))]=z-2
(partial F_R-S/partial q)_x,r=z
```

## Equilibrium, stability and temperature scaling

A spinodal is a local loss of convexity of homogeneous g. A coexistence boundary is determined by a globally supporting common tangent. These are different constructions. The calculations allow multiple disconnected coexistence intervals and off-center critical points; a symmetric free energy need not have only one symmetric tie line.

Ordinary critical points require simultaneous vanishing of the second and third composition derivatives with positive fourth derivative, together with consistency with the global phase diagram. A zero of the equimolar curvature with a negative quartic term is a stability threshold, not an ordinary critical temperature. Such thresholds occur in the working single-entropy and two-fluid variants.

Inside a coexistence interval, equilibrium free energy and thermodynamic components use a lever rule between the endpoint phases. At a triple degeneracy the equilibrium phase fractions are not unique without additional constraints. The supplied tables represent the chosen tie-line decomposition; the report identifies triple events separately.

Natural-log logit coordinates expose both dilute wings. Slopes in x and logit are different quantities and are labeled separately. The primary comparison keeps epsilon fixed. Since epsilon is the only dimensional energy scale in WM-1, changing it at fixed z scales every temperature multiplicatively. Each model's own critical normalization is displayed separately where an upper ordinary critical point has been identified.

```text
(E16)
mu_A=g+(1-x)g_x; mu_B=g-x g_x
spinodal: g_xx=0
ordinary critical: g_xx=g_xxx=0, g_xxxx>0
```

```text
(E17)
g_x(a)=g_x(b)=[g(b)-g(a)]/(b-a)
g(x) >= g(a)+g_x(a)(x-a), 0<=x<=1
```

```text
(E18)
lambda=(b-xbar)/(b-a)
g_eq=lambda g(a)+(1-lambda)g(b)
h_eq=lambda h_th(a)+(1-lambda)h_th(b)
s_eq=lambda s_th(a)+(1-lambda)s_th(b)
```

```text
(E19)
u=ln[x/(1-x)]; dx/du=x(1-x)
dT/du=x(1-x)dT/dx
T=(epsilon/R)r; t_reduced=(T-T_c)/T_c
```

## Analytic checks and interpretable limits

The mean-field model gives an independent analytic coexistence and spinodal benchmark. Near its ordinary critical point the order parameter 1-2x follows the usual square-root expansion of the stated regular-solution equation. This is a property of the test equation, not an experimental critical exponent claim.

At fixed positive r and x approaching zero, reciprocal R contacts approach q/x=1. The strongly interacting and dilute limits need not commute. The two-fluid closure instead violates the bulk neighbor marginal in the wings. At very low r its dilute branch can become vastly smaller than any finite composition grid; a boundary reaching the numerical cutoff is censored, not zero solubility.

The R-S equimolar curvature roots are particularly misleading if interpreted without higher derivatives and a global hull. Both have negative quartic coefficient at z=6. Off-center ordinary critical points and triple transitions govern the global diagram. The following analytic relations independently check the computed critical classification.

```text
(E20)
F_x,MF=z(1-2x)+r ln[x/(1-x)]
F_xx,MF=-2z+r/[x(1-x)]
r_c,MF=z/2
r_spin,MF=2z x(1-x)
r_bin,MF=z(1-2x)/ln[(1-x)/x]
```

```text
(E21)
F_xx,R-S(1/2)=4r-2z exp(-1/r)
F_xx,R-C(1/2)=exp(-1/r)(4r+4-2z)
r_c,R-C=z/2-1  [ordinary for z>2]
```

```text
(E22)
v=x(1-x); K=exp(2/r)
R-S off-center critical: v=1/[2(K-1)]
r[1-exp(-2/r)]=z/(3 sqrt(3))
```

```text
(E23)
F_xx,U-S(1/2)=4r-16z w^2/(1+w)^3
F_xx,U-C(1/2)
 =16w[r(1+w)-(z-2)w]/(1+w)^3
```

## Numerical methods and reproducibility

The authoritative Python engine evaluates the five explicit functions and their derivatives using algebraic forward differentiation with truncated Taylor coefficients. It carries fourth-order composition derivatives and the first temperature derivative through the same contact formulas. Independent finite-difference, analytic mean-field and contact-identity checks test these results. Derivative coefficients satisfy a_n=f^(n)/n!, so fourth-order coefficients are multiplied by 24.

The composition grid combines a linear central region with logarithmic dilute tails and its mirror. At each temperature a lower convex hull brackets all candidate coexistence intervals. Endpoint refinement solves the two common-tangent conditions in bounded logit coordinates, avoiding the trivial a=b root. Each refined tangent is checked against the sampled full domain. A sampled support check and grid-refinement study are numerical evidence, not a formal proof over every real composition.

Spinodal roots are bracketed by sign changes of the analytic second derivative. Candidate critical points are solved from second and third derivatives and classified with the fourth derivative and the surrounding phase topology. Three-phase events solve equal free energies and slopes between the center phase and a symmetric pair. Critical candidates and central stability thresholds are kept in separate fields.

Boundary slopes are evaluated only on resolved branches; turning points, critical coalescence, triple events and censored dilute endpoints require separate treatment. Exported data retain branch identity, model version, parameters, solver status and residuals. The report figures are generated from these tables. The offline explorer recalculates the same scalar functions with an explicitly coarser hull grid, discloses that approximation and is checked against shared fixtures.

Run the reproduction script and tests from the included reproducibility folder using the recorded Python package versions. The HTML explorer requires no network connection or server. Exported configurations store parameters and WM-1 definition status; they make interactive comparisons traceable rather than turning slider positions into undocumented assumptions.

```text
(E24)
f(t+delta)=sum_(n=0)^4 a_n delta^n + O(delta^5)
a_n=f^(n)(t)/n!
(ab)_n=sum_(k=0)^n a_k b_(n-k)
```

```text
(E25)
y=a/b: y_0=a_0/b_0
y_n=[a_n-sum_(k=1)^n b_k y_(n-k)]/b_0
y=exp(a): y_0=exp(a_0)
y_n=(1/n)sum_(k=1)^n k a_k y_(n-k)
```

```text
(E26)
y=ln(a): y_0=ln(a_0); y'=a'/a
sqrt(a)=exp[ln(a)/2]
```

## Branch slopes and low-temperature diagnostics

The branch derivative below follows by differentiating both endpoint tangent conditions. It permits asymmetric coexistence pairs. F_xr is evaluated by a fourth-order centered difference in r of the analytic F_x; the step is max(10^-5,10^-4 r). The derivative is not reported at exact critical or triple degeneracy, and values from unrefined or censored intervals should not be used. The right-hand slope panel clips the view to +/-150 K; the CSV retains the full values.

```text
(E27)
sigma=[F(b,r)-F(a,r)]/(b-a)
sigma_r=[F_r(b,r)-F_r(a,r)]/(b-a)
da/dr=[sigma_r-F_xr(a,r)]/F_xx(a,r)
db/dr=[sigma_r-F_xr(b,r)]/F_xx(b,r)
dT/dx=(epsilon/R)/(dx/dr)
```

```text
(E28)
F_xr(x,r) ~ [-F_x(x,r+2h)+8F_x(x,r+h)
                 -8F_x(x,r-h)+F_x(x,r-2h)]/(12h)
h=max(1e-5,1e-4 r)
```

For U-C, the small-x expansion at fixed r and x much smaller than w explains why a finite grid eventually loses the outer coexistence endpoint. The following is an asymptotic diagnostic only, not a replacement for a resolved supporting-tangent calculation.

```text
(E29)
F_U-C ~ x[z(1+w)/2-w(1+r)+rw ln x]
ln x_bin ~ 1/r-z(1+w)/(2rw), w=exp(-1/r)
MF: r_bin ~ z/ln(1/x), x -> 0
```

The U-C dilute endpoint is double-exponentially small as r tends to zero. The report therefore does not extrapolate a grid endpoint to an exactly pure finite-temperature phase. The dimensionless scaling study changes epsilon/R to 50, 100 and 200 K, retaining every other equation and parameter.

## Results: critical points and global phase topology

The table reports the highest ordinary critical temperature supported by the derivative test, positive fourth derivative, sampled global support and independent calculations. The many printed digits in CSVs are reproducibility values; they are not experimental measurement precision.

| Model | Upper Tc (K) | Critical composition(s) | Character |
|---|---|---|---|
| MF | 300.000000 | 0.500000000 | Centered |
| R-S | 163.743082 | 0.297585430, 0.702414570 | Paired off-center |
| R-C | 200.000000 | 0.500000000 | Centered |
| U-S | 222.150935 | 0.500000000 | Centered |
| U-C | 200.058592 | 0.156606337, 0.843393663 | Paired off-center |

Renormalization is not a uniform vertical shift of the two-fluid phase diagram. With ideal entropy, R-S lowers the upper critical temperature by about 58.41 K relative to U-S and changes its topology from a centered critical point to a pair of off-center critical points. With conditional entropy, R-C and U-C have nearly equal upper critical temperatures (about 0.0586 K apart), yet R-C has a centered critical point whereas U-C has two off-center critical points and a three-phase merger. A critical-temperature comparison alone would conceal the largest structural difference.

Within the R family, changing the inserted entropy from ideal to conditional raises the upper critical temperature from 163.743 K to 200 K and removes the reentrant central stable interval found in R-S. Within U, the same entropy-label change lowers the upper critical temperature from 222.151 K to 200.059 K and introduces paired off-center criticality. These signs are properties of the specified potentials, not universal statements about entropy corrections.

## Three-phase degeneracies and stability thresholds

| Model | T (K) | x_A-poor | Middle x | x_A-rich |
|---|---|---|---|---|
| R-S | 48.089522 | 3.837806878e-06 | 0.5 | 0.9999961622 |
| R-S | 162.561816 | 0.1922112181 | 0.5 | 0.8077887819 |
| U-S | 48.013892 | 0.0009776252043 | 0.5 | 0.9990223748 |
| U-C | 165.122378 | 0.02031896357 | 0.5 | 0.9796810364 |

For R-S, two side miscibility gaps appear below 163.743 K, join at 162.562 K into one outer coexistence interval, then split again below 48.0895 K as a central homogeneous mixture becomes globally stable. U-S similarly develops a globally stable central interval below 48.0139 K. U-C side gaps join at 165.122 K; its later recovery of positive equimolar curvature is only local metastability, because the central phase remains above the global tangent.

| Model | Center threshold T (K) | F_xxxx < 0; not ordinary Tc |
|---|---|---|
| R-S | 66.131681 | -9.038561 |
| R-S | 161.534895 | -3.365506 |
| U-S | 67.878098 | -29.529518 |
| U-C | 53.571872 | -25.842303 |
| U-C | 122.770696 | -54.884618 |

At an exact three-phase degeneracy, g_eq is unique but its decomposition into phase fractions need not be. Lever-rule h and s at that temperature can depend on the chosen phase representation, and the equilibrium temperature derivative may jump. The component snapshots avoid the exact listed triple temperatures.

## Results: energy, entropy and contact balance

At 100 K, the maximum absolute discrepancies over the exported composition grid are shown below. The identities g=h_th-Ts_th and g=h_form-Ts_form both hold, but the components are not interchangeable. The equal maxima in R and U do not imply equal curves; the largest values occur at the shared equimolar contact state.

| Model | max |h_th-h_form| J/mol | max |s_th-s_form| J/mol/K | max |P_AB-P_BA| |
|---|---|---|---|
| MF | 7.04262e-19 | 0 | 0 |
| R-S | 490.417 | 4.90417 | 0 |
| R-C | 326.945 | 3.26945 | 0 |
| U-S | 490.417 | 4.90417 | 0.0517127 |
| U-C | 326.945 | 3.26945 | 0.0517127 |

MF satisfies the component derivative identities exactly apart from rounding. R preserves contact reciprocity and both bulk marginals, but retains the thermodynamic component mismatch when its closure is combined with the assigned entropies. U adds a nonzero reciprocal-contact imbalance away from equimolar composition. These are distinct issues and are displayed separately in Figures 8 and 9.

Figures 6, 7 and 14 distinguish homogeneous curves from the globally convexified equilibrium branches, including temperatures above all upper critical points and below them. Dashed equilibrium enthalpy and entropy follow the endpoint lever rule for the thermodynamically differentiated components. Censored intervals use the declared truncated-domain approximation and are flagged in the tables.

## Results: scales, slopes and dilute limits

The shared physical-energy comparison, each-model critical normalization and epsilon-scaling study answer different questions. Holding epsilon fixed compares the models under the same declared interaction energy. Scaling each by its own upper Tc tests shape and topology, which do not collapse across the five models. Multiplying epsilon within any one fixed-z model, in contrast, produces exact multiplicative physical-temperature scaling because its scalar function depends on temperature only through r=RT/epsilon.

Coexistence slopes vary strongly by branch and can reverse sign where the central stable region reappears. A single dT/dx curve without branch identity is therefore inadequate. The logit derivative suppresses the trivial endpoint-coordinate divergence and reveals different tail behaviors. Both slopes and all endpoints are in binodal.csv; spinodal.csv remains a separate local-stability dataset.

The dilute study resolves only endpoints inside [10^-10,1-10^-10] and the stated temperature range. At 112 sampled coexistence intervals at least one endpoint reaches the domain edge. There are also 24 uncensored endpoint rows whose tangent refinements fail the 2x10^-7 dimensionless derivative residual criterion. Those records are retained as diagnostics but excluded from the primary phase plots and accepted scaling subsets. Their absence from a plot is not an assertion that the phase boundary terminates there.

## Numerical validation and reproducibility benchmarks

The validation suite passes 42 of 42 checks. The independent review separately derived or recomputed the critical and triple-event values. Neither exercise confirms the physical interpretation of the open source terminology; they check the mathematics and numerical implementation of WM-1.

| Check | Maximum error | Tolerance |
|---|---|---|
| First x and r derivatives versus independent complex step | 7.7e-15 | 2e-12 |
| Contact normalization | 4.44e-16 | 5e-15 |
| Renormalized contact bulk marginals | 4.44e-16 | 5e-15 |
| Renormalized contact odds identity | 7.77e-16 | 5e-14 |
| Composition symmetry | 4.95e-15 | 1e-13 |
| Tangent endpoint stability under 2x grid refinement | 8.55e-10 | 3e-07 |
| Resolved tangent residuals in refinement cases | 1.12e-10 | 2e-07 |

The composition refinement compares 11 selected cases, including dilute endpoints, multi-gap regions and near-critical states. Refined endpoint changes are below 8.6x10^-10 in those cases. This sample does not certify every point arbitrarily close to a singularity. Across the full accepted production trace the maximum tangent residual is 1.505x10^-7; global support is checked on a finite grid. Values failing refinement remain flagged.

```text
(E30)
MF benchmark, x=0.1:
r_bin=4.8/ln(9)=2.18457414390441
r_spin=1.08
MF at x=0.5, T=300 K:
g=-481.774503770208 J/mol
h=1247.169392722986 J/mol
s=5.763146321643979 J/(mol K)
```

Supplementary slope checks cover 30 endpoints on ten smooth model/temperature cases. F_xr agrees with complex-step differentiation to 3.75x10^-12 in scaled error; halving its finite-difference step changes it by at most 3.37x10^-11. Differentiating separately recomputed coexistence endpoints gives dx/dr within 2.30x10^-6 using |difference|/max(1,|reference|). These checks exclude exact degeneracies. The full comparisons are in slope_validation.csv and slope_validation.json; shared scalar benchmarks are also supplied as validation_benchmarks.csv.

The cross-language fixture check compares 135 scalar values between Python and the browser implementation, including g, both component definitions and all four oriented probabilities. The maximum scaled discrepancy is 1.48x10^-13 against a 10^-10 tolerance. Six separate phase-topology cases check the widget hull. The browser phase endpoints intentionally remain coarser than the refined production endpoints.

All validation records and executable definitions accompany the outputs. The production CSVs retain 357 sampled temperatures per model and ten component snapshots, as documented in the data dictionary.

## Coverage of Eric's requested assets

| Request | Location |
|---|---|
| Five variants and pairwise comparisons | Figs. 1-4, 13; equation E11 |
| Linear/logit x, mirrored values, dilute wings | Figs. 1-2, 9, 11; binodal.csv and spinodal.csv |
| T, RT/epsilon and each-model reduced T | Figs. 1, 3-4 |
| Room-temperature scale and varying epsilon | E3; Fig. 5; epsilon_temperature_scaling.csv |
| Critical-temperature and phase-topology comparison | Results tables; Fig. 12; critical_and_triple_events.csv |
| Boundary values/slopes across regimes | Figs. 10-13; branch-aware binodal.csv |
| Free energy, enthalpy and entropy above/below Tc | Figs. 6-8, 14; component CSV with homogeneous/equilibrium values |
| Reusable data, separate plots, interactive tools | data/, figures/, widgets/index.html; manifest and instructions |

The numerical limits and provisional definition choices are part of this coverage, rather than missing curve segments to be filled with an invented extrapolation. The original handoff requirements R1-R13 are retained in the package for detailed traceability.

## Figure 1. Global coexistence and local stability

Filled points: globally supported coexistence endpoints. Faint crosses: spinodals. Multiple gaps are retained. Censored and unrefined endpoints excluded; absence below the cutoff is not a claim of no coexistence.

Data: binodal.csv, spinodal.csv, phase_census.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 1: Global coexistence and local stability](../figures/01_phase_diagrams_linear.png)

## Figure 2. Dilute wings on the natural-logit axis

Same data and conventions as Figure 1. The composition domain is 10^-10 to 1-10^-10; all mirror compositions are explicitly exported.

Data: binodal.csv, spinodal.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 2: Dilute wings on the natural-logit axis](../figures/02_phase_diagrams_logit.png)

## Figure 3. Dimensionless temperature comparison

Common energy calibration epsilon/R=100 K makes T=100r K. Comparing at equal r holds the contact-energy scale fixed.

Data: binodal.csv, spinodal.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 3: Dimensionless temperature comparison](../figures/03_reduced_energy_temperature.png)

## Figure 4. Comparison relative to each highest ordinary critical temperature

Tc uses the highest globally supported ordinary critical candidate. R-S and U-C have two mirrored off-center critical compositions, and other transitions; scaling does not remove topology differences.

Data: binodal.csv, critical_and_triple_events.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 4: Comparison relative to each highest ordinary critical temperature](../figures/04_each_model_critical_scaling.png)

## Figure 5. Changing the energy scale multiplies physical temperature

epsilon/R=50,100,200 K; all dimensionless parameters fixed. Marker sets show exact temperature-axis scaling. Right panel is their common dimensionless curve; this property follows from F(x,r) and is conditional on the chosen model form.

Data: epsilon_temperature_scaling.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 5: Changing the energy scale multiplies physical temperature](../figures/05_epsilon_temperature_scaling.png)

## Figure 6. Homogeneous free energy and equilibrium convex envelopes

Solid: homogeneous g. Dashed: sampled globally convexified equilibrium g. Low-temperature censored gaps use the truncated numerical domain and are flagged in CSV. All functions share zero pure-component reference.

Data: free_energy_components_and_equilibrium.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 6: Homogeneous free energy and equilibrium convex envelopes](../figures/06_free_energy_and_convex_envelopes.png)

## Figure 7. Thermodynamic components and lever-rule phase averages

h=g-Tg_T and s=-g_T include total contact response. Solid: homogeneous; dashed: lever-rule equilibrium on each gap. These quantities obey g=h-Ts by construction and may differ from the formula components.

Data: free_energy_components_and_equilibrium.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 7: Thermodynamic components and lever-rule phase averages](../figures/07_thermodynamic_components.png)

## Figure 8. The contact formulas are not generally thermodynamic h and s

Nonzero discrepancies quantify failure of cancellation between temperature-dependent contact energy and combinatorial entropy. MF cancels exactly; these discrepancies are consequences of the stated working functions, not numerical error.

Data: free_energy_components_and_equilibrium.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 8: The contact formulas are not generally thermodynamic h and s](../figures/08_formula_thermodynamic_consistency.png)

## Figure 9. Contact balance and dilute conditional behavior

R closure satisfies reciprocity and both marginals. U normalization fixes center fractions but generally violates neighbor balance and reciprocity. P_AB/x is a diagnostic ratio; for R only it equals C_B|A because reciprocity holds.

Data: free_energy_components_and_equilibrium.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 9: Contact balance and dilute conditional behavior](../figures/09_contact_balance_and_dilute_limits.png)

## Figure 10. Coexistence slopes across composition regimes

Slopes come from differentiating both common-tangent equations: s_r=DeltaF_r/Deltax, dx/dr=(s_r-F_xr)/F_xx. Values at exact critical/triple events are excluded; each smooth branch is treated separately. Right view is limited to ±150 K for readable central structure; full data are in CSV.

Data: binodal.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 10: Coexistence slopes across composition regimes](../figures/10_binodal_slopes.png)

## Figure 11. Dilute coexistence wings and the mean-field logarithmic limit

Only resolved endpoints x<0.02. Dashed MF asymptote follows the stated regular-solution model. No shared low-temperature asymptote is imposed on the other interpretations. Domain-censored intervals are documented in phase_census.csv.

Data: binodal.csv, phase_census.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 11: Dilute coexistence wings and the mean-field logarithmic limit](../figures/11_dilute_wings_and_asymptote.png)

## Figure 12. Reentrant gaps and off-center criticality

Stars denote ordinary critical candidates; diamonds mark local center thresholds or three-phase events from the event CSV. Center curvature zeros with negative fourth derivative are not reported as ordinary critical temperatures.

Data: binodal.csv, critical_and_triple_events.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 12: Reentrant gaps and off-center criticality](../figures/12_reentrance_and_offcenter_criticality.png)

## Figure 13. Pairwise comparisons isolate the chosen entropy and closure changes

R-S versus R-C and U-S versus U-C vary the entropy expression at fixed contact closure. R versus U comparisons hold the entropy label fixed. These controls apply only to the explicit equations in this package.

Data: binodal.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 13: Pairwise comparisons isolate the chosen entropy and closure changes](../figures/13_pairwise_model_comparisons.png)

## Figure 14. Components below and above all upper critical temperatures

At 40 K all five functions lie below their upper critical temperatures, with distinct possible phase topologies. At 330 K all are above them. Solid: homogeneous thermodynamic components; dashed: lever-rule equilibrium. Censored low-temperature intervals remain truncated-domain approximations, explicitly flagged in the CSV. These are total derivative h and s, not the inserted formula ingredients.

Data: free_energy_components_and_equilibrium.csv. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.

![Figure 14: Components below and above all upper critical temperatures](../figures/14_components_low_and_high_temperature.png)

## Interpretation limits and next scientific decisions

WM-1 deliberately resolves ambiguity by declared hypotheses. The most consequential decisions are the meaning of corrected entropy, the choice to interpret NRTL as the source's two-fluid closure, the coordination number, and the use of the same Boltzmann contact weights when swapping entropy formulas. Different answers produce different scientific models, not merely different plot styles.

The observed extra phase regions and derivative-component mismatches are useful diagnostics of these hypotheses. They must not be attributed to Eric's intended model until he confirms the equations. In particular, a central zero-curvature temperature is not enough to identify a critical point, and a dilute branch that leaves the grid is not evidence of exactly pure phases.

A next model revision should state whether corrected entropy means the conditional expression used here or a coordination-adjusted pair-counting entropy; whether the intended NRTL comparator is the published excess-Gibbs model; and whether its energy parameters are per contact or aggregate interaction energies. The present package supplies equations, data and tools for that review without hiding its assumptions.

No source was used to infer experimental validity at arbitrarily low temperature. Positive-temperature asymptotic diagnostics are mathematical limits of the chosen functions. The package neither establishes material-specific freezing behavior nor adds new low-temperature physics.

## References and provenance

[S1] Eric B. Sirota / supplied local-composition model document, photographed pages 1-16, displayed date 12/7/26. Page 1: contact constraints and availability factors; pages 2-3: conditional entropy, energy counting and surface interpretation; pages 4-8: two-fluid critique and counting; pages 9-12: contact comparisons; pages 13-16: Boltzmann weights, local free energy and availability correction. Six original JPEG files are included in sources and mapped in SOURCE_MODEL.md.

[S2] Eric B. Sirota to Jaideep Katuri, email subject Things to plot/compute, displayed 3 October 2026, 3:58 PM. Three supplied photographs: IMG_6414.jpeg, IMG_6415.jpeg and IMG_6416.jpeg. This is the source of the five comparison labels and plot/data requirements.

[D1] WM-1 working definitions and independent mathematical derivations in this package, authorized by Jaideep in the present chat on 7 December 2026. These definitions are interpretations, not another primary research source.

The referenced earlier ChatGPT conversation did not expose its assistant derivations through the available retrieval interface. No inaccessible numerical claim from that chat is used as evidence. Original source photographs are preserved with hashes; the source-only handoff contains the recovery record. Published papers mentioned inside S1 are not cited here as independently consulted references.

## Conclusions for review

Under WM-1, renormalization and entropy choice can change the topology of phase separation as well as numerical boundary locations. Similar upper critical temperatures do not imply similar coexistence curves. Global convexification, higher-derivative critical classification and explicit tail limits are necessary to interpret the comparison.

The formula-level energy/entropy decomposition and the thermodynamic derivative decomposition answer different questions in four of the five working variants. Keeping both makes the construction auditable and highlights where a revised entropy or contact-stationarity rule would change the physics. Eric can inspect those alternatives against a concrete, reproducible first package rather than an implicit model definition.
