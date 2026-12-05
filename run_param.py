"""Execute slab.ipynb or thin-wall.ipynb with modified entries of its "Global Variables" cell.

Usage:  python3 run_param.py <slab|thin-wall> <output.ipynb> [name=value ...]

Each name=value replaces the line "name = ..." of the "Global Variables" cell, e.g.
    python3 run_param.py slab out.ipynb rho0=25.0 R=0.1 mu=1.0 M=1.0 PAPER=False
For thin-wall, the argument CANNEX=1 selects the CANNEX benchmark (it uncomments the CANNEX line).
The executed notebook is written to <output.ipynb>, also if the run stops early.
"""
import nbformat, sys, re, time
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

which, out, *kv = sys.argv[1:]
nb = nbformat.read(f"{which}.ipynb", as_version=4)
for c in nb.cells:
    if c.cell_type == "code" and c.source.startswith("# Global Variables"):
        src = c.source
        for item in kv:
            k, v = item.split("=", 1)
            if k == "CANNEX":
                src = src.replace("# CANNEX = dict(", "CANNEX = dict(")
                continue
            pat = re.compile(rf"^{k} = .*$", re.M)
            assert pat.search(src), f"no entry '{k} = ...' in the Global Variables cell"
            src = pat.sub(f"{k} = {v}", src, count=1)
        c.source = src
        break
t = time.time()
client = NotebookClient(nb, timeout=3500, kernel_name="python3", resources={"metadata": {"path": "."}})
try:
    client.execute()
except CellExecutionError as e:
    if e.ename != "SystemExit":           # PAPER = False or EXPLORE = False stop the run deliberately
        raise
    print("stopped:", e.evalue)
finally:
    nbformat.write(nb, out)
    print(f"wrote {out} ({time.time() - t:.0f} s)")
    for i, c in enumerate(nb.cells):
        if c.cell_type != "code":
            continue
        for o in c.get("outputs", []):
            if o.output_type == "error" and o.ename != "SystemExit":
                print(f"[{i}] ERROR", o.ename, o.evalue[:2000])
