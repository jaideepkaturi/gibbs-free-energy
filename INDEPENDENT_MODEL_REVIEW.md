# Independent model-definition and topology review

Review date: 2026-12-07. Scope: WM-1, the existing handoff, and original supplied photographs only. No external literature was consulted. This memo is an independent mathematical check; it does not establish Eric's intended model definitions.

## Recommendation

The five WM-1 scalar potentials are a defensible first executable interpretation of the current sources, provided their provisional status remains prominent. The interpretation of “single entropy” as ideal one-site mixing is an assumption. The conditional neighbor entropy chosen for “corrected entropy” is directly represented in the photographed model, including page 14; the email does not independently equate that formula with its label. The availability-balanced Boltzmann construction is well motivated by pages 15–16. The unbalanced local fractions are a useful source-based two-fluid comparison, but should always be called **two-fluid (NRTL interpretation)** rather than canonical NRTL.

The choice of unlike contact energy epsilon, zero like energies, coordination z=6, and an MF calibration to 300 K is explicit modeling input, not a recovered experimental parameter set. The cube discussion motivates a six-neighbor illustration, but the model also uses surface/volume conventions. Do not imply that every photographed E parameter equals epsilon or z epsilon. Retain the two energy bases separately: epsilon is J per mole of contacts; g and h are J per mole of sites/molecules.

The odds ratio exp(-2/r) follows the symmetric WM-1 Boltzmann kernel and both-marginal constraints. The earlier photographed Scott-style equation uses exp(Delta), with 2 Delta=e11+e22-2 e12. If its e12 were naively identified with epsilon/(RT) and like energies were zero, that would give exp(-1/r), a factor-of-two discrepancy. The new explicit convention must not be presented as a completed reconciliation of those source sections.

## Common notation

Let F=g/epsilon, r=RT/epsilon, w=exp(-1/r), K=exp(2/r)=w^-2, x be A fraction, v=x(1-x), m=1-2x, and D=sqrt[1+4(K-1)v]. All derivatives below are of F with respect to x, at fixed r and z. All logarithms are natural.

For reciprocal contacts,

    q = 2v/(1+D)
    q_x = m/D
    q_xx = -2K/D^3.

For the two-fluid contacts, define

    Q = w+(1-w)^2 v
    H = (P_AB+P_BA)/2 = w(1+w)v/(2Q).

Thus contact energy is z epsilon q for R and z epsilon H for U.

## Reciprocal single-entropy model R-S

    F = zq+r[x ln x+(1-x)ln(1-x)]
    F_xx = r/v - 2zK/D^3.

At x=1/2,

    F_xx = 4r-2zw.

A zero of this expression is only a local center-stability threshold. At such a zero,

    F_xxxx = 48r(w^2-1/3).

At z=6 both positive center-curvature roots, r=0.6613168113 and r=1.6153489508, have negative fourth derivative. Neither is an ordinary critical point.

Off-center ordinary criticality satisfies

    v_c = 1/[2(K_c-1)]
    r_c[1-exp(-2/r_c)] = z/(3 sqrt(3))
    x_c = [1-sqrt(1-4v_c)]/2,

provided v_c<1/4. For z=6:

    r_c = 1.6374308157841133
    x_c = 0.29758542963575924 and 0.7024145703642408.

Two independent side miscibility gaps emerge below this critical temperature. They meet at a three-phase horizontal tangent at

    r = 1.6256181638239953
    x = 0.1922112180616351, 0.5, 0.8077887819383649.

A single outer gap is globally stable below that temperature until a second three-phase tangent at

    r = 0.48089521815246683
    x = 3.837806877595911e-6, 0.5, 0.9999961621931224.

Below this lower value, two side gaps reappear with a stable central composition interval. These are mathematical predictions of WM-1, not empirical phase transitions.

The topology changes with z. Center-curvature roots first appear at z=2e≈5.4365636569. The upper centered root has positive quartic coefficient only above z=4 sqrt(3)/ln(3)≈6.3063223502. At equality the fourth derivative vanishes and the ordinary-critical test is insufficient. The z=6 illustration lies just below this threshold. An adjustable-z tool must recompute topology or declare its prevalidated range.

## Reciprocal conditional-entropy model R-C

    F = zq+r J_R
    F_xx = r/(vD) - 2(z-2)K/D^3.

At the center,

    F_xx = w[4r+4-2z].

For z>2 there is one ordinary centered critical point,

    r_c=(z-2)/2, x_c=1/2
    F_xxxx at criticality = 32 r_c exp(-3/r_c) > 0.

For z=6 this is r_c=2 and T_c=200 K under epsilon/R=100 K. There is no ordinary positive-temperature centered critical point at z≤2. The spinodal equation can equivalently be written

    v_spin = r/[2(z-2)K - 4r(K-1)],

where a physical v_spin in (0,1/4] exists. The curvature numerator is linear in v; this rules out an additional interior off-center ordinary critical point in this scalar family.

## Two-fluid single-entropy model U-S

    F = zH+rL
    H_xx = -w^2(1+w)[1-w+w^2-3(1-w)^2v]/Q^3.

