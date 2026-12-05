[![DOI](https://zenodo.org/badge/github/1485002067.svg)](https://doi.org/10.5281/zenodo.24871950)
# Code for *Quantum corrections to symmetron fifth forces for planar sources*
This repository contains the code for

> P. Millington and M. Udemba, *Quantum corrections to symmetron fifth forces for planar sources*, [arXiv:2606.28423](https://arxiv.org/abs/2606.28423).

The paper computes the one-loop corrections to the symmetron field and fifth force around a planar source (a slab of finite thickness), including the connected contribution to the force on a test particle and the renormalisation of the matter coupling. The two notebooks reproduce **all of the figures and tables of the paper**, and the numbers quoted in its text. Equation, section, figure and table numbers in the notebooks refer to the revised version of the paper.

## Contents

| File | Description |
| --- | --- |
| `slab.ipynb` | The slab of finite thickness, and the paper's figures and tables (see below). |
| `thin-wall.ipynb` | The source of infinite thickness (section 5.2 of the paper), for which everything is in closed form. This is the planar limit of our earlier work on spherical sources, ref. [37] of the paper ([arXiv:2508.16726](https://arxiv.org/abs/2508.16726)). |
| `paper_data/` | Cached solver results (`.npz`) for the runs behind the paper, and the LaTeX bodies of tables 1–3. |
| `reproduce.sh` | Recomputes everything from scratch and regenerates the figures and tables. |
| `run_param.py` | Executes either notebook with modified entries of its "Global Variables" cell. |
| `requirements.txt` | Python dependencies. |

Both notebooks are provided executed, so their outputs can be read on GitHub without running anything.

### `slab.ipynb`

The notebook is organised in four parts.

1. **Slab solver.** The classical profile (in closed form, in terms of Jacobi elliptic functions), the fluctuation modes (Heun functions inside the source and associated Legendre functions outside), the discrete spectrum, the Green's function, the renormalised tadpole (vacuum and density pseudo-counterterms), the one-loop mean field, the connected contribution and the reparametrisation to fixed physical parameters. Everything is a function of a background object, and `solve_slab(rho0_tilde, X, alpha)` runs the whole pipeline. Each step is demonstrated, with cross-checks, for the parameters in the "Global Variables" cell (`rho0_tilde = 5.04`, `mu R = 1`, `alpha = 0.5`).
2. **Thin-wall solver.** Imports the code cells tagged `solver` from `thin-wall.ipynb` (`solve_thin_wall`, `relative_corrections` and the unit conversions), so that both geometries use exactly the code of their own notebooks.
3. **Paper figures and tables.** Runs the CANNEX benchmark (for which the source is effectively of infinite thickness), the sources of infinite thickness with `rho0_tilde = 25` and `1.25`, and the 13 slabs of section 6.3. It writes figures 1–4 and 6–10 to `FIG_DIR` (figure 5 is a diagram drawn in the paper itself), prints the LaTeX bodies of tables 1–3 (also saved in `DATA_DIR`), and prints the numbers quoted in the text.
4. **Further checks.** The cutoff dependence with and without the density counterterm (branches A and B), the product form of the mean-field force used in ref. [37], the non-linearised one-loop solve, and a zero-dimensional check that the connected term is not double-counted.

### `thin-wall.ipynb`

The same calculation for a source that fills the half-space, in closed form on both sides of the surface. Run on its own, it demonstrates each step for `rho0_tilde = 25` and `alpha = 0.5`, and reproduces the result of ref. [37]. To run it for the CANNEX benchmark instead, uncomment the `CANNEX = dict(...)` line in its "Global Variables" cell.

## Quick start

```bash
pip install -r requirements.txt
jupyter lab slab.ipynb        # then "Run All Cells"
```

With the cached results in `paper_data/`, a complete run of `slab.ipynb` takes about a minute. The figures are written to `figures/`:

| Paper | File |
| --- | --- |
| Figure 1 | `fig1_classical.pdf` |
| Figure 2 | `fig2_potential.pdf` |
| Figures 3 and 4 | `fig3_wronskian.pdf`, `fig4_modes.pdf` |
| Figures 6–9 | `fig6_tadpole.pdf`, `fig7_profiles.pdf`, `fig8_force.pdf`, `fig9_relative.pdf` |
| Figure 10 | `fig10_thickness.pdf` |

Tables 1–3 are printed in the "Table" cells of Part III and saved as `paper_data/table*.tex`.

The switches in the "Global Variables" cell of `slab.ipynb` are:

* `RECOMPUTE = True` recomputes the cached results in `DATA_DIR` (or delete the folder);
* `PAPER = False` stops the run after Part II, and `EXPLORE = False` stops it after Part III;
* `FIG_DIR` and `DATA_DIR` set the output folders, and `N_JOBS` the number of parallel workers.

## Reproducing everything from scratch

```bash
./reproduce.sh
```

This executes `slab.ipynb` with `RECOMPUTE = True`, which recomputes every result in `paper_data/` and regenerates the figures in `figures/` and the tables. It takes a few minutes on a laptop with two cores. The executed copy is saved as `slab_run.ipynb`.

## Running with other parameters

`run_param.py` executes a notebook with modified entries of its "Global Variables" cell and saves the executed copy:

```bash
# the demonstration of Parts I and IV for a slab with rho0_tilde = 25 and mu R = 0.1
python3 run_param.py slab out.ipynb rho0=25.0 R=0.1 mu=1.0 M=1.0 PAPER=False
# the source of infinite thickness for the CANNEX benchmark
python3 run_param.py thin-wall out.ipynb CANNEX=1
```

The solvers can also be called directly from either notebook: `solve_slab(rho0_tilde, X, alpha)` and `solve_thin_wall(rho0_tilde, alpha)` return the results per unit coupling, and `relative_corrections` converts either into the relative corrections to the force.

## Conventions

The notebooks work in units of $\mu$, with $x = \mu r$, $X = \mu R$ (where $R$ is the half-thickness of the slab), $\chi = \phi/v$ and $v = \mu/\sqrt{\lambda}$. Some symbols differ from those in the paper.

| Notebook | Paper |
| --- | --- |
| `alpha` | self-coupling $\lambda$ |
| `rho0_tilde` | $\varrho = \rho_0/(\mu^2 M^2)$ |
| `X` | $\mu R$ |
| `kappa` | $m_{\rm in}/\mu = \sqrt{\varrho - 1}$ |

"Branch B" includes the density counterterm of the paper (eqs. 5.20–5.28) and is used for all of the paper's results; "branch A" omits it, as in ref. [37], and is shown in Part IV for comparison.

## Requirements

Python 3 with NumPy (2.0 or later), SciPy, Matplotlib, joblib and mpmath; nbformat, nbclient and ipykernel are needed to import the thin-wall solver and to run the scripts. The code has been tested with Python 3.13, NumPy 2.5, SciPy 1.18 and Matplotlib 3.11.

## Citation

If you use this code, please cite the paper:

```bibtex
@article{Millington:2026planar,
    author        = "Millington, Peter and Udemba, Michael",
    title         = "{Quantum corrections to symmetron fifth forces for planar sources}",
    eprint        = "2606.28423",
    archivePrefix = "arXiv",
    primaryClass  = "gr-qc",
    year          = "2026"
}
```
