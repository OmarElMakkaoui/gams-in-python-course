"""Run every solution (with its setup) and its test natively, as a quick check.

Usage: python scripts/check_exercises.py [prefix]   e.g. prefix 03_ to check chapter 3 only.
Needs: pip install pygam pandas matplotlib scipy
"""
import ast, os, sys, io, warnings, time
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EX = ROOT / "exercises"
os.chdir(ROOT / "static" / "assets")
sys.path.insert(0, str(ROOT / "static" / "assets"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
warnings.filterwarnings("ignore")

class Fail(Exception):
    pass

def check(cond, msg):
    if not cond:
        raise Fail(msg)

prefix = sys.argv[1] if len(sys.argv) > 1 else ""
bad = 0
for sol in sorted(EX.glob("solution_%s*.py" % prefix)):
    cid = sol.stem[len("solution_"):]
    ns = {"__name__": "__main__"}
    code = sol.read_text()
    t0 = time.time()
    try:
        with redirect_stdout(io.StringIO()):
            setup = EX / ("setup_%s.py" % cid)
            if setup.exists():
                exec(setup.read_text(), ns)
            exec(compile(code, str(sol), "exec"), ns)
            test = EX / ("test_%s.py" % cid)
            if test.exists():
                ns.update(check=check, __code__=code)
                exec(test.read_text(), ns)
        status = "ok"
    except Fail as e:
        status = "TEST FAILED: %s" % e; bad += 1
    except Exception as e:
        status = "ERROR: %s: %s" % (type(e).__name__, e); bad += 1
    nfig = len(plt.get_fignums()); plt.close("all")
    has_ex = (EX / ("exc_%s.py" % cid)).exists()
    print("%-8s %-5s figs=%d %.1fs %s" % (cid, "" if has_ex else "NOEXC", nfig, time.time() - t0, status))
sys.exit(1 if bad else 0)
