# Numerical resolution audit — WM-1, v4

The scientific potentials and 69 existing mathematical lines are unchanged. Three mathematical lines add explicit numerical evaluation/interpolation rules.

## Corrected issues

1. Sparse temperature samples and tiny scatter markers made smooth phase branches appear interrupted. Adaptive temperatures and event-separated curves now represent all accepted branches.
2. A residual-only tangent test admitted inaccurate endpoint positions in very flat near-critical potentials. Position-converged 50-digit Newton polishing plus independent 75-digit verification replaces that test. Of the previously accepted endpoints compared, 59 change by more than 1e-8 in x; the largest correction is 0.000199933333 at MF 299.99 K. The corrected smaller endpoint is 0.495000066667048, consistent with the independent analytic MF equation.
3. Near a three-phase event, a sampled hull could suggest the wrong number of gaps or overlapping tangents. Reinserted polished endpoints and global support checks rebuild that hull until the accepted topology is consistent. Tests bracket every stored triple event and compare doubled seed grids.
4. Component curves now include phase endpoints explicitly, preserving physical corners rather than interpolating across them. Midpoint checks refine the common composition grid.

## Validation

All 15 resolution checks pass. There are 25 selected near-event doubled-grid cases with unchanged gap counts and no endpoint difference at exported double precision; this is not a claim of exact zero mathematical error. Seventy near-event slopes agree with independent 60-digit scalar differentiation to 8.47e-9 in scaled dx/dr. Across 574 independent branch midpoint probes, maximum errors are 2.33e-5 in x, 2.24e-4 in logit, and 0.001074 in scaled dT/du. Fifty full component snapshots have maximum scaled midpoint discrepancy 1.899e-5. Figure 1's separate logit-ratio check has maximum absolute discrepancy 2.029e-5.

The existing 42-test scalar/thermodynamic suite, three smooth-branch slope tests and browser fixtures are rerun separately. JSON/CSV files store exact cases, tolerances and outcomes. Run `python3 validate_sampling.py` from `reproducibility/` after installing `requirements.txt`; `python3 reproduce.py` recalculates data, while `--from-csv` redraws supplied results.

## Limits stated in the figures and paper

- The phase domain ends at x=1e-10 and 1-1e-10. There are 598 sampled cutoff-limited intervals; none is silently treated as complete miscibility. The data dictionary gives the affected temperature ranges.
- Every uncensored endpoint passes refinement in this release. This does not certify arbitrarily narrow unseen gaps: seed detection and global support remain finite numerical searches.
- Temperature traces approach events to Δr=1e-7, with solved event markers supplied separately. Curves are not connected across critical or three-phase events.
- Detached upper branches of Figure 7 are the smaller endpoints of A-rich gaps. Their existence and branch changes are physical predictions of WM-1; they are not missing data.
- Equilibrium h and s can have real corners at phase boundaries. Exact three-phase fractions are not uniquely fixed by the overall composition alone.
- Figure 10 panel (b) displays only ±150 K; complete slope values remain in CSV. Derivatives at exact singular events are excluded.
- The live explorer remains a 65-temperature/999-composition approximation and is labeled accordingly, including downloads.

No source photographs are included in this release.
