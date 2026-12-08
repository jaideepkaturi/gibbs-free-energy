# Requirements from Eric's email

These are paraphrased source requirements, not prior assistant recommendations. See the three email photographs in SOURCE_MODEL.

| ID | Requirement | Proposed acceptance evidence |
|---|---|---|
| R1 | Compute five variants: renormalized with corrected entropy; renormalized with single entropy; NRTL with single entropy; NRTL with corrected entropy; mean field | Five explicit WM-1 equation specifications; provisional meanings authorized by Jaideep and disclosed |
| R2 | Compare all variants and selected pairs to isolate entropy effects | Shared parameter/convention table and model-specific metadata |
| R3 | Plot composition on both linear x and log(x)-log(1-x) axes | Linear grid plus logarithmic tail grids for x<0.02 and 1-x<0.02; export transformed coordinate and log base |
| R4 | Extend dilute wings far enough to expose asymptotic behavior | Tail cutoff and convergence study, no endpoint logarithms or silent clipping |
| R5 | Use symmetry: compute up to x=0.5 and put the mirror in the data file | Verify model symmetry first; explicit mirrored rows, no duplicate center |
| R6 | Examine temperature axes T, T/epsilon, and (T-Tc)/Tc | Declare epsilon units; if epsilon is energy use kBT/epsilon or RT/epsilon consistently and clarify email shorthand |
| R7 | Choose epsilon for a representative Tc near room temperature or 300 K | State which model defines calibration; retain common epsilon across comparison models |
| R8 | Also show T on the horizontal axis for varying epsilon; inspect multiplicative temperature scaling and increasing Tc | Specify what quantity is on the vertical axis; test conditional scaling, do not assume it |
| R9 | Ask whether all five models have different Tc | Compute criticality from each confirmed free energy; report no/ambiguous critical point honestly |
| R10 | Main question: change of phase-boundary values and slopes with concentration across regimes | Binodal and spinodal labeled separately; derivative definition, uncertainty and critical/dilute handling |
| R11 | Supply reusable data points in text or Excel | CSV/TSV is sufficient; units, parameters, residuals and provenance included |
| R12 | Save free-energy components above/below Tc and compare single-phase with phase-separated states | Homogeneous and equilibrium convexified g, h, s with lever-rule fractions and consistent reference states |
| R13 | Explore very dilute/small-epsilon approach toward 0 K as a secondary case | Positive-T limit study with explicit model-validity limits; no speculative low-T physics |

Eric notes he often uses “free energy” loosely for incompressible, pressure-independent lattice work and does not usually use activity-coefficient language. The implementation must still specify Gibbs vs Helmholtz, constraints, normalization and reference states.

## Delivered first working-model release
Publication figures as vector PDF/SVG plus high-resolution PNG; CSV/TSV numerical tables; configuration and environment record; convergence/residual report; model-equation ledger; a concise scientific findings report. These formats are deliverable choices, not extra quoted email requirements. The first release now supplies the report, plots, data and explorer under the explicit WM-1 assumptions.


## Eric-facing asset package — user scope confirmed 2026-12-07

Use the current photographed sources. Keep unresolved entropy, NRTL and energy conventions explicitly open. Only explicitly approved research material may supply scientific claims or references. No new reference is approved merely because a bibliography is requested.

### A. Self-contained research report
Deliver an editable research report and a print-ready PDF. Include title/version/date, abstract, scientific motivation and background, notation and units, assumptions and reference states, clearly numbered equations, model definitions, derivations needed to reproduce the calculation, numerical methods, validation and convergence, results with all requested plot families, discussion, limitations, conclusions supported by results, approved references and appendices. State every formula used in computation, including parameter temperature dependence, derivatives, contact constraints, entropy/enthalpy definitions, equilibrium conditions, transformations and scaling. Explain how source notation maps to implementation notation.

For each model, state whether its definition is confirmed, interpreted or unresolved. Do not present a validation-model result as a result for Eric's unresolved model. Cite source pages and distinguish primary research sources from independently derived checks. An unresolved reference or definition stays identified as such. Figure captions state parameter sets, units, normalization, phase branch, uncertainty or numerical tolerance, and the associated data filenames. Include a requirement-to-figure coverage table for R1–R13. Jaideep subsequently authorized best-guess definitions with all equations and assumptions stated. The complete WM-1 report therefore includes provisional branches while retaining the open decisions; it does not claim Eric has confirmed them.

