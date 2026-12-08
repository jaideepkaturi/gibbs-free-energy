# Implementation and continuation plan

## Completed first release

| Stage | Saved result | Verification |
|---|---|---|
| Evidence preservation | Nine original photos, source/page map, original handoff archive | Original SHA-256 hashes checked |
| Explicit working model | WM-1 equation ledger and source/interpretation distinction | All five scalar potentials and conventions stated; open physics retained |
| Numerical implementation | Reproducible equilibrium, derivative and thermodynamic calculations | 42 main checks and three supplementary slope checks pass |
| Data and figures | Eight CSV tables; 14 figure families in PDF/SVG/PNG | Units, residuals, failed/censored flags, source-data mapping |
| Report | PDF, standalone HTML and editable Markdown | Background, equations, methods, results, references and all plot families; layout inspected |
| Interactive exploration | One self-contained HTML file with phase, energy and diagnostic views | 135 scalar comparisons, six topology fixtures, browser controls/settings/download checks |
| Portable release | Instructions, environment, reproducibility entry point and validation files | Rebuild from packaged CSVs succeeds |

## Continue from the saved files

1. Read README.md and WORKING_MODEL_DEFINITIONS.md. Use the report to inspect the formulas and the figure atlas; use data/DATA_DICTIONARY.md before plotting CSV values.
2. Review scientific assumptions with Eric when Jaideep decides to share. The current work does not send or publish anything. Resolve the decisions in OPEN_QUESTIONS.md; retain the current release unchanged as the WM-1 record.
3. For an accepted equation change, make a new model version and an explicit old/new equation comparison. Recompute derivatives, all global coexistence branches, ordinary critical points and triple events. Check normalization and thermodynamic consistency again rather than assuming they carry over.
4. Refine numerical tails or event neighborhoods as needed for specific publication panels. There are 112 sampled cutoff-limited intervals and 24 uncensored endpoint rows that failed refinement; they remain flagged and are excluded from primary accepted phase/scaling plots. Global support and absence of gaps are finite-grid conclusions.
5. Regenerate report, CSVs and separate plots from the same run; refresh browser fixtures and exact active equations. A changed coordination can change topology, so do not scale the default critical points to arbitrary z.
6. Inspect print layout and exports, rerun scientific checks, and update the release manifest and ZIP.

## Commands in the portable release

From reproducibility/: `python3 reproduce.py --from-csv` rebuilds figures/report from the delivered data. `python3 reproduce.py` recalculates the production datasets first. `python3 validate.py`, `python3 validate_slopes.py`, and `node check_widget.cjs` run the numerical checks. Required package versions are in environment.json; the HTML explorer itself requires no installation.

## Known scope limits

The explorer is a coarser grid tool (65 temperatures, 999 compositions), with adjustable parameters and physical/r/MF-reference phase-temperature axes. Exact model-specific critical temperatures, each-model normalization, epsilon scaling and refined branch slopes are delivered in the report/CSV/figure assets. Arbitrary equation editing, canonical NRTL fitting, physical low-T extrapolation and recovery of inaccessible chat derivations are outside this release. Only approved research material may enter a revision.
