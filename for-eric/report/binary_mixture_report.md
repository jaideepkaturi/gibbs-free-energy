# Contact statistics, entropy and phase equilibria in symmetric binary mixtures

Jaideep Katuri — 8 December 2026

## Abstract

Five symmetric binary-mixture free energies are compared by varying the local-contact rule and entropy expression at fixed interaction energy. Reciprocal contacts and independently normalized local fractions are combined with either ideal single-site or conditional-neighbor entropy, alongside a mean-field reference. Global convexification gives coexistence boundaries, while free-energy derivatives determine spinodals and critical points. Contact renormalization changes the upper critical temperature from 222.151 to 163.743 K for the single-site models and produces off-center criticality. The conditional-entropy models instead have nearly equal upper critical temperatures near 200 K but different phase topology. Three-phase events, reentrance and dilute wings show why a single critical temperature does not characterize the comparison. Temperature-dependent contacts also distinguish the energy and entropy terms inserted into the potential from the thermodynamic quantities obtained by differentiation. Each result is developed together with its figure and governing equations; numerical data and an interactive parameter explorer accompany the paper.

## Introduction and conventions

Local-composition descriptions replace random mixing by temperature-dependent contact populations. The model construction considered here [1] permits two questions to be separated: how enforcing reciprocal contacts changes the mixture, and how the entropy assigned to those contacts changes its phase equilibria. We first establish the contact populations, then construct and compare the resulting free energies figure by figure.

The species have equal size in an incompressible, pressure-independent mixing model. Quantities g and h are per mole of sites; s is per mole of sites per kelvin. Pure-component mixing references are zero. The A mole fraction is x, and the first index of a contact probability denotes the neighbor, the second the central species. All logarithms are natural; 0 ln 0 is interpreted by continuity.

$$
x_A=x,\quad x_B=y=1-x,\qquad P_{ij}=x_j C_{i\mid j}
$$

$$
r=\frac{RT}{\epsilon},\quad b=\frac{1}{r},\quad w=e^{-1/r},\quad F=\frac{g}{\epsilon}
$$

$$
L=x\ln x+y\ln y,\quad B=\sum_{ij}P_{ij}\ln P_{ij},\quad J=\sum_{ij}P_{ij}\ln C_{i\mid j}=B-L
$$

Here A and B are the two chemical species; x and y are their bulk mole fractions. Indices i and j each range over A and B. C_i|j is the probability that a neighbor is species i given a central species j; P_ij is the corresponding oriented joint contact weight. Thus P_AB means an A neighbor of a B center. T is absolute temperature (K), R = 8.31446261815324 J mol⁻¹ K⁻¹ is the gas constant, and ε is the unlike-contact energy (J mol⁻¹ of contacts). The quantities r, b and w are dimensionless reduced temperature, inverse reduced temperature and Boltzmann weight. F is reduced molar mixing Gibbs energy. L, B and J are dimensionless logarithmic sums, not entropies until multiplied by −R; the italic B in this sum is distinct from species B. Every double sum contains the four ordered pairs AA, AB, BA and BB.

The unlike-contact energy ε is positive and temperature independent, with zero like-contact energies. It is specified per mole of contacts. A coordination of z and the factor z/2 convert oriented contact weights into energy per mole of sites. Unless varied explicitly, all models use the same calibration:

$$
z=6,\quad \frac{\epsilon}{R}=100\ {\rm K},\quad \epsilon=831.446261815324\ {\rm J\ mol^{-1}}
$$

$$
\Omega=z\epsilon,\qquad T_{c,{\rm MF}}=\frac{z\epsilon}{2R}=300\ {\rm K}
$$

The coordination number z counts neighbors per site and is dimensionless. Each unoriented bond is shared by two sites, giving z/2 bonds per site. Ω = zε is the mean-field interaction parameter in J mol⁻¹ of sites; T_c,MF is the mean-field upper critical temperature. The prefix R in a model name means reciprocal and is distinct from the gas constant R in dimensional formulas.

Figure 1 compares reciprocal contacts (R) with independently normalized local fractions (U). They coincide at equimolar composition but differ in the wings. U is the explicitly defined two-fluid construction, distinct from the conventional NRTL excess-Gibbs parameterization. These populations become thermodynamic models once an entropy functional is specified.

## Model labels and reading the figures

| Label | Color | Contact population | Inserted entropy |

| --- | --- | --- | --- |

| MF | Charcoal | Random: P_ij = x_i x_j | Ideal site: −RL |

| R-S | Orange | Reciprocal: P_AB = P_BA = q | Ideal site: −RL |

| R-C | Teal | Reciprocal: P_AB = P_BA = q | Conditional neighbor: −RJ_R |

| U-S | Purple | Independent column normalization | Ideal site: −RL |

| U-C | Green | Independent column normalization | Conditional neighbor: −RJ_U |

R means reciprocal contacts and U means independently normalized contacts. S means ideal single-site entropy and C means one conditional-neighbor entropy per site, without an extra factor z. These labels specify the equations actually compared, including the U construction; they do not assume a conventional NRTL parameterization.

A binodal endpoint is a composition of a globally coexisting phase, obtained from a supporting common tangent. A spinodal is a composition with zero local free-energy curvature. An ordinary critical point is a globally stable merger of coexistence endpoints satisfying the second-, third- and fourth-derivative criteria. A three-phase event has three compositions on the same supporting tangent. A local center threshold is a change of curvature at x = 1/2 and need not be a critical point.

Across the figures, color identifies the model. On phase diagrams, solid curves join refined binodal endpoints and faint dotted curves show spinodals where included. Open stars mark ordinary critical points. Curves are separated at transition events. In energy/component figures, solid lines are homogeneous functions and dashed lines their resolved equilibrium phase averages; dotted segments flag cutoff-limited approximations. Figure 1 instead uses line style for temperature; Figure 7 uses line style for energy scale; Figure 12 uses distinct event symbols. Each caption states its own convention and explains every panel. Panel letters follow reading order, left to right and then top to bottom.

All fractions, probabilities, reduced quantities and logarithmic axes are dimensionless. T is in kelvin; g and h are in J per mole of sites, and s is in J per mole of sites per kelvin. Default parameters are z = 6 and ε/R = 100 K. Plotted points are calculations, not measurements; no error-bar interpretation is intended.

The notation preserves several conventional context-dependent symbols. The gas constant R is distinct from the model prefix R. Species B is distinct from the pair logarithmic sum B. The endpoint b in common-tangent equations is distinct from inverse reduced temperature b = 1/r in contact-response equations. A in the lever rule is a generic property, distinct from species A. The logit u is distinct from unlike-neighbor fractions u_A and u_B. Appendix A identifies its local Taylor-series and grid indices separately.

## Notation and model key

All energies and entropies are mixing contributions relative to the zero pure-component reference. The symbol definitions below apply throughout the manuscript; additional numerical auxiliaries are defined beside their equations. A mole refers to sites unless contacts are explicitly specified.

| Symbol | Definition and units |

| --- | --- |

| x, y; x̄ | A fraction x; B fraction y = 1 − x; overall A fraction x̄. All dimensionless. |

| i, j; x_i | Species indices A or B, with i the neighbor and j the center. x_i is the corresponding bulk fraction. |

| C_i\|j; P_ij | Conditional neighbor probability; oriented joint weight x_j C_i\|j. Both dimensionless. |

| q; K, D, d_0 | Reciprocal unlike weight; algebraic auxiliaries for that closure. All dimensionless; defined beside Eqs. (3) and (25). |

