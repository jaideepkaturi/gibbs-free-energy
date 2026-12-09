# Sampling audit completed — 8 December 2026

Current Eric-facing release: `for-eric/` and identical `for-eric-paper/`; complete package `deliverables/eric-science-v4.zip`. Previous versions are retained as archives; the preceding local folder is `for-eric-science-v3/`.

- 28-page paper, 14 figure families, 12 CSV tables, offline explorer.
- Unchanged WM-1 scientific potentials; all 69 existing mathematical lines retained, with three new numerical-rule lines.
- High-precision tangent positions, adaptive temperature/composition sampling, and rebuilt hulls near phase mergers correct the sampling/refinement artifacts.
- Explicit sampling notes in every caption and a detailed methods/audit table. Cutoff-limited component averages are dotted; phase curves are separated at events.
- 6,429 model/temperature states; 13,882 binodal endpoints; 16,660 spinodal records; 112,550 component rows. All uncensored phase endpoints pass refinement; 598 sampled cutoff-limited intervals remain flagged.
- 42 core checks, 3 slope checks, 15 resolution checks, 135 browser scalar comparisons and 6 topology fixtures pass. All pages/figures reviewed; 11 report and 9 widget browser checks pass.
- The interactive widget remains a coarser live-grid calculation, now explicitly labeled in the interface and exports.

See `for-eric/NUMERICAL_RESOLUTION.md` for corrections and remaining limits, and `for-eric/reproducibility/sampling_validation.json` for exact errors/tolerances. Rebuild from `for-eric/reproducibility/` with `python3 reproduce.py --from-csv`; omit the flag to recalculate the adaptive production data. Install `requirements.txt`, including mpmath, first.

The undergraduate guide and older internal reports retain their earlier numerical editions. Use the current Eric release for corrected numerical comparisons. Model concepts remain the same.

Only supplied/approved research material was used. No new physics or references were introduced. Original photos remain untouched and excluded from GitHub. Nothing has been sent to Eric.
