#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

int main(int argc, char *argv[]) {
    long N = 1000000;
    double a = 2.0;

    if (argc > 1) {
        N = atol(argv[1]);
    }
    if (argc > 2) {
        a = atof(argv[2]);
    }

    double *x = (double *)malloc(N * sizeof(double));
    double *y = (double *)malloc(N * sizeof(double));
    if (!x || !y) {
        fprintf(stderr, "Memory allocation failed\n");
        return 1;
    }

    #pragma omp parallel for
    for (long i = 0; i < N; i++) {
        x[i] = 1.0;
        y[i] = 2.0;
    }

    double start = omp_get_wtime();

    #pragma omp parallel for
    for (long i = 0; i < N; i++) {
        y[i] = a * x[i] + y[i];
    }

    double end = omp_get_wtime();

    // Reduction to prevent aggressive dead-code elimination in native testing
    double checksum = 0.0;
    #pragma omp parallel for reduction(+:checksum)
    for (long i = 0; i < N; i++) {
        checksum += y[i];
    }

    printf("N=%ld a=%f checksum=%f elapsed=%f seconds\n", N, a, checksum, end - start);

    free(x);
    free(y);
    return 0;
}