| T; R | Absolute temperature (K); gas constant 8.31446261815324 J mol⁻¹ K⁻¹. |

| ε; z; Ω | Unlike-contact energy (J mol⁻¹ contacts); neighbors per site; mean-field energy zε (J mol⁻¹ sites). |

| r; b; w | RT/ε; its inverse 1/r; exp(−1/r). All dimensionless. |

| g, h; s; F | Mixing Gibbs energy and thermodynamic enthalpy (J mol⁻¹ sites); thermodynamic entropy (J mol⁻¹ sites K⁻¹); reduced energy g/ε. |

| h_form, s_form; H | Inserted energy and entropy, with the same units as h and s; H = h_form/ε. |

| L; B; J; J_R, J_U | Ideal-site, pair and conditional logarithmic sums; J evaluated for R or U contacts. Dimensionless, defined in Eq. (1). |

| Calligraphic J | Generic logarithmic entropy term L, J_R or J_U, chosen according to the potential. |

| F_x, F_r, F_xr, F_xx | Partial derivatives at fixed other independent variables after applying the contact closure. Repeated subscripts mean repeated derivatives. |

| a, b; λ; A_eq | Left/right coexistence compositions; fraction in phase a; equilibrium average of a generic molar property A. |

| μ_A, μ_B; σ, σ_r | Mixing chemical potentials (J mol⁻¹); dimensionless common-tangent slope of F and its derivative along the binodal. |

| x_c, T_c, r_c; t | Ordinary critical composition and temperatures; t = (T − T_c)/T_c using each model’s highest ordinary T_c. |

| u; c; v_c | Natural-logit composition ln[x/(1 − x)]; positive energy multiplier; critical product x_c(1 − x_c). |

| sp, bin, eq; MF, R, U, S, C | Spinodal, binodal, equilibrium subscripts; model and entropy labels defined in the model table. |

## 1. Reciprocal and independently normalized contacts

The reciprocal construction (R) uses one unlike-contact variable q. The odds relation fixes its temperature dependence, while its two composition marginals remain equal to the bulk fractions:

$$
P_{AA}=x-q,\quad P_{AB}=P_{BA}=q,\quad P_{BB}=y-q
$$

$$
\frac{q^2}{(x-q)(y-q)}=e^{-2/r},\qquad 0\leq q\leq\min(x,y)
$$

$$
K=e^{2/r},\quad D=\sqrt{1+4(K-1)xy},\qquad q=\frac{2xy}{1+D}
$$

The dimensionless q is each of the two reciprocal unlike-contact weights, not their sum: q = P_AB = P_BA. K and D are dimensionless algebraic auxiliaries defined on the last line. The permitted interval for q makes every contact weight nonnegative. At a pure endpoint the formulas are understood by continuity. Superscript R or the model prefix R identifies this reciprocal construction.

The independently normalized construction (U) instead applies the Boltzmann weight within each central-species population:

$$
C^U_{A\mid A}=\frac{x}{x+yw},\qquad C^U_{B\mid A}=\frac{yw}{x+yw}
$$

$$
C^U_{A\mid B}=\frac{xw}{y+xw},\qquad C^U_{B\mid B}=\frac{y}{y+xw},\qquad P^U_{ij}=x_j C^U_{i\mid j}
$$

Superscript U labels independently normalized contacts. Each column is normalized separately for its central species: its denominator is x + yw for an A center and y + xw for a B center. The same x, y and w enter both columns. These probabilities define U-S and U-C; choosing S or C does not change the contact probabilities.

The three contact tests are column normalization, bulk neighbor balance and pair reciprocity:

$$
\sum_i C_{i\mid j}=1,\qquad \sum_j x_j C_{i\mid j}=x_i,\qquad P_{ij}=P_{ji}
$$

The first sum is over neighbor species i at fixed center j. The second sums over centers j and tests whether the neighbor population equals the bulk fraction x_i. The third requires equal probabilities of the two orientations of a bond. R satisfies all three tests. U satisfies column normalization, but generally fails the bulk-neighbor and reciprocity tests away from x = 1/2.

![Contact balance and dilute conditional behavior](../figures/01_contact_balance_and_dilute_limits.png)

Figure 1. Contact statistics at 40, 100 and 250 K. Panels (a)–(c) use x, the A mole fraction; panel (d) uses u = ln[x/(1 − x)] for x ≤ 1/2. All ordinates are dimensionless. (a) P_AB is the oriented probability of an A neighbor of a B center. (b) P_AB − P_BA tests reciprocity. (c) Σ_j P_Aj − x tests whether the neighbor A fraction equals its bulk value. Zero is the passing value in (b) and (c). (d) P_AB/x is a diagnostic ratio; it equals C_B|A only when contacts are reciprocal. Teal denotes R, green U; R-C and U-C are representative labels because S and C share the same contacts within each rule. Solid, dashed and dotted lines mean 40, 100 and 250 K, respectively; they do not denote phase averaging in this figure. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: 2,251 composition nodes include coexistence endpoints; component midpoint discrepancies are below 2 × 10⁻⁵ in the dimensionless scale defined in the methods. The logit ratio panel is also checked at logit midpoints; the finite left limit is u ≈ −23.03.

## 2. Entropy choice and the resulting free-energy curves

S denotes ideal single-site entropy and C denotes one conditional-neighbor entropy per site. The latter carries no additional coordination multiplier or extra ideal term. With the contact energy counted once per bond, the definitions are:

$$
h_{\rm form}=\frac{z\epsilon}{2}(P_{AB}+P_{BA}),\qquad g=h_{\rm form}-Ts_{\rm form}
$$

$$
s_S=-RL,\qquad s_C=-RJ
$$

h_form and s_form denote the energy and entropy terms inserted into g, in J mol⁻¹ of sites and J mol⁻¹ of sites K⁻¹, respectively. The subscript form distinguishes these ingredients from thermodynamic derivatives. S selects s_form = s_S = −RL; C selects s_form = s_C = −RJ, one conditional-neighbor entropy per site. P_AB + P_BA counts the total unlike fraction of oriented contacts; z/2 removes double counting.

Combining each contact rule with each entropy gives four local-composition potentials; random contacts supply the mean-field (MF) reference:

$$
F_{\rm MF}=zxy+rL
$$

$$
F_{\rm R-S}=zq+rL,\qquad F_{\rm R-C}=zq+rJ_R
$$

$$
F_{\rm U-S}=\frac{z}{2}(P^U_{AB}+P^U_{BA})+rL
$$

$$
F_{\rm U-C}=\frac{z}{2}(P^U_{AB}+P^U_{BA})+rJ_U
$$

Each F is g/ε for the model named by its subscript. MF uses random contacts P_ij = x_i x_j, for which J = L. In R-S and R-C, q is the reciprocal solution in Eq. (3). In U-S and U-C, P with superscript U is the explicitly normalized contact construction in Eq. (4). J_R and J_U mean the logarithmic sum J evaluated with the R and U contact populations. All five functions use the same ε, z and pure-component zero references.

![Homogeneous free energy and equilibrium convex envelopes](../figures/02_free_energy_and_convex_envelopes.png)

