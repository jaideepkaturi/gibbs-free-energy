# From mixing to phase diagrams

An illustrated undergraduate companion to the Eric report. Assumes high-school thermodynamics; introduces the probability, logarithms and calculus needed for the model. Uses the same notation and equation set WM-1 throughout.

## Start here

- [Complete illustrated guide: PDF](guide/from_mixing_to_phase_diagrams.pdf)
- [Complete guide: offline HTML](guide/from_mixing_to_phase_diagrams.html)
- [Chapter-by-chapter reading page](index.html)
- [Editable full manuscript: Markdown](guide/manuscript.md)
- [Equation crosswalk to the Eric report](guide/equation_crosswalk.md)
- [Interactive parameter explorer](widgets/index.html)

The guide has 24 lessons, eight additional teaching schematics, 12 exercises with worked answers, and eight guided explorer experiments. It reproduces all 14 research figure families and every one of the 69 mathematical lines in the Eric report's 30 equation groups. Thirty additional derivation groups explain the intermediate steps. E labels refer to the Eric report; T labels identify teaching steps; S labels identify the new schematics.

## Suggested reading paths

**First encounter:** Chapters 1–3 introduce the physical question, symbols and energy counting. Continue through contacts, entropy, free energy, the lever rule and the phase diagram in Chapters 4–9. Work the numerical MF example before moving on.

**Understand the research plots:** Chapters 10–19 develop the remaining axes, temperature scaling, thermodynamic components, slopes, dilute limits, reentrance and controlled model comparisons. Every plot has an explanation of what its lines mean and how it connects to preceding concepts.

**Computational bridge:** Chapters 20–22 derive stable evaluation, contact response and numerical differentiation. Chapters 23–24 provide hands-on experiments, CSV plotting instructions, exercises, answers and a glossary.

## Contents of the folder

- `guide/`: checked PDF, standalone HTML, individual chapter HTML, expanded Markdown manuscript, equation crosswalk, rendered mathematics and coverage records.
- `chapters/`: editable lesson sources plus expanded Markdown versions with the equations and figure links filled in.
- `schematics/`: eight teaching diagrams, each as vector PDF/SVG and PNG, with a caption manifest. Some use actual MF or contact calculations; their parameters are identified. Others are explicitly illustrative.
- `figures/`: all 14 original research figure families, unchanged, in PDF/SVG/PNG.
- `data/`: all eight original research CSV files, unchanged, with their dictionary and metadata.
- `widgets/`: the existing offline parameter explorer. Its grid-estimated boundaries complement the finer, refined CSV results.
- `reference/eric-report/`: the complete research-paper edition, including its numerical engine, reproduction scripts and recorded scientific checks.
- `reproducibility/`: teaching builders, exact research-equation definitions, extra derivations, numerical teaching checks and presentation-validation records.

## Rebuild and check

Use Python with the packages listed in `reproducibility/requirements.txt`:

```
python3 reproducibility/build_schematics.py
python3 reproducibility/build_guide.py
python3 reproducibility/validate_learning.py
```

The figure/data copies are preserved; rebuilding the guide does not recompute or alter the research calculation. To reproduce that calculation, use the instructions in `reference/eric-report/README.md`.

The lesson sources use simple directives: `!E name` inserts an exact research equation group, `!D name` inserts an additional teaching derivation, `!F number` inserts the original research figure, and `!S identifier` inserts a teaching schematic. The builders expand these into the PDF, HTML and ordinary mathematical Markdown. Times New Roman is used when available, with a Times fallback; STIX supplies the mathematical typography. All visible equations are embedded and work offline.

## Scientific scope

The guide teaches the explicitly defined five WM-1 potentials. It does not replace the independently normalized U rule with canonical NRTL, silently change the conditional-entropy counting, freeze contact response in thermodynamic derivatives, or infer equilibrium from curvature alone. Mathematical and numerical limitations are explained where they affect interpretation.

Only the supplied/approved research material and local derivations are used. No additional literature, physical parameterization or external dataset has been introduced. The original Eric-facing package remains a separate reference.

## Verification of this edition

The complete guide has 64 pages, 24 linked chapters and 24 PDF bookmarks. All 82 learning/coverage checks pass. Browser checks verify embedded mathematics, figures, chapter links, mobile layout and offline explorer operation. The guide and all eight schematics were rendered and reviewed. The exact original research equations, plots and CSV files are retained.
