# Binary-mixture phase equilibria

Five-model comparison of contact renormalization and entropy choice. Equation set WM-1; 8 December 2026.

## Contents

- **report/binary_mixture_report.pdf** — research-paper presentation in Times New Roman, developing each of the 14 figures with its equations and interpretation.
- **report/binary_mixture_report.html** — standalone report; equations and figures are embedded and display offline.
- **report/binary_mixture_report.tex** — editable full manuscript for XeLaTeX or LuaLaTeX, using Times New Roman and STIX Two Math installed on the compiling machine. This source has not been compiled in this environment; the checked PDF and HTML were generated from the same content.
- **figures/** — each plot separately as vector PDF/SVG and 320-dpi PNG. `manifest.json` maps figures to CSV inputs.
- **data/** — eight CSV tables, column dictionary, parameter metadata and numerical flags.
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

From `reproducibility/`, run `python3 reproduce.py --from-csv` to redraw the figures and report. Omit `--from-csv` to recalculate the production datasets first. Required versions are in `requirements.txt`. Run `python3 validate.py`, `python3 validate_slopes.py` and `node check_widget.cjs` for the scientific checks.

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

Figure filenames follow this reading order. The earlier v1 order has been revised, with no changes to any numerical CSV file. Appendix A retains numerical evaluation formulas and independent benchmarks.

This edition has 25 pages, 30 numbered equation groups and 69 rendered mathematical lines. All 14 figure families are supplied in three formats (42 files).

## Self-contained paper revision (v3)

The paper now defines every symbol beside its equation group and includes a nomenclature table, a full model key, and independent captions for all 14 figures. Axes have explicit quantities and units; panels have letters; legends distinguish model, temperature, equilibrium state and event type. Figure 1 covers all three plotted temperatures. Figure 12 distinguishes ordinary critical points, local center thresholds and three-phase events, plotting all three triple compositions.

The PDF, standalone HTML, editable LaTeX and Markdown manuscripts contain the same scientific content. Captions are also supplied beside the separate figures and together in `figures/FIGURE_CAPTIONS.md`. All eight CSVs, 69 mathematical lines, numerical engine and widget are unchanged from v2.
