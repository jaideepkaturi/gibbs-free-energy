# Gibbs free energy: binary-mixture research and learning materials

Five explicitly defined binary-mixture potentials (WM-1), their phase diagrams, numerical data, scientific reports and offline interactive explorer.

## Start here

- [Research paper for Eric — PDF, 28 pages](for-eric/report/binary_mixture_report.pdf)
- [Research paper — offline HTML](for-eric/report/binary_mixture_report.html)
- [Undergraduate learning resource — start page](for-undergrads/index.html)
- [Illustrated undergraduate guide — PDF, 64 pages](for-undergrads/guide/from_mixing_to_phase_diagrams.pdf)
- [Interactive parameter explorer](for-eric/widgets/index.html)
- [CSV data dictionary](for-eric/data/DATA_DICTIONARY.md)
- [Separate research plots](for-eric/figures/)
- [Complete downloadable packages](deliverables/)
- [Project navigation and continuation](START_HERE.md)

Download or clone the repository to open the HTML reports and explorer locally; they work offline. GitHub displays their source rather than running them directly.

## Included editions

`for-eric/` contains the science-focused paper with rendered equations and 14 plot families. `for-undergrads/` develops the same notation, all research equations and all plots through 24 lessons, eight teaching schematics, worked derivations, guided experiments and solved exercises. Earlier editions and internal research notes are retained alongside the current materials. `INTERNAL_RESEARCH_README.md` records the original research-package instructions.

## Source photographs are excluded

This GitHub copy omits all original source photographs, including copies inside ZIP files and nested archives. Plot PNGs, vector figures and teaching schematics remain included. Source filenames and hashes may remain as provenance metadata; they do not contain the image payloads. The unmodified photographs and original archives remain on the local computer. See [GITHUB_UPLOAD_NOTES.md](GITHUB_UPLOAD_NOTES.md) for the exclusion audit.

## Reproducibility and scientific scope

See the README in each edition for its rebuild and validation commands. The explicit definitions distinguish contact-energy and entropy terms from their full-temperature-derivative thermodynamic components; all coexistence gaps and off-center critical points are retained. Use only research material explicitly supplied or approved by Jaideep. No new literature, experimental fit or physical parameterization is introduced by this upload.


## Current Eric report: v4 (8 December 2026)

The [28-page paper](for-eric/report/binary_mixture_report.pdf) now uses position-converged tangents and adaptive sampling throughout all 14 figure families. Every figure states its numerical-resolution limits. [Complete v4 package](deliverables/eric-science-v4.zip) · [Corrections and validation](for-eric/NUMERICAL_RESOLUTION.md). The five WM-1 potentials are unchanged. Previous release ZIPs remain in `deliverables/`.

The undergraduate guide and older internal reports retain earlier numerical editions; use v4 for corrected precision comparisons. The live widget is intentionally coarser and identifies that resolution in its interface and exports.
