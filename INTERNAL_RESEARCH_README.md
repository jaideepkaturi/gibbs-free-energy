# Eric research package — WM-1

Prepared 7 December 2026. This first working-model release implements the five explicitly stated best guesses authorized by Jaideep. It is ready for research review and exploration. It does not assert that Eric has confirmed the meanings of single entropy, corrected entropy or the NRTL comparator.

## Open these first

- `report/research_report.pdf`: detailed research report, formulas, derivations, results, references, validation and 14 plot families.
- `report/research_report.html`: standalone offline report with embedded figures; editable with a text editor.
- `report/research_report.md`: editable report source in Markdown, with relative figure links.
- `widgets/index.html`: offline parameter explorer; open directly in a modern browser. No server, login or internet connection is required.
- `data/DATA_DICTIONARY.md`: units, missing-value conventions, model status and reliable plotting filters.
- `figures/manifest.json`: index of separate PDF, SVG and 320-dpi PNG plots and the data they use.
- `WORKING_MODEL_DEFINITIONS.md`: complete equation ledger, interpretation rationale and thermodynamic limitations.
- `INDEPENDENT_MODEL_REVIEW.md`: independent analytic/topology checks and source convention caveats.

## Main findings under these assumptions

At z=6 and epsilon/R=100 K, the highest ordinary critical temperatures are MF 300 K, R-S 163.743 K, R-C 200 K, U-S 222.151 K and U-C 200.059 K. R-S and U-C have paired off-center critical compositions. Several models have triple events or reentrant stable central mixtures. These are conditional model predictions; the report explains why equimolar curvature zeros alone are misleading.

The inserted contact energy/entropy generally differ from thermodynamic h and s obtained from the total temperature derivative of g. Both are exported and plotted distinctly. U is the photographed two-fluid NRTL interpretation, not canonical published NRTL.

## Interactive controls

Select any subset of models, change z, positive contact energy and temperature, and switch linear/logit composition or physical/dimensionless phase-temperature axes. The free-energy view overlays the discrete equilibrium g/h/s when requested; straight equilibrium g segments are tie lines. The phase view supports a grid-spinodal overlay. The diagnostics view shows contact probabilities, reciprocity and component mismatches. Expand the equations panel to inspect the active formulas. Download the current CSV or SVG/PNG, and save/load the settings file.

The widget recomputes a 65-temperature, 999-composition grid. It is an exploration tool, with coarser endpoints than the production report. Open markers identify cutoff-limited intervals. Changes to z can change topology; exact critical values in the report apply to the default z=6 study. The widget's reduced temperature uses the explicitly labeled MF reference, while the report additionally compares each model's own upper critical temperature.

## Validation and limits

The main suite passes 42 checks; three supplementary slope checks pass on 30 resolved endpoints. Python/browser fixtures pass 135 scalar comparisons and six phase-topology checks. Full precision is retained in CSVs, but this is computational precision, not experimental uncertainty. Use `censored=False` and `refined=True` for precision coexistence plots. 112 sampled intervals reach the composition cutoff, and 24 uncensored endpoint rows fail refinement. Those records are retained for transparency. Narrow gaps and extreme tails may fall outside the sampled domain.

## Reproduce

Use Python with numpy, scipy, matplotlib, reportlab and Pillow, as recorded in `reproducibility/environment.json`. From the reproducibility folder run:

```text
python3 reproduce.py --from-csv
```

This redraws the figures and report using the supplied numerical tables. Omit `--from-csv` to recalculate the five-model datasets first. The generated output files are overwritten, while source photos are preserved. Run `python3 validate.py` and `python3 validate_slopes.py` for numerical checks and `node check_widget.cjs` for Python/browser fixture comparison. The standalone HTML needs none of those packages to operate.

All research inputs are the supplied photographs and email. Source hashes are included; source photographs are retained locally and excluded from this GitHub copy. No external research, fitting or literature parameterization was added. This package was prepared locally; it has not been sent to Eric.


## Handoff and continuation

The seven requested handoff files are included individually: AGENTS.md, THEORY.md, SOURCE_MODEL.md, REQUIREMENTS.md, OPEN_QUESTIONS.md, IMPLEMENTATION_PLAN.md and this README.md. Their status reflects the authorized provisional implementation. The photo-free handoff archive is retained in history/handoff-original.zip; the unmodified original remains local. The source conversation's inaccessible assistant derivations remain an explicit recovery limitation.

Browser interaction checks passed, including CSV/SVG/PNG exports and settings round trip. See reproducibility/browser_validation.json. The report currently has 32 pages; the complete package contains 14 figure families (42 separate plot files) and eight CSV files. Project-folder convenience copies are also saved for immediate review. The portable release is the authoritative location for running reproduction scripts.