At the center,

    F_xx = 4r-16z w^2/(1+w)^3.

At a centered zero,

    F_xxxx = 32r[1-6(1-w)^2/(1+w)^2].

For z=6 the upper centered root is an ordinary critical point:

    r_c = 2.221509354607142
    x_c = 0.5
    F_xxxx = 50.19066261006694.

The lower centered root r=0.6787809787765446 has negative quartic coefficient and is not an ordinary critical point. A lower three-phase tangent occurs at

    r = 0.4801389237186069
    x = 0.0009776252043058548, 0.5, 0.9990223747956941.

Below it, the stable central mixture separates the two side gaps. This conclusion was checked by a full-composition sampled lower convex hull, rather than only a centered-root calculation.

## Two-fluid conditional-entropy model U-C

A convenient explicit formula helps reproduce derivatives and avoid cancellation. Let y=1-x, d_A=x+yw, d_B=y+xw, and

    delta = P_AB-P_BA = v w(1-w)(2x-1)/Q.

Then

    J_U = L+delta ln(x/y)+2H ln w-[x ln d_A+y ln d_B]
    F = (z-2)H+r[L+delta ln(x/y)-x ln d_A-y ln d_B].

These expressions are algebraically equivalent to direct conditional-probability evaluation. At the center,

    F_xx = [16w/(1+w)^3] [r(1+w)-(z-2)w].

At a centered zero,

    F_xxxx = 512r w(3w^2-w-1)/(1+w)^4.

For z=6 the centered roots are r=0.5357187167428932 and r=1.2277069621305676. Their fourth derivatives are respectively about -25.8423029924 and -54.8846181486, so neither is an ordinary critical point.

Independent order-four Taylor automatic differentiation and two-dimensional Newton solution of F_xx=F_xxx=0 gave

    r_c = 2.000585924987878
    x_c = 0.15660633740654764 and 0.8433936625934524
    F_xxxx = 296.943797789066.

Two side gaps merge at the upper three-phase tangent

    r = 1.6512237768143625
    x = 0.02031896357075212, 0.5, 0.9796810364292479.

The single symmetric outer gap persists below it. The low-r recovery of positive center curvature is local metastability; the center remains above the global tangent. This distinction is essential when discussing apparent reentrance.

## Thermodynamic and numerical cautions

1. The four local-contact potentials are valid explicitly defined scalar functions, but their contact energies and formula entropies generally differ from the thermodynamic derivatives of g. In particular, the R-C internal derivative is F_q=z-2. For fixed x its component mismatch is (s_th-s_form)/R=-(z-2)q_r and (h_th-h_form)/epsilon=-r(z-2)q_r. A variational pair-entropy alternative would change the model, not merely its implementation.
2. Unbalanced U contacts are not reciprocal bond probabilities away from equimolar composition. Energy and entropy comparisons must retain that physical limitation. They must not apply the balanced mutual-information identity using bulk marginals to U.
3. Full convex hulls and supporting-line checks are mandatory. A symmetric g can have stable off-center critical pairs and two disconnected tie lines. Equal slopes and secants alone admit metastable tangents.
4. In U-C the low-temperature binodal tail is exceptionally small. At fixed r and x much smaller than w, F≈x[z(1+w)/2-w(1+r)+rw ln x]. For the symmetric zero-slope outer coexistence pair this gives ln x_bin≈1/r-z(1+w)/(2rw). Because w=exp(-1/r), the tail is double-exponentially small as r→0. A plotted endpoint of zero is a grid/resolution limit, not a computed finite-temperature pure phase. Preserve log-composition or a censoring flag when float precision cannot resolve the endpoint or its mirror.
5. Report critical points, center-stability thresholds, triple-degeneracy temperatures, and data cutoffs in separate tables. A single “Tc” field is insufficient for this comparison. For reduced temperatures, define the reference explicitly, e.g. the highest ordinary critical temperature, with paired critical compositions recorded.
6. At a three-phase tangent, a bulk composition can have nonunique phase fractions. Different choices can give the same equilibrium g but different lever-rule h and s exactly at degeneracy. The equilibrium temperature derivative can be discontinuous. Do not present a unique equilibrium h/s there without stating a phase representation or one-sided limit.
7. Source dates, paper names, and illustrative curves remain source statements. No cited literature has been independently validated in this review.

## Independent check methods

The critical data above were checked with algebraic differentiation where possible, a separate fourth-order Taylor-series differentiation implementation for U models, bracketed scalar roots, and dense full-domain lower convex hulls with linear and logarithmic tail sampling. The two-fluid first derivative was independently evaluated directly from conditional probabilities and matched the Taylor implementation to approximately 1e-15 at representative interior points. The R-C curvature formula matched a fourth-order finite-difference diagnostic to approximately 1e-7. Triple-point numbers were obtained by bracketing the zero of F(x_min,r)-F(1/2,r), with the noncentral stationary minimum independently bracketed in logit composition.

These checks support implementation validation at z=6; they do not replace production grid-refinement, tangent-residual, and supporting-line acceptance tests.