### B. Reusable CSV data
Supply separate tidy CSV tables for phase boundaries, critical-point summaries, homogeneous free-energy components, equilibrium two-phase components, boundary slopes, scaling studies and validation benchmarks. Include both mirrored compositions after symmetry validation. Export full computed precision rather than values rounded for figure labels. Provide a data dictionary with column definitions, units, null conventions, model and equation versions, run/parameter IDs, solver status and residuals. Keep physical Kelvin and dimensionless temperatures in distinct columns. CSV values must regenerate every report plot without manual data edits. Include parameter/configuration files and source/version provenance with the tables.

### C. Separate plot files
Supply every report figure separately as vector PDF and SVG plus 300-dpi-or-better PNG at its intended publication dimensions. Use stable figure IDs shared by report, filenames and data manifest. Include five-model and selected-pair comparisons, linear/logit compositions, dilute tails, absolute/reduced temperature views, common-energy and model-specific Tc normalization, critical-temperature comparisons, boundary slopes, epsilon scaling, and homogeneous/equilibrium free-energy decompositions above and below Tc where defined. Unavailable model curves are not silently omitted or fabricated. A figure index maps files to datasets, equations and configurations.

### D. Offline interactive HTML tools
Deliver self-contained HTML files that run locally in a modern browser without login, installation, a server or network requests. Bundle scripts/styles rather than relying on CDNs. Provide:
- Phase explorer: model/pair selection, parameter controls, binodal/spinodal visibility, linear/logit composition, physical/reduced temperature, dilute-tail and critical-region views.
- Free-energy explorer: composition curves, temperature and interaction controls, g/h/s decomposition, homogeneous versus equilibrium values, common tangent and phase fractions where defined.
- Comparison/scaling explorer: model overlays, explicitly labeled provisional entropy variants, epsilon variation, common physical parameter comparison versus each model's own normalization, and clearly defined differences/slopes.

Show the exact active equations, units, assumptions, parameter bounds, model-definition status and numerical status beside plots. Include reset, sensible presets, CSV download for displayed data, SVG/PNG plot export, and configuration export/import for reproducibility. Do not enable arbitrary equation editing in the first version; only expose implemented, validated model choices. The user-authorized provisional variants are enabled and visibly labeled; their precise formulas and limits are shown. Reject invalid parameters explicitly; distinguish missing roots, no critical point, nonconvergence and out-of-range data. If a tool uses interpolation/precomputed tables, disclose its domain and interpolation method, and do not imply that it solves outside that domain. Browser calculations must match the authoritative numerical engine at shared benchmark points within documented tolerances.

### Shared acceptance criteria
One authoritative equation/parameter ledger and numerical implementation supplies report, CSVs and plot exports. A browser implementation, if needed for offline recalculation, is independently checked against the same versioned reference fixtures. Each deliverable records its version and run IDs. No external transmission to Eric is authorized by preparing this package. Final ZIP contains report, data, figures, widgets, usage instructions and a manifest; inspect the report layout and exercise widget controls and exports before delivery.


## Delivered coverage and format choices

The report's coverage table and figures/manifest.json map the scientific requests to saved artifacts. Eight CSV files combine related quantities (for example slopes are columns of binodal.csv, and homogeneous/equilibrium components share one table). Validation benchmarks and supplementary slope comparisons have their own CSVs. All five models are present under WM-1.

Three interactive views are provided in one offline HTML file: phase diagram, free energy/components and contact/entropy diagnostics. Parameters, model overlays, logit/linear axes, r and MF-reference temperature axes, spinodals, equilibrium overlays, settings and exports are interactive. Refined slopes, each-model own-Tc normalization and multi-epsilon overlays are supplied as report plots and CSVs. The widget explicitly uses its coarser grid and an MF reference for its reduced-temperature control; it does not imply a validated critical solver at arbitrary z. These are scope choices for the first release, not missing or silently guessed physics.