Figure 2. Molar mixing Gibbs energy g (J mol⁻¹ of sites) versus A fraction x. Panels (a)–(f) are 40, 100, 160, 200, 250 and 330 K in reading order. Solid curves are homogeneous g; same-color dashed curves are the resolved lower convex envelope g_eq, with straight segments representing coexistence. Coincident curves indicate equality of homogeneous and equilibrium values. Pure-component references are zero. Dotted segments are cutoff-limited envelope approximations on the truncated composition domain, not fully resolved coexistence. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: 2,251 composition nodes include coexistence endpoints; component midpoint discrepancies are below 2 × 10⁻⁵ in the dimensionless scale defined in the methods. Slope changes where phase averaging begins are physical; insertion of endpoint nodes prevents interpolation across these corners.

For reciprocal contacts, the conditional entropy is the ideal entropy minus R times the pair mutual information, B − 2L. The identity J = B − L remains valid for U, but its neighbor marginal is generally different from the bulk composition. Figure 2 shows how these choices change the shape of g, including the number of convex-envelope segments. The endpoints of those segments define the phase boundaries examined next.

## 3. Coexistence boundaries and local stability

At a fixed temperature, two compositions a and b coexist when their tangent is common and supports the entire free-energy curve:

$$
g_x(a)=g_x(b)=\frac{g(b)-g(a)}{b-a}
$$

$$
g(x)\geq g(a)+g_x(a)(x-a),\qquad 0\leq x\leq1
$$

Here a and b denote the A mole fractions of the left and right coexisting phases, 0 ≤ a < b ≤ 1, at the same T, ε and z. This endpoint b is distinct from the inverse reduced temperature b = 1/r used in contact formulas. g_x means ∂g/∂x at fixed T, ε and z. The second line is the global support test: the common tangent must lie nowhere above g. A coexistence interval, also called a gap, is [a,b]; a symmetric potential can have several such intervals.

This construction is equivalent to equality of the component mixing chemical potentials:

$$
\mu_A=g+(1-x)g_x,\qquad\mu_B=g-xg_x
$$

μ_A and μ_B are mixing contributions to the partial molar chemical potentials of species A and B, in J mol⁻¹, relative to the pure-component reference. The derivative g_x is at fixed T, ε and z. Equal tangent slopes and intercepts make both chemical potentials equal between the phases.

![Global coexistence and local stability](../figures/03_phase_diagrams_linear.png)

Figure 3. Phase boundaries in absolute temperature T (K) versus A mole fraction x. Solid colored curves join adaptively sampled, refined common-tangent endpoints (binodal compositions), not experimental observations. Only endpoints resolved within 10⁻¹⁰ ≤ x ≤ 1 − 10⁻¹⁰ are shown; a missing tail does not establish complete miscibility. Curves are separated at transition events; open stars mark ordinary critical points where included. Faint same-color dotted curves are spinodals, where g_xx = 0. They diagnose local stability and need not coincide with equilibrium coexistence. More than one interval can coexist at one temperature. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

The binodal is a global equilibrium construction; the spinodal is a local curvature condition. Ordinary criticality also requires a positive fourth derivative and a globally stable branch:

$$
g_{xx}=0\quad {\rm (spinodal)}
$$

$$
g_{xx}=g_{xxx}=0,\quad g_{xxxx}>0\quad {\rm (ordinary\ critical)}
$$

g_xx, g_xxx and g_xxxx are the second, third and fourth composition derivatives at fixed T, ε and z. Since x is dimensionless, each has units J mol⁻¹. Positive g_xx gives local stability to composition fluctuations; negative g_xx gives local instability. A spinodal is a curvature zero. An ordinary critical point is where two coexisting phases merge and the stated derivative conditions also lie on a globally stable branch; curvature zeros alone are insufficient.

Figure 3 places MF highest at 300 K. The other upper critical temperatures range from 163.743 to 222.151 K. A centered curvature zero alone does not establish a critical point: R-S and U-C terminate at mirrored off-center critical compositions. The broad composition axis gives the overall comparison, but compresses dilute wings and narrow central intervals.

## 4. Resolving the dilute wings

To resolve small concentrations without changing the underlying calculation, Figure 4 uses the natural-logit coordinate:

$$
u=\ln\frac{x}{1-x},\qquad x=\frac{1}{1+e^{-u}},\qquad x\leftrightarrow1-x\ \Longleftrightarrow\ u\leftrightarrow-u
$$

u is the dimensionless natural-logit coordinate of the A fraction x. The point u = 0 is x = 1/2; negative and positive u describe A-poor and A-rich compositions. The pure limits x → 0 and x → 1 correspond to u → −∞ and u → +∞. The arrow denotes exchange of species, not a new physical transformation.

![Dilute wings on the natural-logit axis](../figures/04_phase_diagrams_logit.png)

Figure 4. Absolute temperature T (K) versus the dimensionless logit u = ln[x/(1 − x)]. Negative u is A-poor, u = 0 equimolar and positive u A-rich; reflection about zero exchanges the species. Solid colored curves join adaptively sampled, refined common-tangent endpoints (binodal compositions), not experimental observations. Only endpoints resolved within 10⁻¹⁰ ≤ x ≤ 1 − 10⁻¹⁰ are shown; a missing tail does not establish complete miscibility. Curves are separated at transition events; open stars mark ordinary critical points where included. Faint same-color dotted curves are spinodals (g_xx = 0). Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

This representation separates dilute branches that appear close to the pure-component axes in Figure 3. It also makes clear that the contact and entropy choices alter the wings as well as the upper critical region. The calculation retains every detected interval; no single symmetric outer pair is imposed when the lower envelope contains multiple gaps.

The plotted phase endpoints pass tangent refinement and lie inside the composition cutoff. Unresolved tails remain flagged in the data rather than being assigned to exactly pure compositions. Their limiting behavior is examined analytically with Figure 11. Before interpreting the model differences further, the next figures separate the choice of temperature scale from the phase-boundary shape.

## 5. Comparison at a common contact-energy scale

All five potentials are written as ε times a dimensionless function F of composition, r = RT/ε and coordination. Figure 5 therefore compares the models at equal contact energy by using r on the temperature axis. With the present calibration, one unit of r corresponds to 100 K.

![Dimensionless temperature comparison](../figures/05_reduced_energy_temperature.png)

Figure 5. Dimensionless reduced temperature r = RT/ε versus A fraction x. One unit of r corresponds to 100 K for this calibration. Solid colored curves join adaptively sampled, refined common-tangent endpoints (binodal compositions), not experimental observations. Only endpoints resolved within 10⁻¹⁰ ≤ x ≤ 1 − 10⁻¹⁰ are shown; a missing tail does not establish complete miscibility. Curves are separated at transition events; open stars mark ordinary critical points where included. Faint same-color dotted curves are spinodals (g_xx = 0). This single rescaling applies to every model; it is not normalization by a separate critical temperature for each. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

The MF reference provides an analytic check on this scale. Differentiation of its explicit potential gives the curvature, spinodal and symmetric coexistence relation:

$$
F_{x,{\rm MF}}=z(1-2x)+r\ln\frac{x}{1-x},\qquad F_{xx,{\rm MF}}=-2z+\frac{r}{xy}
$$

$$
r_{c,{\rm MF}}=\frac{z}{2},\qquad r_{{\rm sp},{\rm MF}}=2zxy
$$

$$
r_{{\rm bin},{\rm MF}}=\frac{z(1-2x)}{\ln[(1-x)/x]}\quad (0<x<1/2)
$$

