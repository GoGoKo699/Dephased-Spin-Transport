# Finite-system checks

Use Python 3.10 or later with NumPy 1.24 or later. From this directory, run

```sh
python3 run_all.py
```

The script runs deterministic checks and compares 13 cases with [expected.json](expected.json). It exits with a nonzero status on failure. A normal run writes no files. The reference stores 12 significant digits. The comparisons allow absolute error 2e−10 plus relative error 2e−8 for differences in floating-point linear algebra. To replace the reference after reviewing an intentional change, run `python3 run_all.py --refresh`. This command still runs all analytic checks.

## Spin systems

The script constructs the full Lindblad generator on two to four sites. Site zero is the least significant occupation bit. It replaces one stationary equation with unit trace, solves the linear system, and checks the residual against all original equations. It also checks Hermiticity, strict positivity, continuity and the stationary current equation on every edge.

The two dimers test the exact resistance with and without detuning. A chain and three triangles distinguish a weak bridge from a weak bypass, compare two magnetic fluxes and test invariance under a change of local phase. A four-site system includes all six edges and a three-site diagonal interaction.

The spin references record the current, resistance, network resistance including both contacts, and entropy production. The script computes the entropy balance separately from the dephasing and reservoir generators. The remaining quantities are

| Field | Meaning |
| --- | --- |
| `D` | Mean number of differing occupation bits, weighted by the squared entries of the positive square root of the state |
| `pair_sum` | Sum of squared pair overlaps over all unordered site pairs |
| `flow` | Sum of squared edge currents divided by their conductances |
| `gradient` | Sum of squared occupation differences multiplied by their conductances |

The script checks the pair and entropy bounds and both energy estimates before adding the contact terms for the Thomson and Dirichlet inequalities.

## Power networks

For each size, the script reflects a cycle of length twice the endpoint separation onto the interval, adding parallel conductances. Each original conductance is distance raised to the power −2α. The script compares opposite-site resistance from the cycle Laplacian, the odd Fourier modes and the folded Laplacian. It verifies the factor-four comparison with the interval for individual conductances and endpoint resistance.

The finite cases check formulas and normalizations. They cannot establish asymptotic scaling.
