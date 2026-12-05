#!/bin/bash
# Recomputes all data behind the paper and regenerates figures 1-4, 6-10 and tables 1-3. Run from this directory.
set -e
mkdir -p ../figures
python3 run_param.py slab slab_run.ipynb "RECOMPUTE=True" "FIG_DIR='../figures'"