The suffix MF identifies the mean-field potential; sp and bin identify spinodal and binodal reduced temperatures at the specified composition. F_x and F_xx are dimensionless composition derivatives at fixed r and z. r_c,MF is the reduced critical temperature. The binodal expression covers the A-poor branch; the A-rich branch follows by x → 1 − x. At x = 1/2 its limiting value is z/2.

The equimolar limit gives r_c = z/2 = 3, while at x = 0.1 the binodal is r = 2.18457414390441 and the spinodal is r = 1.08. The local-composition models depart from these curves because their contact populations depend on temperature. A second normalization, by each model’s own critical temperature, isolates the remaining differences in shape.

## 6. Scaling by each model’s upper critical temperature

Figure 6 assigns each model its own highest globally stable ordinary critical temperature and plots the distance from that reference:

$$
t=\frac{T-T_c}{T_c}=\frac{r-r_c}{r_c}
$$

T_c is each model’s highest globally supported ordinary critical temperature, r_c = RT_c/ε is its dimensionless value, and t is the fractional distance from that model-specific reference. Thus t = 0 locates the upper critical temperature and t < 0 lies below it. This t is distinct from absolute temperature T and reduced energy temperature r.

![Comparison relative to each highest ordinary critical temperature](../figures/06_each_model_critical_scaling.png)

Figure 6. Fractional temperature t = (T − T_c)/T_c versus A fraction x; both axes are dimensionless. Each model uses its own highest globally supported ordinary T_c, listed in the legend and table. t = 0 is that upper critical temperature. Solid curves join resolved binodal endpoints; open stars mark ordinary critical points; no spinodal overlay is shown. R-S and U-C have two mirrored off-center critical compositions. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

| Model | Upper T_c (K) | Critical composition(s) |

| --- | --- | --- |

| MF | 300.000000 | 0.500000 |

| R-S | 163.743082 | 0.297585, 0.702415 |

| R-C | 200.000000 | 0.500000 |

| U-S | 222.150935 | 0.500000 |

| U-C | 200.058592 | 0.156606, 0.843394 |

This normalization removes the temperature shift but leaves the critical compositions and phase topology intact. R-C and U-C differ in upper T_c by only 0.0586 K, yet one is centered and the other has an off-center pair. Thus agreement in T_c does not imply agreement in the coexistence diagram.

## 7. Changing the unlike-contact energy

The common reduced-temperature form also gives an exact scaling result. At fixed coordination, model definition and composition, multiplying ε by a positive factor multiplies every transition temperature by that factor:

$$
T=\frac{\epsilon}{R}r,\qquad T(c\epsilon)=cT(\epsilon),\qquad t=\frac{T-T_c}{T_c}
$$

c is a positive dimensionless multiplier of ε. T(cε) and T(ε) refer to the same reduced-temperature state or transition at fixed model, z and composition, with scaled and original contact energies. For Figure 7 the reference ε/R is 100 K and c is 1/2, 1 or 2. The final expression defines the model-specific fractional temperature t, using the same T_c convention as Figure 6.

![Changing the energy scale multiplies physical temperature](../figures/07_epsilon_temperature_scaling.png)

Figure 7. Energy scaling at z = 6. The ordinate is a, the lower-composition endpoint of every coexistence interval, and can exceed 1/2 for a gap entirely on the A-rich side. (a) a versus T (K) for ε/R = 50, 100 and 200 K; dotted, solid and dashed curves mean c = 1/2, 1 and 2 relative to ε/R = 100 K. (b) a versus r = RT/ε (dimensionless); all three energy scales coincide exactly and are drawn once. Only refined, uncensored endpoints are shown; open stars mark ordinary critical points. Curves are not joined across three-phase branch mergers. Apparent detached upper branches represent A-rich coexistence intervals, not omitted intermediate data. Dilute tails stop at the numerical composition cutoff. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

The energy scan in Figure 7 changes an overall scale, whereas switching between models in Figures 3–6 changes the function F itself. Consequently, adjusting a single interaction energy cannot remove differences in critical composition, reentrance or the relative locations of distinct transition events.

This relation assumes temperature-independent ε and z and no additional energy scale. Within those assumptions it applies to coexistence, spinodals and three-phase temperatures alike. We now turn from boundary locations to the enthalpy and entropy associated with the same potentials.

## 8. Thermodynamic enthalpy and entropy

The thermodynamic components must be obtained from the full temperature derivative of g at fixed x, ε and z, including the response of the contact probabilities:

$$
s=-\left(\frac{\partial g}{\partial T}\right)_{x,\epsilon,z}=-RF_r
$$

$$
h=g+Ts=\epsilon(F-rF_r),\qquad g=h-Ts
$$

Unsubscripted s and h always mean thermodynamic mixing entropy and enthalpy in this report. F_r = (∂F/∂r) at fixed x and z includes every implicit dependence of the contact probabilities on r. ε is held constant in the temperature derivative. The units are J mol⁻¹ K⁻¹ for s and J mol⁻¹ for h and g, all per mole of sites.

Within a two-phase interval, the components of the equilibrium state follow the endpoint lever rule:

$$
\lambda=\frac{b-\bar{x}}{b-a},\qquad A_{\rm eq}(\bar{x})=\lambda A(a)+(1-\lambda)A(b)
$$

$$
A\in\{g,h,s\}
$$

The bar in x̄ denotes the overall A fraction of a sample within the coexistence interval [a,b]. λ is the mole fraction of that sample in the phase of composition a; 1 − λ is the fraction in the phase of composition b. Here A is a placeholder for any one of g, h or s, not the chemical species A. The subscript eq denotes the equilibrium phase average. Outside coexistence intervals the equilibrium value equals the homogeneous value.

![Thermodynamic components and lever-rule phase averages](../figures/08_thermodynamic_components.png)

Figure 8. Thermodynamic components versus A fraction x. Panels (a)–(c) are at 100 K and (d)–(f) at 250 K. Columns show g and h in J mol⁻¹ of sites and s in J mol⁻¹ of sites K⁻¹, respectively. Solid lines give homogeneous values; dashed lines give equilibrium endpoint lever-rule averages, with the horizontal coordinate then interpreted as overall composition x̄. h = g − Tg_T and s = −g_T include the contact response at fixed composition. Both homogeneous and equilibrium quantities obey g = h − Ts. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: 2,251 composition nodes include coexistence endpoints; component midpoint discrepancies are below 2 × 10⁻⁵ in the dimensionless scale defined in the methods. Slope changes where phase averaging begins are physical; insertion of endpoint nodes prevents interpolation across these corners.

At 250 K only MF remains below its upper critical temperature. At 100 K the local-composition models also develop equilibrium segments. Figure 8 therefore compares both the homogeneous functions and their phase-separated averages using one thermodynamic convention. At exact three-phase degeneracy, g is unique but phase fractions and h/s need not be; the displayed snapshots avoid those event temperatures.

The thermodynamic components are not automatically equal to the two terms used to construct the potential. Figure 9 evaluates that distinction directly.

## 9. Contact terms and thermodynamic derivatives

Write the potential as a contact-energy term H plus r times a logarithmic entropy function, denoted by calligraphic J. Here H is the inserted energy divided by ε, and the logarithmic function is L, J_R or J_U. The component difference is fixed by the contact response:

$$
F=H+r\mathcal{J},\quad H=\frac{h_{\rm form}}{\epsilon},\quad s_{\rm form}=-R\mathcal{J}
$$

$$
\frac{s-s_{\rm form}}{R}=-H_r-r\mathcal{J}_r,\qquad h-h_{\rm form}=T(s-s_{\rm form})
$$

