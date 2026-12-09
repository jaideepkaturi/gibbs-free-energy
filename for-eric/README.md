# Binary-mixture phase equilibria

Five-model comparison of contact renormalization and entropy choice. Equation set WM-1; 8 December 2026.

## Contents

- **report/binary_mixture_report.pdf** — research-paper presentation in Times New Roman, developing each of the 14 figures with its equations and interpretation.
- **report/binary_mixture_report.html** — standalone report; equations and figures are embedded and display offline.
- **report/binary_mixture_report.tex** — editable full manuscript for XeLaTeX or LuaLaTeX, using Times New Roman and STIX Two Math installed on the compiling machine. This source has not been compiled in this environment; the checked PDF and HTML were generated from the same content.
- **figures/** — each plot separately as vector PDF/SVG and 320-dpi PNG. `manifest.json` maps figures to CSV inputs.
- **data/** — twelve CSV tables, column dictionary, parameter metadata and numerical flags.
- **widgets/index.html** — offline parameter explorer with phase, energy/component and contact/entropy views. Open directly in a browser.
- **reproducibility/** — numerical definitions, validation benchmarks and figure/report builders.

## Models and parameters

MF uses random contacts. R uses reciprocal renormalized contacts; U uses independently normalized two-fluid local fractions. S uses ideal site entropy; C uses one conditional-neighbor entropy per site. The report specifies all five potentials. The U construction is distinct from the conventional NRTL excess-Gibbs parameterization.

The default comparison uses z=6 and epsilon/R=100 K, with zero like-contact energies. Epsilon is the unlike energy per mole of contacts. All five models share the same physical parameters. Free energy and enthalpy are per mole of sites; entropy is per mole of sites per kelvin.

## Working with the data

Use `censored=False` and `refined=True` for precise coexistence plots. Data include all mirrored compositions and all detected coexistence intervals. Gap IDs are local to a temperature, so do not connect them blindly through branch mergers. The dictionary explains all numerical flags and units. Formula components and total-temperature-derivative thermodynamic components have separate columns.

## Interactive exploration

Select models and vary z, epsilon and temperature. Switch linear/logit composition and physical/dimensionless phase-temperature axes. The energy view includes homogeneous curves and equilibrium lever-rule overlays. The diagnostic view compares contacts and entropy components. Equations are rendered below the plot. Export CSV/SVG/PNG and save/load parameter settings.

The explorer uses a 65-temperature, 999-composition grid. The report and CSV boundaries use finer grids and tangent refinement. Its reduced-temperature control uses the mean-field reference; the report also supplies each model's own upper-Tc normalization.

## Reproduce

From `reproducibility/`, run `python3 reproduce.py --from-csv` to redraw the figures and report. Omit `--from-csv` to recalculate the production datasets first. Required versions are in `requirements.txt`. Run `python3 validate.py`, `python3 validate_slopes.py`, `python3 validate_sampling.py` and `node check_widget.cjs` for the scientific checks.

The report's equations are embedded vector graphics, with editable LaTeX in `report/equations.tex`. No network or mathematical typesetting service is needed to view the PDF, HTML report or explorer.

## Reading order

1. Contact statistics
2. Free energies and convex envelopes
3. Coexistence and local stability
4. Dilute wings on the logit axis
5. Common energy-temperature scale
6. Each model’s critical-temperature scale
7. Changing the interaction energy
8. Thermodynamic components
9. Contact terms and thermodynamic derivatives
10. Coexistence slopes
11. Dilute asymptotes
12. Reentrance and off-center criticality
13. Pairwise contact/entropy comparisons
14. Components below and above all upper critical temperatures

Figure filenames follow this reading order. The figure order follows the paper. Appendix A retains numerical evaluation formulas and independent benchmarks.

This resolution-audited edition has 28 pages, 32 numbered equation groups and 72 rendered mathematical lines. All 14 figure families are supplied in three formats (42 files). See `reproducibility/release_validation.json` for the verified page count.

## Sampling revision (v4)

The five WM-1 potentials are unchanged. This edition corrects near-critical endpoint positions, refines temperature/composition sampling, and rebuilds the hull after tangent refinement near branch mergers. Phase lines are connected only within event-separated branches; ordinary critical events are marked separately. Dotted component segments identify cutoff-limited equilibrium estimates. Every figure caption includes its numerical-resolution convention.

The package contains 6,429 sampled model/temperature states, 13,882 binodal endpoint records, 16,660 spinodal records and 112,550 component rows. All uncensored phase endpoints pass refinement; 598 sampled censored intervals remain explicitly flagged. These are record counts, not physical branch counts.

Use `branch_segment` and the status fields when plotting; do not simply connect all rows with the same `gap_id`. Preserve invalid rows as line breaks. Numeric x columns use double precision; the `x_a_decimal` and `x_b_decimal` strings preserve high-precision endpoints.

The live widget still uses its coarser interactive grid. Visible notices and CSV/SVG/PNG exports identify that resolution and direct precision work to the report data.

`NUMERICAL_RESOLUTION.md` explains corrections, remaining limits, independent benchmarks and reproducible checks. All report, data, figure and widget files operate offline. Only supplied/approved research material was used; no new model physics or unapproved references were introduced.
