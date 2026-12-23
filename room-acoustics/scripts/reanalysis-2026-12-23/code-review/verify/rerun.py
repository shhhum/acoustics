"""Re-run the auditor's scripts 02-05 with outputs redirected (argv: script, redirected OUT) so their files are not overwritten."""
import sys, runpy, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import common; common.OUT = pathlib.Path(sys.argv[2])
p = pathlib.Path(__file__).resolve().parents[1]/sys.argv[1]
sys.argv = [str(p)]; runpy.run_path(str(p), run_name="__main__")
