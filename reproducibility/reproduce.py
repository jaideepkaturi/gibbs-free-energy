#!/usr/bin/env python3
"""Rebuild generated files in this package; preserve source photographs."""
import os,subprocess,sys
from pathlib import Path
here=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(here/'.matplotlib-cache'))
steps=[['build_assets.py']+(['--from-csv'] if '--from-csv' in sys.argv else []),['validate.py'],['validate_slopes.py'],['add_components_figure.py'],['build_report.py']]
for step in steps:subprocess.run([sys.executable,str(here/step[0]),*step[1:]],check=True)
print('Rebuilt data/figures/report. Browser validation: node check_widget.cjs')
