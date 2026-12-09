#!/usr/bin/env python3
"""Regenerate numerical results, scientific figures and the report for WM-1."""
from pathlib import Path
import os,subprocess,sys
here=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(here/'.matplotlib-cache'))
steps=([['refine_sampling.py']] if '--from-csv' not in sys.argv else [])
for step in steps+[['build_assets.py','--from-csv'],['validate_sampling.py'],['validate.py'],['validate_slopes.py'],['add_components_figure.py'],['build_report.py'],['update_widget_equations.py']]:
 subprocess.run([sys.executable,str(here/step[0]),*step[1:]],check=True)
print('Rebuilt report, figures and scientific checks for WM-1.')
