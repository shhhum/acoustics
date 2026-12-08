#!/bin/sh
# One variable at a time. S0 = harness control (study values; must equal geomfix part1_out P / P-pos).
cd "$(dirname "$0")"; PY="uv run --with numpy --with scipy python3"
run() { tag=$1; shift; env TAG=$tag "$@" $PY part1_exact.py > out/part1_$tag.txt; env TAG=$tag "$@" $PY decay_exact.py > out/decay_$tag.txt; }
run S0_study      ROOM_LX=6.2  ROOM_LY=5.8  OPEN_C=2.8
run S1_dims       ROOM_LX=6.24 ROOM_LY=5.81 OPEN_C=2.8
run S2_dims_open  ROOM_LX=6.24 ROOM_LY=5.81 OPEN_C=3.39
run S3_open_only  ROOM_LX=6.2  ROOM_LY=5.8  OPEN_C=3.39
# sensitivity: a much more open doorway (beta_ap 0.5 instead of 0.12), exact dims, opening 2.8 vs 3.39
run X1_bap05_open280 ROOM_LX=6.24 ROOM_LY=5.81 OPEN_C=2.8  BETA_AP=0.5
run X2_bap05_open339 ROOM_LX=6.24 ROOM_LY=5.81 OPEN_C=3.39 BETA_AP=0.5
