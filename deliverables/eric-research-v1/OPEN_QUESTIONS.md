# Working decisions and open questions — WM-1

Jaideep authorized best-guess implementation on 7 December 2026. These assumptions permit the present calculations while the physical definitions remain open. They are stated in the report, equation ledger, data metadata and explorer. None is attributed to Eric as confirmed.

| Topic | Working choice used now | What remains to confirm |
|---|---|---|
| “Single entropy” | Ideal one-site entropy, -R[x ln x+(1-x)ln(1-x)] | Exact intended counting argument and label |
| “Corrected entropy” | One conditional-neighbor entropy per site, -R sum P_ij ln C(i given j), without an extra z or pair multiplier | Whether Eric intends a pair/mutual-information, coordination or another correction |
| Renormalized contacts R | Reciprocal Boltzmann kernel with both marginals fixed; odds exp[-2 epsilon/(RT)] | Reconcile the photographed pp. 7–8 Delta/exponent convention and prefactors |
| NRTL-labeled comparator U | Independently normalized local Boltzmann columns from the photographs | Whether Eric intends this construction or canonical NRTL; no canonical NRTL parameter set is invented |
| Contact energies | Like energies zero; unlike epsilon>0 per mole of contacts; h_form=(z epsilon/2)(P_AB+P_BA) | Mapping to every source e/E/surface-area convention and unlike-energy definition |
| Parameters | z=6; epsilon/R=100 K, calibrating MF Tc=300 K; common epsilon across models | Intended coordination, parameters and model chosen for calibration |
| Reference state | Zero pure-component mixing references, incompressible pressure-independent scalar mixing potential | Whether pressure/volume effects or temperature-dependent pure references matter |
| Phase boundaries | Both global binodal and local spinodal, labeled separately | Eric's preferred final presentation |
| Scaling/logs | Natural logit; r=RT/epsilon; physical T and each model's upper Tc shown separately | Whether email shorthand T/epsilon used another energy convention |
| Low-temperature limit | Positive-T study over 15–360 K, tails to x=10^-10, analytic limits where derived | Physically valid low-T range; no third-law or universal tail claim |

## Unresolved scientific issues are exposed in the results

The contact closure need not minimize the same potential used to compute equilibrium. In R-C, its internal q derivative is z-2, so the default z=6 interpretation is not a variational contact theory with that entropy. U additionally violates reciprocal pair counting away from equimolar composition. Total differentiation gives internally consistent thermodynamic observables for each explicit scalar g, while the inserted h_form/s_form generally differ from those observables. The report shows both.

Exact triple events have a unique convexified g but may have nonunique phase fractions and h/s decompositions. The component snapshots avoid the exact triple temperatures. Criticality and local center-stability thresholds are distinguished; some models have off-center critical points or reentrant gaps.

## Evidence still unavailable

The conversation reader recovered nine photographs but no usable earlier assistant derivations: the assistant text was represented by reference placeholders and no older cursor was available. A full export would be needed to preserve or audit additional earlier derivations. The photographs cover pages 1–16 across six model images plus three email images. A clearer/native model copy could resolve clipped symbols and energy prefactors.

Papers mentioned in the photographs remain unapproved research inputs. Do not retrieve or rely on them without explicit approval. No outside source is needed to reproduce the current mathematical study.

## Next scientific revision

After Eric's definitions are provided, compare each with WM-1, document equation changes, increment the model version and regenerate the complete report, CSVs, plots and browser fixtures. Do not relabel the current numerical results as confirmed without that review.
