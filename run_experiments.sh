#!/usr/bin/env bash
set -euo pipefail

GEM5_BIN=${GEM5_BIN:-build/X86/gem5.opt}
CONFIG=${CONFIG:-configs/run_minor_tlp.py}
WORKLOAD=${WORKLOAD:-./bin/daxpy_omp}
CPU_CLOCK=${CPU_CLOCK:-2GHz}
OPTIONS=${OPTIONS:-"1000000 2.0"}

mkdir -p results

THREADS_LIST=(1 2 4 8)
CONFIG_LABELS=(C1 C2 C3 C4 C5 C6)

cat <<MSG
Before running this script, edit gem5's FloatSimdFU for the desired configuration,
rebuild gem5, then set CURRENT_CFG to one of: C1 C2 C3 C4 C5 C6
MSG

CURRENT_CFG=${CURRENT_CFG:-C3}

for t in "${THREADS_LIST[@]}"; do
  OUTDIR="results/${CURRENT_CFG}_threads_${t}"
  mkdir -p "$OUTDIR"

  "$GEM5_BIN" \
    --outdir="$OUTDIR" \
    "$CONFIG" \
    --cmd="$WORKLOAD" \
    --options="$OPTIONS" \
    --num-cpus="$t" \
    --threads="$t" \
    --cpu-clock="$CPU_CLOCK"
done

echo "Runs completed for configuration ${CURRENT_CFG}."