H is dimensionless inserted energy h_form/ε. Calligraphic J is a generic dimensionless entropy function: L for MF, R-S and U-S; J_R for R-C; J_U for U-C. Subscript r denotes differentiation at fixed x and z after applying the contact closure. The two differences compare thermodynamic quantities to inserted terms, not equilibrium to homogeneous states. Their units are restored by R or T as shown.

![Contact components and thermodynamic derivatives](../figures/09_formula_thermodynamic_consistency.png)

Figure 9. Thermodynamic-minus-inserted components versus A fraction x. Columns are 40, 100 and 250 K. Panels (a)–(c) show h − h_form (J mol⁻¹ of sites); (d)–(f) show s − s_form (J mol⁻¹ of sites K⁻¹). h and s are total-temperature-derivative quantities, while form denotes the terms inserted into the specified free energy. All curves are homogeneous; no phase averaging is shown. The differences satisfy h − h_form = T(s − s_form). MF is zero. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: 2,251 composition nodes include coexistence endpoints; component midpoint discrepancies are below 2 × 10⁻⁵ in the dimensionless scale defined in the methods.

The relation between the two rows is exact: the enthalpy difference equals T times the entropy difference. This distinguishes the thermodynamic derivatives of the specified potential from a direct interpretation of its contact and entropy ingredients.

For reciprocal contacts the reason can also be seen by differentiating the potential with respect to its internal variable q and then applying the odds relation:

$$
\left(\frac{\partial F_{\rm R-C}}{\partial q}\right)_{x,r}=z+r\ln\frac{q^2}{(x-q)(y-q)}=z-2
$$

$$
\left(\frac{\partial F_{\rm R-S}}{\partial q}\right)_{x,r}=z
$$

The partial derivative with respect to q treats q as an independent internal contact coordinate at fixed x and r, then evaluates it at the prescribed reciprocal closure. The numerical value z − 2 on the first line uses the contact odds relation. A zero would express stationarity of that same potential with respect to q. At z = 6 the derivatives are 4 and 6, respectively, so the contact-response terms cannot be dropped.

Thus the R-C contact closure is stationary for this particular functional at z = 2, whereas the comparison uses z = 6. The internal response consequently contributes to h and s and cannot be discarded by a stationarity argument. The same full-derivative convention is used in every component figure and data column.

## 10. Slopes of the coexistence branches

The phase-boundary slope contains information beyond T_c. Differentiating both common-tangent endpoint equations with respect to r gives:

$$
\sigma=\frac{F(b,r)-F(a,r)}{b-a},\qquad\sigma_r=\frac{F_r(b,r)-F_r(a,r)}{b-a}
$$

$$
\frac{da}{dr}=\frac{\sigma_r-F_{xr}(a,r)}{F_{xx}(a,r)},\qquad\frac{db}{dr}=\frac{\sigma_r-F_{xr}(b,r)}{F_{xx}(b,r)}
$$

$$
\frac{dT}{dx}=\frac{\epsilon/R}{dx/dr},\qquad u=\ln\frac{x}{1-x},\qquad\frac{dT}{du}=x(1-x)\frac{dT}{dx}
$$

a(r) and b(r) are the left and right compositions of one smooth coexistence interval. σ is the dimensionless common-tangent slope of F versus x. σ_r denotes its total derivative along that coexistence branch; the endpoint-motion terms cancel, leaving the displayed secant of F_r. F_xr is ∂²F/(∂x∂r) and F_xx is ∂²F/∂x², with the other independent variables held fixed. In the last line x means either endpoint a or b. Both dT/dx and dT/du have units K because x and u are dimensionless.

![Coexistence slopes across composition regimes](../figures/10_binodal_slopes.png)

Figure 10. Local slopes along smooth coexistence branches, using resolved endpoints with x < 1/2. (a) dT/dx (K) versus x on a symmetric-logarithmic vertical axis: the interval −100 to +100 K is linear and the larger magnitudes are logarithmic. (b) dT/du (K) versus dimensionless u = ln[x/(1 − x)], with a linear vertical range −150 to +150 K; the full values remain in the CSV. Lines join derivatives at adaptively sampled endpoints. Mixed derivatives use complex-step evaluation, independently checked against high-precision scalar derivatives. Exact critical and three-phase events are excluded. Positive and negative values give increasing and decreasing temperature as that endpoint composition increases. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

The endpoint-motion terms cancel in the derivative of the secant slope because both endpoints have the same tangent. This yields the expressions above for each branch independently, including asymmetric gaps in a symmetric potential. The factor x(1 − x) converts the composition slope into the logit slope and removes a coordinate amplification in the dilute wings.

The mixed derivative is evaluated by the complex-step rule in Appendix A and checked independently against a fourth-order stencil and high-precision scalar differentiation. Near critical coalescence the curvature in the denominator vanishes, so smooth-branch formulas are not evaluated at the event itself. The next figure connects the resolved dilute slopes to analytic limiting behavior.

## 11. Dilute asymptotes and the accessible composition range

The MF coexistence relation gives a logarithmic dilute limit. Expansion of the explicitly defined U-C potential produces a much more rapidly decreasing outer composition:

$$
r_{{\rm bin},{\rm MF}}\sim\frac{z}{\ln(1/x)}\quad (x\to0)
$$

$$
F_{\rm U-C}\sim x\left[\frac{z(1+w)}{2}-w(1+r)+rw\ln x\right]\quad(x\ll w)
$$

$$
\ln x_{{\rm bin},{\rm U-C}}\sim\frac{1}{r}-\frac{z(1+w)}{2rw}
$$

The asymptotic-equivalence symbol means equality of the leading asymptotic terms in the indicated limit. x_bin,U-C is the A-poor outer coexistence composition for U-C. The U-C free-energy expansion is at fixed r with x much smaller than w = exp(−1/r); the last line applies that expansion to the dilute coexistence condition. The MF limit is a different model-specific expression and is not imposed on the other models.

![Dilute coexistence wings and the mean-field logarithmic limit](../figures/11_dilute_wings_and_asymptote.png)

Figure 11. Dilute, resolved binodal endpoints with A fraction x < 0.02. (a) T (K) versus x on a logarithmic horizontal axis. (b) r = RT/ε versus 1/ln(1/x), both dimensionless. Colored curves join numerical binodal endpoints; the black dashed line is the MF leading asymptote r = 6/ln(1/x). It is a mean-field reference, not a fit to the other four models. Cutoff-limited endpoints are omitted. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

For U-C, the displayed expansion applies for x much smaller than w. It implies a double-exponential suppression of the outer composition as r decreases. A finite composition cutoff therefore becomes relevant well before the mathematical phase boundary reaches a pure component.

Figure 11 separates the resolved numerical trend from the analytic limit. It also explains why the endpoint slopes can differ strongly between models even when the upper critical temperatures nearly coincide. Dilute behavior alone does not determine the number of stable gaps; that requires the global topology examined next.

## 12. Reentrance and off-center criticality

The centered curvatures provide analytic checks and identify local stability thresholds:

$$
F_{xx,{\rm R-S}}(1/2)=4r-2zw
$$

$$
F_{xx,{\rm R-C}}(1/2)=w(4r+4-2z),\qquad r_{c,{\rm R-C}}=z/2-1\quad(z>2)
$$

$$
F_{xx,{\rm U-S}}(1/2)=4r-\frac{16zw^2}{(1+w)^3}
$$

