# Code for 'Quantum corrections to symmetron fifth forces for planar sources'

* `slab.ipynb` generates **all figures and tables of the paper**. It is organised in four parts:
  1. *Slab solver*: classical profile, Heun/Legendre modes, spectrum, Green's function, renormalised tadpole (vacuum and density pseudo-counterterms), one-loop mean field, connected contribution, and the reparametrisation to fixed physical parameters. Everything is a function of a background object, and `solve_slab(rho0_tilde, X, alpha)` runs the whole pipeline. Each step is demonstrated, with cross-checks, for the parameters in the "Global Variables" cell (rho0_tilde = 5.04, mu R = 1, alpha = 0.5).
  2. *Thin-wall solver*: imports the code cells tagged `solver` from `thin-wall.ipynb` (`solve_thin_wall`, `relative_corrections`, units), so that both geometries use exactly the code of their own notebooks.
  3. *Paper figures and tables*: runs the CANNEX benchmark (infinite thickness), the thin-wall sources at rho0_tilde = 25 and 1.25, and the 13 slabs of section 5.6. Writes figures 1-4 and 6-10 to `FIG_DIR` (figure 5 is TikZ in main.tex), prints tables 1-3 in LaTeX (also saved in `DATA_DIR`), and prints the numbers quoted in the text.
  4. *Further checks*: branches with and without the density counterterm and their cutoff dependence, the product form of the mean-field force, the non-linearised one-loop solve, and the zero-dimensional check of the connected term.
* `thin-wall.ipynb`: the same calculation for a source of infinite thickness (the planar limit of ref. [31]), in closed form on both sides of the surface. Run on its own, it demonstrates each step for rho0_tilde = 25, alpha = 0.5 and reproduces the result of ref. [31]; uncomment the `CANNEX = dict(...)` line in its parameter cell for the CANNEX benchmark.
* `paper_data/`: cached solver results (.npz) used by Part III, so that the figures are regenerated in about a minute. Set `RECOMPUTE = True` in the "Global Variables" cell (or delete the folder) to recompute them from scratch, which takes about 4 minutes on two cores.
* `reproduce.sh`: executes `slab.ipynb` from scratch (RECOMPUTE = True) and writes the figures to `../figures`; the executed copy is saved as `slab_run.ipynb`.
* `run_param.py`: runs either notebook with modified entries of its "Global Variables" cell, e.g. `python3 run_param.py slab out.ipynb rho0=25.0 R=0.1 mu=1.0 M=1.0`.

Requirements: numpy, scipy, matplotlib, joblib, mpmath, nbformat and nbclient (for the scripts). Both notebooks are provided executed.
