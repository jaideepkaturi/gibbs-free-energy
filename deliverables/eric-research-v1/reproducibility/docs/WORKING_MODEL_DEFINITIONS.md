# Working model definitions — version WM-1

Status: provisional interpretations authorized by Jaideep on 2026-12-07. They are executable hypotheses for comparison, not confirmation of Eric's intended definitions. This instruction supersedes the earlier instruction to keep all unresolved branches disabled. The original photographs remain unchanged and authoritative as source evidence. Use only the current supplied research sources.

## Decisions and rationale

| Decision | Working choice | Rationale and remaining uncertainty |
|---|---|---|
| Single entropy | Ideal configurational mixing: s_form/R = -L, L = x ln x + (1-x) ln(1-x) | One-site composition entropy is the simplest reading of “single”; the email does not define it explicitly. |
| Corrected entropy | Conditional neighbor entropy: s_form/R = -J; J = sum_j x_j sum_i C_(i|j) ln C_(i|j) | This logarithmic expression is visible on model pp. 2 and 14. It is not silently replaced with a coordination-weighted pair entropy. |
| Renormalized | Symmetric Boltzmann contact probabilities with both bulk marginals imposed | Directly follows the availability correction and contact constraints on pp. 1, 9, 15–16. |
| NRTL label | The photographed normalized, unbalanced two-fluid local-composition construction | The source discusses these fractions in its NRTL/Wilson context. WM-1 calls it “two-fluid (NRTL interpretation).” No claim that it is canonical published NRTL, and no invented alpha_NRTL parameter. |
| Energy | Like-contact energies zero; unlike molar contact energy epsilon > 0; h_form=(z epsilon/2)(P_AB+P_BA) | Explicit symmetric demixing example. Setting self energies to zero is the chosen interaction matrix, not a general permission to discard self terms. |
| Coordination | z=6 default, adjustable in widgets | Illustrative cubic-neighbor convention supported by the source's cube discussion. It is a parameter assumption, not an experimental fit. |
| Temperature | r=RT/epsilon, Boltzmann factor w=exp(-1/r) | epsilon is in J per mole of contacts; R in J mol^-1 K^-1. Distinguish contact energy from total mean-field interaction z epsilon. |
| Reference | Pure-component mixing free energies are zero; equal molecular sizes, fixed incompressible state | We denote the scalar mixing free energy by g for comparison. With negligible mixing-volume change at fixed pressure it is used as Gibbs mixing free energy. No pressure dependence is modeled. |
| Calibration | epsilon=100 R=831.446261815324 J/mol contacts | MF Tc=z epsilon/(2R)=300 K for z=6. All five variants initially share the same epsilon and z. |

## Complete functions

Composition x is A fraction; x_A=x, x_B=1-x; logs are natural. P_ij=x_j C_(i|j), with columns indexing the central species j. Define 0 ln 0=0 by continuous extension. All values are mixing quantities per mole of lattice sites/molecules unless the explicit contact-energy unit is stated.

Mean field (MF): P_ij=x_i x_j; g= z epsilon x(1-x) + RT L.

Renormalized contacts (R):

    P_AA=x-q, P_AB=P_BA=q, P_BB=1-x-q
    q^2 / [(x-q)(1-x-q)] = exp(-2/r)
    K=exp(2/r), D=sqrt[1+4(K-1)x(1-x)]
    q=2x(1-x)/(1+D)
    C_(i|j)=P_ij/x_j.

The rationalized positive root has 0<=q<=min(x,1-x). Use scaled/logarithmic equivalents for extreme parameters. The odds exponent follows this WM-1 symmetric Boltzmann kernel; it is not asserted to resolve the differently normalized Delta in source pp. 7–8.

Two-fluid contacts (U, NRTL interpretation):

    w=exp(-1/r)
    C_(A|A)=x/[x+(1-x)w]
    C_(B|A)=(1-x)w/[x+(1-x)w]
    C_(A|B)=xw/[1-x+xw]
    C_(B|B)=(1-x)/[1-x+xw]
    P_ij=x_j C_(i|j).

Every C column sums to one. U generally fails the other marginal and pair reciprocity away from x=1/2; this is a reported diagnostic, not a numerical error to hide. The identity J=B-L, with B=sum P ln P, still holds because the center marginal is x. However, balanced-contact mutual-information identities involving both bulk marginals do not transfer to U. Evaluate J directly from the conditional probabilities. No thermodynamic interpretation of U contacts as a reciprocal physical bond population is claimed.

The five scalar potentials are:

    MF:  g/epsilon = z x(1-x) + r L
    R-S: g/epsilon = z q + r L
    R-C: g/epsilon = z q + r J_R
    U-S: g/epsilon = (z/2)(P_AB^U+P_BA^U) + r L
    U-C: g/epsilon = (z/2)(P_AB^U+P_BA^U) + r J_U.

These formulas, and the definition status WM-1, must appear in the report, metadata, plots (via model/version reference) and widgets.

## Thermodynamic versus formula components

Write F=g/epsilon. Derivatives hold x, epsilon and z fixed unless noted:

    s_th = -R F_r
    h_th = epsilon (F-r F_r)
    g = h_th - T s_th.

Formula components are h_form=epsilon H and s_form=-R J (or -R L), so F=H+r J. They also algebraically reconstruct g, but need not equal thermodynamic h and s because contacts depend on temperature:

    (s_th-s_form)/R = -H_r-r J_r
    (h_th-h_form)/epsilon = -r H_r-r^2 J_r.

For MF the differences vanish. For R contacts,

    partial F_R-C / partial q = z + r ln[q^2/((x-q)(1-x-q))] = z-2.

Thus R-C contacts are stationary for this particular entropy/energy counting only at z=2. The default z=6 retains the most literal source ingredients and explicitly exposes their mismatch. “Corrected” is the label interpreted from the email, not a declaration of thermodynamic consistency. For R-S, F_q=z. A variational alternative using s_pair/R=-(z/2)B+(z-1)L would make these contacts stationary, but is outside the five WM-1 definitions and is not substituted silently.

## General equilibrium

Find the lower convex envelope of g on [0,1]. Allow multiple disconnected tie lines and off-center critical points. Refine candidate endpoint pairs (a,b) by equal slopes and common secant; verify the supporting line globally. Equilibrium at composition xbar between a and b has phase-a fraction lambda=(b-xbar)/(b-a), with g_eq=lambda g(a)+(1-lambda)g(b), and analogous lever-rule h_th and s_th. At triple degeneracy phase fractions need not be unique; report the tie-line representation chosen by the numerical algorithm.

Spinodal: g_xx=0. Ordinary critical point: g_xx=g_xxx=0, g_xxxx>0 plus global stability checks. Center-curvature zeros with negative quartic term are stability thresholds, not ordinary critical points.

## Source-only reference policy

Cite the photographed local-composition document by page, the photographed email by image, and the user-authorized WM-1 assumptions separately. Literature mentioned by those sources has not been independently read or verified; do not put it into the bibliography as if consulted. User-authorized guessing of definitions is not approval to add research sources.