$$
F_{xx,{\rm U-C}}(1/2)=\frac{16w[r(1+w)-(z-2)w]}{(1+w)^3}
$$

Each F_xx is the dimensionless second derivative in composition evaluated at x = 1/2 with r and z fixed. w = exp(−1/r) is temperature dependent. A sign change diagnoses a local center-stability threshold; it does not by itself identify the globally stable critical point. The explicit R-C critical expression assumes z > 2 and a globally supported ordinary branch.

![Reentrant gaps and off-center criticality](../figures/12_reentrance_and_offcenter_criticality.png)

Figure 12. Phase topology versus A fraction x, with absolute temperature T (K) shown in (a) the 12–75 K window and (b) the 155–225 K window. Solid curves join resolved binodal endpoints. Open stars mark globally supported ordinary critical points; open diamonds mark center curvature zeros with negative fourth derivative (local thresholds); open triangles mark all three coexisting compositions at each three-phase event. Marker outline color identifies the model: R-S orange, U-S purple, U-C green. A diamond is not an equilibrium critical point. Low-temperature intervals limited by the composition cutoff are omitted. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

R-S has two side gaps below 163.743 K. They merge at 162.562 K into one outer gap, then split below 48.0895 K as a central single-phase region becomes stable. U-S also develops a stable central region below 48.0139 K. U-C side gaps merge at 165.122 K; its positive low-temperature center curvature belongs to a metastable central branch.

## Critical compositions and three-phase events

For the R-S off-center critical pair, the simultaneous second- and third-derivative conditions reduce to:

$$
r_c(1-e^{-2/r_c})=\frac{z}{3\sqrt{3}},\qquad v_c=\frac{1}{2(e^{2/r_c}-1)}
$$

$$
x_c=\frac{1\pm\sqrt{1-4v_c}}{2},\qquad v_c<1/4\quad ({\rm R-S})
$$

The subscript c denotes the R-S ordinary critical solution. r_c is its reduced temperature, x_c its A fraction, and v_c = x_c(1 − x_c) is an auxiliary dimensionless product. The plus and minus signs give the mirrored A-rich and A-poor critical compositions. v_c < 1/4 excludes the equimolar solution.

The selected physical solution has x_c = 0.2975854296 and 0.7024145704 at 163.7430816 K. U-C instead gives x_c = 0.1566063374 and 0.8433936626 at 200.0585925 K. These candidates pass the fourth-derivative and global-support checks.

The three-phase events provide quantitative markers for the changes in the number of equilibrium intervals:

| Model | T (K) | A-poor x | Middle x | A-rich x |

| --- | --- | --- | --- | --- |

| R-S | 48.089522 | 3.837806878e-06 | 0.5 | 0.9999961622 |

| R-S | 162.561816 | 0.1922112181 | 0.5 | 0.8077887819 |

| U-S | 48.013892 | 0.0009776252043 | 0.5 | 0.9990223748 |

| U-C | 165.122378 | 0.02031896357 | 0.5 | 0.9796810364 |

The centered curvature zeros with negative fourth derivative are listed separately below. They locate changes in local stability, while the three-phase events above locate changes in the globally stable coexistence intervals:

| Model | Center threshold T (K) | Fourth derivative of F |

| --- | --- | --- |

| R-S | 66.131681 | -9.038561 |

| R-S | 161.534895 | -3.365506 |

| U-S | 67.878098 | -29.529518 |

| U-C | 53.571872 | -25.842303 |

| U-C | 122.770696 | -54.884618 |

In particular, a positive center curvature describes a local minimum, but does not establish that the center lies on the equilibrium convex envelope. This is why the low-temperature central branch of U-C can be locally stable yet remain metastable relative to its outer coexistence pair. The distinction follows from the common-tangent support test in Figure 3.

## 13. Separating contact and entropy effects

The pairwise comparisons in Figure 13 change one model ingredient at a time. At fixed contact rule, the potential difference is entirely entropic; at fixed entropy label, the contact populations change:

$$
F_{\rm R-C}-F_{\rm R-S}=r(J_R-L),\qquad F_{\rm U-C}-F_{\rm U-S}=r(J_U-L)
$$

$$
F_{\rm R-S}-F_{\rm U-S}=zq-\frac{z}{2}(P^U_{AB}+P^U_{BA})
$$

$$
F_{\rm R-C}-F_{\rm U-C}=F_{\rm R-S}-F_{\rm U-S}+r(J_R-J_U)
$$

Every difference compares dimensionless potentials at the same x, r and z. J_R and J_U use their own contact rules; L is the shared ideal-site logarithmic sum. Multiplication by ε converts any displayed difference to molar mixing Gibbs energy. These equalities separate changes in the entropy function from changes in the contact population.

![Pairwise comparisons isolate the entropy and contact-renormalization effects](../figures/13_pairwise_model_comparisons.png)

Figure 13. Controlled comparisons of binodal temperature T (K) versus A fraction x. Panels (a) R-S/R-C and (b) U-S/U-C change entropy at fixed contact rule. Panels (c) R-S/U-S and (d) R-C/U-C change the contact rule within the stated entropy convention. Solid curves join refined, uncensored coexistence endpoints; there is no spinodal overlay. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: event-separated adaptive temperature traces; the near-event bracket reaches Δr = 10⁻⁷. Exact events are not inferred by connecting neighboring branches. Endpoints beyond the finite composition domain are omitted and retained as censored records in the data.

Replacing U by R with S entropy lowers the upper critical temperature by 58.408 K and introduces paired off-center criticality. The same contact replacement with C entropy changes the upper T_c by only 0.0586 K while changing its critical composition and phase topology. The effect of contact renormalization therefore depends on the entropy functional paired with it.

These controlled comparisons explain why neither a temperature rescaling nor a single entropy correction summarizes the full result. Figure 14 closes the comparison by displaying thermodynamic components on both sides of all upper critical temperatures.

## 14. Components below and above all upper critical temperatures

The same total-derivative definitions and endpoint lever rule used with Figure 8 apply at 40 and 330 K. These temperatures lie below and above every model’s upper T_c, respectively, and expose the contrast between low-temperature coexistence and high-temperature homogeneous mixing.

![Components below and above all upper critical temperatures](../figures/14_components_low_and_high_temperature.png)

Figure 14. Thermodynamic components versus A fraction x. Panels (a)–(c) are at 40 K, below every upper critical temperature; (d)–(f) are at 330 K, above all of them. Columns show g and h (J mol⁻¹ of sites) and s (J mol⁻¹ of sites K⁻¹). Solid lines are homogeneous functions; dashed lines are endpoint lever-rule phase averages, whose horizontal coordinate is the overall composition x̄. h and s include the full contact-temperature response. At 330 K the solid and dashed curves coincide. At 40 K dotted segments indicate cutoff-limited phase averages on the truncated domain; these are flagged in the CSV. Model colors: MF, charcoal, random contacts with ideal site entropy; R-S, orange, reciprocal contacts with ideal site entropy; R-C, teal, reciprocal contacts with conditional-neighbor entropy; U-S, purple, independently normalized contacts with ideal site entropy; U-C, green, independently normalized contacts with conditional-neighbor entropy. Unless an energy scan is specified, z = 6 and ε/R = 100 K; R is the molar gas constant. Sampling: 2,251 composition nodes include coexistence endpoints; component midpoint discrepancies are below 2 × 10⁻⁵ in the dimensionless scale defined in the methods. Slope changes where phase averaging begins are physical; insertion of endpoint nodes prevents interpolation across these corners.

