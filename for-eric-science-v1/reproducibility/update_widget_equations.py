"""Refresh embedded vector equations after regenerating the scientific report."""
from pathlib import Path
import json
here=Path(__file__).resolve().parent;p=here.parent/'widgets/index.html';s=p.read_text()
a=s.index('const MATH=');b=s.index('\nfunction renderEquations()',a)
s=s[:a]+'const MATH='+json.dumps(json.loads((here/'equation_groups.json').read_text()))+';'+s[b:]
p.write_text(s)
print('Embedded widget equations refreshed.')
