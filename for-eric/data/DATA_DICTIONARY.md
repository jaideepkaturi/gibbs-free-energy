# CSV data dictionary — WM-1

These tables use the five potentials defined in the report. Plain UTF-8 CSV, comma separator, one header row, decimal point, full exported double precision. Python `nan` means undefined/not applicable; empty fields mean not applicable (for example the fourth derivative on a triple event). Boolean values are True/False. Do not replace censored or failed values with zero.

## Files

### binodal.csv

13,882 rows. One row per coexistence endpoint per sampled temperature. An interval has side a and b, repeated x_a/x_b, and a gap_id local to that model/temperature. gap_id is NOT a continuous branch identity through a merger. Accept for precision plotting only censored=False and refined=True.

Columns: `model`, `model_version`, `z`, `epsilon_J_mol`, `r`, `T_K`, `gap_id`, `side`, `x`, `ln_x_over_one_minus_x`, `x_a`, `x_b`, `censored`, `refined`, `tangent_residual_Fx`, `support_min_F`, `tangent_slope_F`, `dx_dr`, `dT_dx_K`, `dT_dlogit_K`, `definition_id`, `run_id`, `branch_segment`, `endpoint_error_estimate`, `endpoint_correction`, `precision_digits`, `hull_refinement_passes`, `x_a_decimal`, `x_b_decimal`, `solver_note`.

### critical_and_triple_events.csv

16 rows. Ordinary candidates, center stability thresholds, and triple events. Center classification is not inferred from curvature alone. Mirrored ordinary critical points have explicit rows; mirror_x records the symmetry partner. Triple rows list x (A-poor), triple_middle_x and mirror_x.

Columns: `model`, `event`, `x`, `r`, `T_K`, `F_xxxx`, `support_min`, `definition_id`, `run_id`, `mirror_x`, `triple_middle_x`.

### epsilon_temperature_scaling.csv

19,029 rows. Accepted left endpoints scaled to epsilon/R=50,100,200 K. The right partner is x_partner. Each gap remains distinct; left means smaller endpoint of that gap, which need not be below x=0.5.

Columns: `model`, `z`, `epsilon_J_mol`, `epsilon_over_R_K`, `r`, `T_K`, `x`, `x_partner`, `gap_id`, `branch_segment`, `definition_id`, `run_id`.

### free_energy_components_and_equilibrium.csv

112,550 rows. Homogeneous and lever-rule equilibrium components for ten temperatures. gap_id=0 denotes the homogeneous value; other values refer to the local coexistence interval. phase_fraction_a is the A-poor endpoint fraction. equilibrium_censored marks a truncated-domain approximation. Exact triple events are not among the snapshot temperatures.

Columns: `model`, `model_version`, `definition_id`, `z`, `epsilon_J_mol`, `T_K`, `r`, `x`, `ln_x_over_one_minus_x`, `g_hom_J_mol`, `h_form_J_mol`, `s_form_J_mol_K`, `h_thermo_J_mol`, `s_thermo_J_mol_K`, `g_eq_J_mol`, `h_eq_J_mol`, `s_eq_J_mol_K`, `gap_id`, `phase_fraction_a`, `equilibrium_censored`, `equilibrium_unrefined`, `P_AA`, `P_AB`, `P_BA`, `P_BB`, `bulk_A_neighbor_residual`, `reciprocity_residual`, `run_id`.

### phase_census.csv

6,429 rows. All model/temperature combinations including those with no detected interval. gap_count=0 is a finite-grid result, not a proof against an arbitrarily narrow gap.

Columns: `model`, `r`, `T_K`, `gap_count`, `censored_gap_count`, `unrefined_gap_count`, `definition_id`, `run_id`.

### slope_validation.csv

30 rows. Thirty resolved endpoints on ten selected model/temperature cases. Compares the mixed derivative against complex step and a halved finite-difference step, and dx/dr against independently displaced coexistence endpoints. Errors use |difference|/max(1,|reference|). This checks smooth branches, not singular events.

Columns: `definition_id`, `model`, `r`, `T_K`, `gap_id`, `side`, `x`, `F_xr`, `F_xr_complex_step`, `F_xr_half_step`, `dx_dr`, `dx_dr_endpoint_difference`, `scaled_F_xr_error`, `scaled_step_change`, `scaled_endpoint_derivative_error`, `delta_r`.

### spinodal.csv

16,660 rows. One row per local-curvature root; these are not equilibrium coexistence boundaries. root_index is ordered within a model/temperature.

