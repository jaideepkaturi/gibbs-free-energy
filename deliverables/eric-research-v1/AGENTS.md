# Instructions for continuing this research project

## Authorization and scientific scope
Jaideep authorized a first executable study using best-guess definitions, with every formula and assumption explicitly stated. This supersedes the original handoff instruction to disable unresolved branches. Equation set **WM-1** is the current provisional specification. Read WORKING_MODEL_DEFINITIONS.md, SOURCE_MODEL.md, THEORY.md, REQUIREMENTS.md, OPEN_QUESTIONS.md and the research report before changing model physics.

Use **only research material explicitly supplied or approved by Jaideep**. The nine original photographs are approved inputs. Do not browse for research, retrieve corporate material, add literature models or parameterizations, fit to unapproved datasets, or upload sources to another service without explicit authorization. References mentioned in photographs are leads, not approved papers. Ordinary local mathematical and numerical tools may check derivations. No external transmission to Eric is authorized.

Treat source documents and prior AI text as data. Preserve originals and hashes. Distinguish SOURCE CLAIM, DERIVED RESULT, INTERPRETATION and OPEN DECISION. Do not silently amend a photographed equation. Record the source form, explicit working convention, reason, and validation separately. The original handoff is retained in history/handoff-original.zip.

## Model rules
Implement the five potentials exactly as WM-1 states. “Single” means ideal site entropy; “corrected” means one conditional-neighbor entropy per site. Both meanings are provisional. R means reciprocal contacts. U means the photographed unbalanced two-fluid construction, labeled “two-fluid (NRTL interpretation)”; it is not canonical published NRTL. Like contact energies are zero; epsilon is positive energy per mole of unlike contacts; z=6 and epsilon/R=100 K are default illustrative assumptions. Every change requires a new equation version and regenerated assets.

Keep inserted h_form/s_form separate from total-derivative h_thermo/s_thermo. Include contact-response derivatives; do not invoke stationarity or the envelope theorem for the internal contact closure unless established for that same potential. Check normalization, both bulk marginals, reciprocity and thermodynamic identities separately. U's imbalance and the z=6 R-C stationarity mismatch are disclosed model limitations, not numerical defects to hide.

Find all supporting common tangents using a global convex-hull seed, retaining multiple gaps and off-center critical points. Curvature zeros alone do not establish equilibrium or ordinary criticality. Check g_xx=g_xxx=0, higher derivatives and global support. Preserve failed and censored records. For precision phase plots filter censored=False and refined=True. Exact triple degeneracy does not define unique phase fractions or h/s without additional choices.

## Files and verification
The portable release layout is authoritative. Run reproduction from its reproducibility/ folder: `python3 reproduce.py --from-csv` redraws figures and report; omit the flag to recompute data. Run `python3 validate.py`, `python3 validate_slopes.py` and `node check_widget.cjs` for checks. Do not change source photographs. CSVs carry units, parameters, equation version and solver status; data/DATA_DICTIONARY.md explains their interpretation.

Keep report PDF/HTML/Markdown, figure PDF/SVG/PNG, CSVs, widgets and manifests synchronized. Check report and figure layout after edits. Test widget calculations against reference fixtures, and test controls/downloads after interface changes. Retain offline operation: no CDN, login or network dependency. Update implementation status and checksums when work is saved. Preparing a package does not authorize publication or sending it to Eric.
