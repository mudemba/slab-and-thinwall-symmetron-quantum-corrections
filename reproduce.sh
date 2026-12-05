#!/bin/bash
# Recomputes all of the data behind the paper (paper_data/) and regenerates figures 1-4 and 6-10 (figures/)
# and tables 1-3 (printed in the notebook and saved in paper_data/). The executed notebook is saved as slab_run.ipynb.
set -e
cd "$(dirname "$0")"
python3 run_param.py slab slab_run.ipynb "RECOMPUTE=True"