At 330 K each equilibrium curve coincides with its homogeneous counterpart. At 40 K the phase averages span the coexistence intervals selected by each model’s lower convex envelope. R-S and U-S can retain a stable central mixture even though the temperature is below their upper critical point; a statement about T_c alone therefore does not specify the state at every composition.

Together with Figures 8 and 9, this comparison makes the energy convention explicit: h and s are obtained from the full temperature derivative of the same g used to locate coexistence. The inserted contact and entropy terms are supplied separately, so either decomposition can be inspected without conflating the two.

## Conclusions

Local-contact normalization and entropy choice control both the location and topology of the binary-mixture phase diagram. Reciprocal and independently normalized contacts give markedly different upper critical temperatures with single-site entropy. With conditional-neighbor entropy, nearly matching upper critical temperatures coexist with different critical compositions, dilute wings and three-phase structure.

Global convexification is essential for resolving these differences. Center curvature identifies local stability, while supporting tangents determine coexistence and distinguish reentrant stable regions from metastable central branches. Logit plots, slope comparisons and dilute asymptotes complement the broad phase diagram by resolving behavior that a single critical temperature cannot capture.

## Numerical methods and reproducibility

The composition domain is [10⁻¹⁰, 1 − 10⁻¹⁰], combining a linear interior with logarithmic tails and local critical-point refinement. A lower convex hull supplies candidate intervals. Tangents are polished with 50-digit scalar arithmetic, requiring both endpoint corrections below 10⁻²⁴ and relative corrections below 10⁻²⁰. A separate 75-digit evaluation requires a curvature-scaled endpoint error estimate below 10⁻¹⁸. These criteria control position accuracy even where the free energy is very flat. Decimal endpoint strings preserve the high-precision solution; ordinary numeric x columns use double precision.

Global support is checked on the composition grid and at bracketed stationary points of the free-energy-minus-tangent difference, with an allowed deficit of 10⁻¹¹ in F. Refined endpoints are reinserted into the hull, and unsupported or overlapping candidates trigger a rebuilt hull (up to four passes). This resolves topology errors near three-phase transitions. The check remains numerical on a finite domain; it does not prove the absence of arbitrarily narrow gaps.

The scan spans 15–360 K. Temperature counts are MF: 1027, R-S: 1524, R-C: 1003, U-S: 1363, U-C: 1512. Geometric event neighborhoods reach Δr = 10⁻⁷ on either side; exact events are supplied separately. Adaptive subdivision targets adjacent endpoint motion below 0.008 in x and 0.18 in logit, and midpoint interpolation discrepancies below 10⁻⁴ in x and 0.005 in logit. Intervals crossing known events are never interpolated. Changes in cutoff/status are localized to Δr ≤ 2 × 10⁻⁶, with a minimum subdivision scale of 2 × 10⁻⁸.

There are 598 sampled cutoff-limited intervals, retained with flags but excluded from precision phase curves, and 0 uncensored endpoint rows failing refinement. Counts refer to sampled temperature records, not distinct physical branches. Censored tails remain unresolved: their absence in a plot is not evidence for complete miscibility. Exact critical/triple derivatives are not plotted; at exact three-phase degeneracy, two-phase lever-rule selection does not determine unique h and s.

At ε/R = 100 K, the last sampled censored temperatures are 26.087982 K for MF and R-C, 27.972946 K for R-S, 15.445241 K for U-S and 66.878379 K for U-C. These numbers locate the numerical cutoff, not a thermodynamic transition. Among the plotted component snapshots, only U-C at 40 K is cutoff limited, shown dotted in Figures 2 and 14.

Component snapshots are at 20, 40, 48, 100, 160, 163, 170, 200, 250 and 330 K. A common 2,251-node composition grid includes refined phase endpoints, so interpolation does not bridge phase-average corners. Fourteen dimensionless observables are checked at every composition midpoint in each snapshot using:

$$
x_m=\frac{x_i+x_{i+1}}{2},\quad E_A=\frac{|A(x_m)-[A(x_i)+A(x_{i+1})]/2|}{\max(1,|A(x_m)|)}
$$

$$
\max E_A\leq2\times10^{-5}
$$

A is any tested dimensionless observable: F, h/ε, s/R, h_form/ε, s_form/R, equilibrium F, h/ε or s/R, a contact weight, or a contact-balance residual. The subscripted x values are adjacent composition nodes, x_m their arithmetic midpoint, and E_A is the scaled linear-interpolation discrepancy there. The error scale is max(1, |A(x_m)|), so it is an absolute criterion for values below unity. This sampled check is not a rigorous bound between every point.

| Check | Result |

| --- | --- |

| uncensored unrefined endpoint rows | 13882 checks; max 0 (limit 0) |

| accepted 75-digit endpoint error estimates | 12686 checks; max 9.99e-25 (limit 1e-18) |

| accepted global support deficit | 12686 checks; max 8.88e-16 (limit 1e-11) |

| adjacent endpoint movement | 6424 checks; max 0.00403 (limit 0.008) |

| adjacent logit movement | 6424 checks; max 0.0906 (limit 0.18) |

| component midpoint interpolation scaled error | 50 checks; max 1.9e-05 (limit 2e-05) |

| MF analytic binodal endpoint error estimate | 929 checks; max 5.23e-17 (limit 2e-13) |

| MF analytic spinodal endpoint error | 1912 checks; max 8.92e-14 (limit 2e-11) |

| event-neighborhood doubled-grid gap count | 25 checks; max 0 (limit 0) |

| event-neighborhood doubled-grid endpoint movement | 35 checks; max 0 (limit 1e-09) |

| independent near-event slope scaled error | 70 checks; max 8.47e-09 (limit 2e-06) |

| Figure 1 logit ratio midpoint absolute error | 6 checks; max 2.03e-05 (limit 0.0002) |

| selected branch midpoint composition interpolation error | 574 checks; max 2.32e-05 (limit 0.0001) |

| selected branch midpoint logit interpolation error | 574 checks; max 0.000224 (limit 0.005) |

| selected branch midpoint slope interpolation scaled error | 574 checks; max 0.00107 (limit 0.01) |

The scalar and thermodynamic suite also passes 42/42 checks. Independent smooth-branch endpoint differentiation passes all three slope tests at 30 endpoints. The resolution table distinguishes checks over all saved records from selected independent near-event and midpoint probes; the machine-readable validation files give their exact cases and tolerances. High precision controls tangent solution accuracy, whereas interpolation checks control plotted sampling; neither replaces the other.

| Figures | Sampling treatment and remaining limits |

| --- | --- |

| 1 | Composition midpoint checks plus separate logit-midpoint tests for P_AB/x; finite logit range. |

| 2, 8, 14 | Exact endpoint nodes preserve genuine phase-average corners. Dotted segments disclose cutoff-limited envelopes/averages. |

| 3–7, 11–13 | Adaptive, event-separated phase curves; critical markers are separate solved events. Unresolved dilute tails are omitted, not connected. |

| 9 | Homogeneous analytic components on the checked composition grid; nonzero differences are model consequences. |

| 10 | Analytic branch formulas with complex-step mixed derivatives, independently checked near events. Exact singular events excluded; panel (b) clips the display to ±150 K. |

