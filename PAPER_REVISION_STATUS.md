# Paper revision completed

The current Eric-facing paper is in `for-eric/`, with an identical checkpoint in `for-eric-paper/`.

- [19-page paper](for-eric/report/binary_mixture_report.pdf)
- [Offline HTML](for-eric/report/binary_mixture_report.html)
- [Editable LaTeX manuscript](for-eric/report/binary_mixture_report.tex)
- [Complete package ZIP](deliverables/eric-science-v2.zip)
- [Package contents and reproduction](for-eric/README.md)

Complete: Times New Roman body, STIX mathematics, a 14-figure narrative with accompanying equations and interpretation, and matching numbering for the separate figures. All 19 PDF pages were reviewed; browser checks pass. All eight CSV files and the numerical engine remain byte-for-byte unchanged from science v1. There are 30 numbered equation groups and 69 mathematical lines, including the 64 preserved lines and five added coordinate/comparison identities.

The editable TeX manuscript was generated from the same content but not compiled with a TeX engine here. The delivered PDF and HTML are checked.

The prior science edition is preserved in `for-eric-science-v1/`; the internal reference package and original sources remain unchanged. To continue presentation work, use `for-eric/reproducibility/build_report.py`. The figure order is now contact statistics, free energies, phase diagrams, temperature scales, components, slopes, tails, topology and comparisons. Use only approved research material. No model physics was changed and nothing has been sent to Eric.


## Undergraduate companion

A separate teaching edition is complete in `for-undergrads/`; start with its `index.html`. It retains the Eric report’s notation, equations, plots and data while developing the concepts step by step. Its own CONTINUE_HERE.md records completion and reproduction paths.