Columns: `model`, `model_version`, `z`, `epsilon_J_mol`, `r`, `T_K`, `root_index`, `x`, `ln_x_over_one_minus_x`, `F_xx`, `definition_id`, `run_id`, `branch_segment`.

### validation_benchmarks.csv

15 rows. Fifteen shared scalar-function benchmarks: five models at three composition/temperature combinations. Each row contains both energy/entropy definitions and all four contact weights, providing 135 scalar cross-language comparisons.

Columns: `model`, `x`, `T_K`, `r`, `z`, `epsilon_J_mol`, `g_J_mol`, `h_form_J_mol`, `s_form_J_mol_K`, `h_thermo_J_mol`, `s_thermo_J_mol_K`, `P_AA`, `P_AB`, `P_BA`, `P_BB`, `definition_id`.

## Common columns and units

| Column or family | Meaning and units |
|---|---|
| model, model_version, definition_id | MF/R-S/R-C/U-S/U-C; equation set WM-1 |
| run_id | Default run identifier |
| z | Dimensionless coordination; default 6 |
| epsilon_J_mol | J per mole of unlike contacts; not the aggregate mean-field Omega=z epsilon |
| r | Dimensionless RT/epsilon |
| T_K, epsilon_over_R_K | Kelvin |
| x, x_a, x_b, x_partner, mirror_x, triple_middle_x | Dimensionless A mole fractions |
| ln_x_over_one_minus_x | Natural-log logit, dimensionless |
| g_hom_J_mol, g_eq_J_mol | Homogeneous and equilibrium mixing free energy, J/mol sites |
| h_form_J_mol, h_thermo_J_mol, h_eq_J_mol | Inserted contact energy, total-derivative homogeneous enthalpy, equilibrium lever-rule enthalpy, J/mol sites |
| s_form_J_mol_K, s_thermo_J_mol_K, s_eq_J_mol_K | Inserted conditional/ideal entropy, total-derivative homogeneous entropy, equilibrium lever-rule entropy, J/(mol sites K) |
| P_AA, P_AB, P_BA, P_BB | Oriented contact weights: first index neighbor, second center |
| bulk_A_neighbor_residual | P_AA+P_AB-x; zero expected for R and MF, not U |
| reciprocity_residual | P_AB-P_BA; zero expected for R and MF, not U |
| tangent_residual_Fx | Max absolute residual of the two equal-slope/secant equations in dimensionless F=g/epsilon |
| support_min_F, support_min | Minimum sampled F minus candidate tangent. Negative means violation; tiny rounding values may occur |
| tangent_slope_F | Dimensionless common-tangent slope dF/dx |
| F_xx, F_xxxx | Dimensionless composition derivatives of F, not g; multiply by epsilon for molar energy units |
| dx_dr | Endpoint derivative with dimensionless r, applicable only on a resolved smooth branch |
| dT_dx_K | Boundary slope in K per unit mole fraction |
| dT_dlogit_K | Boundary slope in K per unit natural logit |
| phase_fraction_a | Fraction of the smaller-composition endpoint phase; dimensionless |
| censored, equilibrium_censored | At least one endpoint hits numerical composition cutoff; do not interpret as pure material |
| refined | Position-converged 50-digit common tangent, independent 75-digit check, positive endpoint curvature and global support passed; False rows are diagnostic only |
| gap_count, censored_gap_count, unrefined_gap_count | Number of intervals at this sampled model/temperature |

## Plot filtering and resolution

The production composition domain is [1e-10,1-1e-10]. There are 598 sampled censored intervals and zero uncensored but unrefined endpoint rows. Main phase plots and scaling tables use only refined, uncensored intervals. The complete data retain failed/censored records. Slopes in unrefined records are not precision results; filter them using the same rule. Snapshots inside censored gaps are explicitly approximate equilibrium values.

A plot at a fixed temperature contains BOTH orientations/mirrored compositions. Do not mirror the already complete dataset a second time. Shared indices identify local intervals only; use endpoint geometry and topology when tracking branches across temperatures. Never connect points across triple events or between different gaps blindly.

Figure captions and figures/manifest.json map every image to its CSV inputs. `python reproduce.py --from-csv` redraws the report figures from these CSVs; analytical guide lines and thresholds use the explicitly printed benchmark equations.


## Supplementary validation fields

In validation_benchmarks.csv, g_J_mol is the homogeneous mixing Gibbs potential and P_AA/P_AB/P_BA/P_BB use the stated neighbor/center indexing. Compare g, both h definitions, both s definitions and all four P values against the browser at the listed x,T,z,epsilon.

