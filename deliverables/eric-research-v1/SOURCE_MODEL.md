# Source model and provenance

## Inventory
All originals are in `sources/`; filenames are stable within this package. Page assignments below refer to the main fully visible pages, with neighboring page fragments also present.

| Source | Visible content |
|---|---|
| IMG_520B0AEA-DB43-49E7-8B16-5033729AA097.jpeg | Model pp. 1–3: local composition, pair probability, entropy/energy, non-lattice surface formulation |
| IMG_8B99BED0-D35B-44D7-8BAA-B19E22C055FC.jpeg | Model pp. 4–6: “FROM SCOTT,” Wilson-type local compositions, reciprocal contacts, configuration counting |
| IMG_C671A070-D696-46E7-846A-678CAE313DD2.jpeg | Model pp. 7–9: constraints, pair energy, quadratic contact equation, single- vs two-fluid interpretation |
| IMG_1B37A706-5E76-46A1-8FAE-89471B179468.jpeg | Model pp. 10–12: dilute comparisons, local-contact plots, Scott Milner comparison |
| IMG_21C59DF0-C591-45D3-8E1E-A6623950A67F.jpeg | Model pp. 13–15: local weighting, contact energy scales, free energy, availability correction |
| IMG_21EF968F-368F-45C7-A65E-051400D5E2AD.jpeg | Model p. 16: availability iteration and mass balance |
| IMG_6414.jpeg | Email opening: grids, symmetry, five variants |
| IMG_6415.jpeg | Email middle: temperature axes, scaling, central scientific question |
| IMG_6416.jpeg | Email ending: data exports, decomposition, Gibbs/Helmholtz caveat |

The email subject is “Things to plot/compute,” from Eric B. Sirota to Jaideep; its displayed date is October 3, 2026, 3:58 PM. The photographed model displays 12/7/26. These are source display dates, not independently verified creation dates.

## SOURCE CLAIM: local composition and contacts (pp. 1–3, 9)
Use a canonical notation here to avoid ambiguity in subscripts: x_i is bulk fraction; C_{i|j} is probability of neighbor i given center j; P_ij=x_j C_{i|j}. The source uses phi and psi with the same conceptual roles. For equal-size molecules it identifies mole, volume and area fractions. Required identities are

    sum_i C_{i|j}=1
    sum_j x_j C_{i|j}=x_i
    P_ij=P_ji.

The source introduces symmetric bond probabilities and Boltzmann weighting with multiplicative availability/renormalization factors. Its lattice entropy expression on p. 2 has the conditional form

    S_cond = -R sum_ij P_ij ln(C_{i|j}).

It writes contact enthalpy using a z/2 factor and a bond energy, and a free energy combining contact enthalpy and conditional logarithms. Confirm whether each later E_ij already includes contact multiplicity before using it. The source explicitly warns not to drop self-interaction terms casually.

The non-lattice discussion replaces lattice coordination with contact surface area and interaction energy per area; molecular area and a factor avoiding double counting appear. This is a distinct units convention, not permission to use z and surface area together.

## SOURCE CLAIM: Wilson-type criticism and counting (pp. 4–8)
The source reproduces local fractions proportional to bulk fractions times Boltzmann factors, normalized separately for each center. It points out that column normalization need not enforce reciprocal pair counts. For a binary mixture, it imposes normalization, bulk consistency and reciprocity, leaving one independent contact variable. It discusses a tree/configuration-counting construction, its finite-size/loop limitations, and proposes minimization of an energy-minus-entropy expression.

Its displayed pair energy is `2E = N11 e11 + N22 e22 + 2 N12 e12` (p. 7). Do not silently replace this by a different counting convention. On pp. 7–8 it gives

    alpha y^2 / [(1-y)(1-alpha y)] = exp(Delta)
    y = x12, alpha = x2/x1
    2 Delta = e11 + e22 - 2 e12.

The e symbols in that part are discussed as dimensionless energy parameters. Verify exact units and the factor of two against a full-resolution transcription before treating this as the production stationarity equation. This handoff's separate benchmark convention in THEORY does not establish that equivalence.

At Delta=0 the source obtains y=1/(1+alpha). It discusses unlike attraction, unlike repulsion and physical bounds. Statements criticizing published derivations are the author's scientific claims; they are not independently validated literature conclusions here.

## SOURCE CLAIM: single- and two-fluid comparisons (pp. 9–12)
The source distinguishes the physical single lattice with reciprocal contacts from a two-fluid mathematical approximation. It compares local compositions, including dilute behavior, and notes agreement at equimolar composition need not imply agreement elsewhere. It refers to Scott Milner and depicts phase boundaries. Those plotted curves are source illustrations, not numerical benchmark datasets; no data were digitized or fitted from them.

## SOURCE CLAIM: slide-style formulation (pp. 13–16)
The initial local weighting is a normalized expression of the form

    C_{i|j} = x_i exp[-E_ij/(kT)] / sum_k x_k exp[-E_kj/(kT)].

The later correction replaces the available fractions in this weighting by renormalized fractions x_i*, while requiring the recovered neighbor average to equal the actual x_i. Page 16 proposes starting at x*=x, computing r_i=(sum_j C_{i|j}x_j)/x_i, updating x_i* by division by r_i, and iterating to r_i=1. Normalization/gauge conventions and convergence need explicit treatment in implementation.

Page 14 displays a mean-field free energy with ideal mixing logarithms and a local-composition version with conditional logarithms and contact-weighted enthalpy. The energy discussion emphasizes that the Boltzmann exponent requires an energy per contact, not energy per volume/area without the corresponding contact measure. The later “like-prefer-like” discussion connects contact energy with component properties; it does not by itself supply a unique approved epsilon model for this project.

Page 16 claims reciprocity follows from balance for two or three components and reports numerical evidence for four, without an analytic proof there. THEORY provides a restricted proof for a strictly positive symmetric Boltzmann kernel; it is not a proof for arbitrary independently specified C matrices or asymmetric kernels.

## Interpretation boundaries
“Renormalized free energy,” “corrected entropy,” “single entropy,” and “NRTL” in the email do not fully specify five executable thermodynamic functions. The source's conditional entropy is not automatically the entropy from a chosen Gibbs free energy's temperature derivative. Preserve both issues. No numerical epsilon, coordination, alpha_NRTL, entropy multiplier, calibration, or critical temperature was recovered as an approved project parameter.
