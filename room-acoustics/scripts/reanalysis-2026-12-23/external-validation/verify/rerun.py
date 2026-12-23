"""Re-run the auditor's scripts with outputs redirected to verify/rerun, so nothing of theirs is overwritten."""
import sys, runpy
from pathlib import Path
D=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(D))
import common
common.OUT=common.OUT/"verify"/"rerun"; common.OUT.mkdir(parents=True,exist_ok=True)
runpy.run_path(str(D/sys.argv[1]),run_name="__main__")