In slope_validation.csv, F_xr is the dimensionless mixed derivative from the fourth-order centered stencil printed in Appendix A; F_xr_complex_step is an independent complex-step comparison; F_xr_half_step halves that stencil's step. dx_dr_endpoint_difference differentiates the separately recomputed tangent endpoints at r +/- delta_r. Each scaled error is |difference|/max(1,|reference|); scaled_step_change uses the complex-step derivative as its denominator reference. delta_r is dimensionless. These selected smooth-branch checks do not set an error bound for all production endpoints. All production event/scaling/census records use z=6 and epsilon/R=100 K unless that table explicitly varies epsilon; the complete constants are in reproducibility/results_summary.json.

## Resolution audit tables and new columns (v4)

- `sampling_resolution_audit.csv`: adjacent temperature intervals by model. `r_left`, `r_right` are dimensionless; `delta_T_K` is their separation in K. `same_topology_and_status` means the endpoints are in the same event region with matching gap/status lists. `max_endpoint_step` and `max_logit_step` are dimensionless endpoint motions (NaN when absent or not comparable). `status` states whether the interval crosses an event/cutoff/status boundary.
- `component_sampling_audit.csv`: 50 model/temperature snapshots. `composition_nodes` is the common grid size; `max_scaled_midpoint_error` is the maximum discrepancy over the 14 dimensionless observables printed in the report, normalized by max(1, absolute midpoint value). `tolerance=2e-5`; `passed` records the comparison.
- `sampling_validation.csv`: selected doubled-grid and independent 60-digit slope comparisons. `check`, `model`, `r`, `T_K` identify the test. For grid checks, `gap`, `accepted_pair`, `normal_gap_count`, `dense_gap_count` identify the matched intervals, and `error` is absolute composition drift. For slope checks, `x`, `value`, `reference` are the composition, production dx/dr and independent dx/dr; `error` is abs(value-reference)/max(1,abs(reference)). Blank fields are inapplicable. Aggregate tests, tolerances and counts are in `reproducibility/sampling_validation.json`.
- `v3_endpoint_comparison.csv`: old/new endpoint positions at legacy temperatures; `old_refined`, `old_censored`, `new_refined` preserve statuses. `absolute_change=abs(new_x-old_x)`. Matching uses the nearest accepted endpoint of the same side; near a changed gap topology it is not proof of branch identity.

| New column | Meaning |
|---|---|
| branch_segment | Model, event region, gap/root count, gap/root index and (for binodals) side. Connect only within a segment, sorted by r; preserve censored/failed rows as breaks. Scaling tables also require grouping by energy. |
| endpoint_error_estimate | Max abs(tangent residual / endpoint curvature) in independent 75-digit scalar arithmetic, evaluated on decimal endpoints. An estimated local position error, not a rigorous global bound. |
| endpoint_correction | Last maximum absolute Newton composition correction in 50-digit polishing. |
| precision_digits | Working decimal precision; 50 for accepted tangents, 0 when not polished. Double-valued x columns retain normal float precision. |
| x_a_decimal, x_b_decimal | Up to 40 significant decimal digits of polished endpoints. Treat as strings or arbitrary-precision numbers to retain digits. |
| hull_refinement_passes | Number of endpoint-reinsertion/hull rebuild passes needed after the initial hull (at most 4). |
| solver_note | Diagnostic text, especially for failed/censored seeds; empty means no additional note. |
| equilibrium_unrefined | Selected envelope interval did not pass tangent refinement. Censored cases retain a labeled truncated-domain estimate; an uncensored failed interval is exported as NaN equilibrium quantities. |

For accepted tangents, `tangent_residual_Fx` is the high-precision residual; `support_min_F` is the double-precision global numerical support test. They deliberately have different precision and measure different conditions. Production slopes use complex-step F_xr, not finite differences. Original scalar benchmarks/events remain valid for unchanged WM-1 physics.

At the reference energy, the last sampled censored temperatures are MF/R-C 26.087982 K, R-S 27.972946 K, U-S 15.445241 K and U-C 66.878379 K (the scan starts at 15 K). These are numerical cutoff locations, not phase transitions. Component snapshots with censoring are MF/R-C/R-S at 20 K and U-C at 20, 40 and 48 K. Of the displayed paper snapshots, only U-C at 40 K is cutoff limited (Figures 2 and 14), drawn dotted.
