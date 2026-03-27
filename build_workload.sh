#!/usr/bin/env bash
set -euo pipefail

mkdir -p bin

gcc -O2 -fopenmp src/daxpy_omp.c -o bin/daxpy_omp

echo "Built workload at bin/daxpy_omp"
