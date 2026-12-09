# Start here

## Current research paper for Eric — v4, sampling audited

- [Research paper (PDF, 28 pages)](for-eric/report/binary_mixture_report.pdf)
- [Offline HTML paper](for-eric/report/binary_mixture_report.html)
- [Editable LaTeX manuscript](for-eric/report/binary_mixture_report.tex)
- [Interactive explorer](for-eric/widgets/index.html)
- [Separate figures](for-eric/figures/)
- [CSV data dictionary](for-eric/data/DATA_DICTIONARY.md)
- [Numerical corrections and remaining limits](for-eric/NUMERICAL_RESOLUTION.md)
- [Complete v4 ZIP](deliverables/eric-science-v4.zip)
- [Continuation status](PAPER_REVISION_STATUS.md)
- [Clarification email draft (not sent)](eric-clarification-email.md)

All 14 figures use refined v4 data, with figure-specific sampling notes. The report contains 32 numbered equation groups, 72 mathematical lines and 12 CSV tables. WM-1 physics is unchanged; numerical endpoint positions and sampling are corrected. The previous local paper is preserved in `for-eric-science-v3/`.

## Undergraduate learning edition

This guide retains the earlier numerical edition. For corrected precision plots/data, use the current v4 Eric report above. Its conceptual derivations remain applicable.

- [Start the illustrated learning resource](for-undergrads/index.html)
- [Complete guide (PDF, 64 pages)](for-undergrads/guide/from_mixing_to_phase_diagrams.pdf)
- [Complete guide (offline HTML)](for-undergrads/guide/from_mixing_to_phase_diagrams.html)
- [Learning edition ZIP](deliverables/for-undergrads.zip)
- [Learning edition continuation note](for-undergrads/CONTINUE_HERE.md)

This edition starts from high-school thermodynamics and develops all 14 research figures and all 69 mathematical lines with the same notation as the Eric report. It adds 24 lessons, eight schematics, 30 intermediate derivation groups, eight explorer experiments, 12 exercises with answers, and a glossary. All 82 learning/coverage checks and browser checks pass. The research figures and data are unchanged.

## Internal reference and continuation record

# Research package saved — start here

**Completed first working-model release: WM-1, 7 December 2026.** All files are saved locally. No active chat is needed to read, explore or reproduce the work.

- [Research report — PDF, 32 pages](report/research_report.pdf)
- [Standalone report — HTML](report/research_report.html)
- [Editable report — Markdown](report/research_report.md)
- [Interactive explorer — open in a browser](widgets/index.html)
- [Separate plot files — 14 families, PDF/SVG/PNG](figures/)
- [CSV tables and data dictionary](data/DATA_DICTIONARY.md)
- [Complete downloadable ZIP](deliverables/eric-research-v1.zip)
- [Explicit equations and assumptions](WORKING_MODEL_DEFINITIONS.md)
- [Continuation plan](IMPLEMENTATION_PLAN.md)
- [Remaining scientific questions](OPEN_QUESTIONS.md)

## What is complete

The report includes background, formulas, derivations, numerical methods, results, references and all 14 plot families. Eight CSV tables retain precision, units and numerical status. The offline explorer provides parameter controls, model comparisons, phase boundaries, free-energy components, diagnostics, CSV/SVG/PNG downloads and settings save/load. All seven requested handoff Markdown files are present. Original source photographs and the original handoff archive are preserved.

Verified: 42 main numerical checks; three supplementary slope checks on 30 endpoints; 135 Python/browser scalar comparisons; six widget topology fixtures; browser interaction/export checks. The packaged rebuild from CSV succeeds, all nine original source hashes match, and the ZIP integrity check passes.

## Scientific status for the next session

Jaideep explicitly authorized best-guess definitions with every equation and assumption stated. WM-1 interprets “single” as ideal site entropy, “corrected” as conditional neighbor entropy, R as reciprocal contacts and U as the photographed unbalanced two-fluid construction. U is not canonical NRTL. These definitions remain provisional and are labeled throughout. Use ONLY supplied or explicitly approved research material.

Inserted energy/entropy and thermodynamic derivative components are distinct. Off-center critical points and multiple coexistence gaps are retained. Censored tails and failed refinements remain flagged. The next scientific step is to review the equation choices with Eric when Jaideep chooses; there is no unfinished packaging step and nothing has been sent to Eric.

## How to resume or reproduce

Read AGENTS.md, WORKING_MODEL_DEFINITIONS.md and IMPLEMENTATION_PLAN.md. The complete portable release is in `deliverables/eric-research-v1/`. Enter its `reproducibility/` folder and run `python3 reproduce.py --from-csv` to redraw the delivered figures/report; omit the flag to recalculate the datasets first. Required versions are recorded in environment.json and requirements.txt. The project-root layout also contains the same report/data/figures/widgets/reproducibility directories; the copies under `data/processed/` are for convenience. Run build commands from reproducibility/, not src/.

After changing equations, assign a new version and regenerate all linked assets and validation records. Preserve the WM-1 release as the reviewable record of the current assumptions.

## GitHub backup

The project was uploaded on 8 December 2026 to the private repository [https://github.com/jaideepkaturi/gibbs-free-energy](https://github.com/jaideepkaturi/gibbs-free-energy). All reports, data, plots, widgets and learning materials are included. Original photos are excluded from both loose files and ZIP contents. Local originals remain unchanged. See [upload record](GITHUB_UPLOAD.md).


## Self-contained report revision, 8 December 2026

The current `for-eric/` report now contains complete notation, local equation definitions, explicit figure panels, axes, legends and independent captions. The report has 25 pages; the previous version is in `for-eric-science-v2/`. Numerical results are unchanged. See [revision status](PAPER_REVISION_STATUS.md).
