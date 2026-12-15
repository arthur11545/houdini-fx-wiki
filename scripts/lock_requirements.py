"""Freeze the active virtual environment without shell encoding differences."""
from pathlib import Path
import subprocess
import sys

result = subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True, check=True)
Path('requirements.txt').write_text(result.stdout, encoding='utf-8', newline='\n')
print('Wrote requirements.txt')