The offline explorer uses the same potentials on 65 temperatures and 999 compositions, with grid-estimated endpoints. Its live curves have lower numerical resolution and can retain grid artifacts near transitions; the interface and exports state this explicitly. Precision comparisons should use the refined report CSVs. Browser scalar and multi-gap regression tests check implementation agreement, not live-grid convergence.

## Data availability

The accompanying package contains all 14 figures as PDF, SVG and PNG files; twelve CSV tables; a column and unit dictionary; an offline interactive explorer; and the calculation and validation files. Each numbered figure has a matching numbered filename. The figure manifest identifies its source CSV tables. Equation set WM-1 fixes all model and parameter conventions used here.

## Reference

[1] E. B. Sirota, Local-composition model notes (2026), unpublished research notes. The explicit five-potential specification and derived calculations are given in the present paper.

## Appendix A. Numerical evaluation and independent benchmarks

The reciprocal contacts can be evaluated in algebraically equivalent forms that avoid cancellation, especially in dilute compositions:

$$
q=\frac{2wxy}{w+\sqrt{w^2+4(1-w^2)xy}}
$$

$$
d_0=1+D,\quad P_{AA}=\frac{2x^2}{d_0}\left(1+\frac{2(K-1)y}{d_0}\right)
$$

$$
P_{BB}=\frac{2y^2}{d_0}\left(1+\frac{2(K-1)x}{d_0}\right)
$$

w, x, y, K and D retain their earlier definitions. d_0 = 1 + D is an auxiliary dimensionless denominator, not a derivative increment. P_AA and P_BB are reciprocal like-contact weights. These identities evaluate the same reciprocal solution as Eq. (3), with improved cancellation behavior; they do not introduce a different model.

For smooth-branch slopes in Figure 10, the production mixed derivative uses a complex increment in reduced temperature:

$$
F_{xr}(x,r)\simeq\frac{\operatorname{Im}F_x(x,r+i\delta)}{\delta},\qquad\delta=10^{-25}
$$

i is the imaginary unit and δ is a dimensionless imaginary increment in r, distinct from a composition spacing. Im denotes imaginary part. F_x is evaluated at fixed real x and z using the same analytic contact functions. The truncation error is second order in δ; δ = 10⁻²⁵ avoids real subtraction in the mixed derivative. This is a numerical evaluation rule, not a new potential.

An independent fourth-order centered stencil supplies a step-size check; it is not the production derivative:

$$
F_{xr}\simeq\frac{-F_x(r+2d)+8F_x(r+d)-8F_x(r-d)+F_x(r-2d)}{12d}
$$

$$
d=\max(10^{-5},10^{-4}r)
$$

d is the positive dimensionless step in reduced temperature. All F_x values in this centered finite-difference stencil are evaluated at the same x and z, with the indicated perturbed r. The approximate-equality symbol denotes a numerical approximation. F_xr is a mixed partial derivative, not the derivative along a moving binodal endpoint. d is distinct from the stable-contact denominator d_0.

The browser evaluates the temperature response through inverse reduced temperature b. The contact derivatives are:

$$
\frac{\partial q}{\partial b}=-\frac{2}{2/q+1/(x-q)+1/(y-q)}
$$

$$
u_A=C^U_{B\mid A},\quad u_B=C^U_{A\mid B},\qquad\frac{\partial u_j}{\partial b}=-u_j(1-u_j)
$$

Only in these contact-response formulas, b means inverse reduced temperature ε/(RT), not a coexistence endpoint. u_A is the unlike-neighbor fraction around an A center; u_B is the unlike-neighbor fraction around a B center. They are not the logit u. The index j in u_j takes A or B. These derivatives are at fixed composition; q belongs to R and u_A, u_B belong to U.

Applying the chain rule to the two inserted components gives the same total thermodynamic derivatives used in the report:

$$
s=s_{\rm form}+\frac{b}{T}\frac{\partial h_{\rm form}}{\partial b}-b\frac{\partial s_{\rm form}}{\partial b}
$$

$$
h=h_{\rm form}+b\frac{\partial h_{\rm form}}{\partial b}-Tb\frac{\partial s_{\rm form}}{\partial b}
$$

$$
\frac{\partial s_C}{\partial b}=-R\sum_{ij}\frac{\partial P_{ij}}{\partial b}\ln C_{i\mid j}
$$

The b derivatives act at fixed x, ε and z after applying the contact closure; b = ε/(RT) implies ∂b/∂T = −b/T. h_form and s_form are the inserted components, while h and s on the left are their full thermodynamic counterparts. The final sum is over both neighbor and center species and uses the same conditional probabilities C_i|j as the potential. It exploits the fixed center marginals, without assuming U has the correct neighbor marginal.

The explorer locates its spinodal overlay from sign changes in the uneven-grid curvature:

$$
g_{xx,i}\simeq\frac{2}{x_{i+1}-x_{i-1}}\left[\frac{g_{i+1}-g_i}{x_{i+1}-x_i}-\frac{g_i-g_{i-1}}{x_i-x_{i-1}}\right]
$$

Here i is a numerical grid index, not a species index. x_i is the ith composition node, g_i = g(x_i) at fixed T, ε and z, and g_xx,i approximates its second composition derivative. The nodes can be unevenly spaced. This stencil supplies the explorer’s spinodal overlay; the precision report uses differentiated model functions.

## Appendix A (continued). Derivatives and scalar checks

The numerical engine stores Taylor coefficients through order four. Products, quotients, exponentials and logarithms follow the recurrences below; multiplication by n! returns the nth derivative. The same explicit contact functions therefore supply both composition and temperature derivatives.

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

In these recurrences a, b and c denote Taylor coefficient sequences of generic functions, not coexistence compositions or inverse temperature. n is a nonnegative integer order; k is a summation index; f^(n) is the nth derivative with respect to the single differentiation variable, x or r, holding the other variables fixed. n! is n factorial and a_n is the corresponding Taylor coefficient. The product (ab)_n is the nth coefficient of a product; primes denote first derivatives. The quotient requires b_0 ≠ 0, the logarithm a_0 > 0, and the n ≥ 1 recurrences follow their explicitly stated n = 0 values.

The following MF values are independent scalar checks at z = 6 and ε/R = 100 K. The first line compares binodal and spinodal temperatures at x = 0.1; the remaining lines give thermodynamic components at equimolar composition and 300 K:

$$
x=0.1:\quad r_{{\rm bin},{\rm MF}}=\frac{4.8}{\ln9}=2.18457414390441,\quad r_{{\rm sp},{\rm MF}}=1.08
$$

$$
x=0.5,\ T=300\ {\rm K}:\quad g=-481.774503770208\ {\rm J\ mol^{-1}}
$$

$$
h=1247.169392722986\ {\rm J\ mol^{-1}},\quad s=5.763146321643979\ {\rm J\ mol^{-1}\ K^{-1}}
$$

These numerical values belong only to MF at z = 6 and ε/R = 100 K. The first line gives the binodal and spinodal reduced temperatures at x = 0.1. The remaining lines give homogeneous molar mixing g, h and s at x = 1/2 and T = 300 K, with the same pure-component zero references as all figures.

A near-critical independent MF benchmark is a = 0.495000066667048 and b = 0.504999933332952 at T = 299.99 K, z = 6 and ε/R = 100 K. It follows by solving the analytic MF binodal equation and is sensitive to composition error that can be hidden by a small tangent residual near criticality.

The supplied validation_benchmarks.csv and slope_validation.csv provide machine-readable checks, including units, parameters and expected values. These permit direct comparison with an independent implementation without digitizing any plotted curve.
