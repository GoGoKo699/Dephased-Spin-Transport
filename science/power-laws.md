# Where the logarithm comes from

Consider $`N=n+1`$ spins at $`0,\ldots,n`$. The terminals are the two ends. For constants $`0\lt c_0\le c_1`$ independent of size, assume

```math
c_0 r^{-\alpha}\le |t_{xy}|\le c_1 r^{-\alpha},
\qquad r=|x-y|,\qquad \alpha\gt1 .
```

Keep the positive rates and the two distinct interior reservoir occupations fixed. Assume a uniform bound on the energy change per exchange. The exchange phases and the diagonal potential can vary with size. Write $`f\asymp g`$ for comparison in both directions by positive constants independent of size.

**Interval law.** The stationary two-terminal resistance satisfies

```math
R\asymp
\begin{cases}
N^{2\alpha-2} & 1\lt\alpha\lt3/2,\\
N/\log N & \alpha=3/2,\\
N & \alpha\gt3/2 .
\end{cases}
```

Since $`B\le 2c_1\sum_{r\ge1}r^{-\alpha}`$ is uniformly bounded, the [resistance theorem](resistance.md) applies. Its spin conductances are comparable to $`r^{-s}`$ with $`s=2\alpha\gt2`$. Comparing the energy of every trial voltage compares the effective resistances up to fixed factors. It remains to solve this pure power network on the interval. Its resistance grows without bound, so adding two fixed contact resistances will preserve the result.

## Folding a cycle

Give the cycle of length $`2n`$ conductances equal to cyclic distance raised to $`-s`$. Compare opposite terminals $`0,n`$. Reflection fixes both. Averaging a voltage with its reflection cannot increase energy by convexity, so the Dirichlet minimum can be taken among reflected profiles. These are exactly the lifts of interval profiles under

```math
j\longmapsto\min(j,2n-j).
```

Two interval sites have at most four pairs of lifts. The cyclic distance of every lift pair is at least the interval distance, and the first arc realizes equality. Pairs folded onto a single site cost no energy. Thus the lifted energy is between one and four times the interval energy. At unit voltage the minima are conductances. Inverting gives

```math
R_{\rm cyc}\le R_{\rm int}\le4 R_{\rm cyc}.
```

No translation symmetry was imposed on the physical chain. We used the cycle only after the quantum and classical comparisons.

## The low frequencies

In the orthonormal Fourier basis the cycle Laplacian has nonconstant eigenvalues, for $`1\le k\le 2n-1`$,

```math
\lambda_k=2\sum_{r=1}^{n-1}
\frac{1-\cos(\pi kr/n)}{r^s}
+\frac{1-(-1)^k}{n^s}.
```

The antipodal neighbor occurs once. The unit source minus unit drain has squared Fourier coefficient $`4/(2n)`$ on odd modes and zero on even modes. Solving the Laplacian on the orthogonal complement of the constants therefore gives

```math
R_{\rm cyc}=\frac{2}{n}
\sum_{\substack{1\le k\le 2n-1\\ k\ {\rm odd}}}\lambda_k^{-1}.
```

By reflection take $`1\le k\le n`$ and put $`q=k/n`$. For $`r\le 1/q`$, the ratio of $`1-\cos(\pi qr)`$ to $`(qr)^2`$ stays between positive constants. Beyond that range the tail is at most a constant times $`q^{s-1}`$. The first range includes the antipodal term once if $`k=1`$. Consequently

```math
\lambda_k\asymp q^2\sum_{r\le 1/q}r^{2-s}
\asymp
\begin{cases}
q^{s-1} & 2\lt s\lt3,\\
q^2\log(e/q) & s=3,\\
q^2 & s\gt3 .
\end{cases}
```

The tail fits each upper bound. At the critical exponent each range of distances from $`r`$ to $`2r`$ below the wavelength contributes comparable weight. This is the [known logarithmic singularity](../references/RELATED_WORK.md) of the inverse-cube kernel.

## Summing the resistance

For $`2\lt s\lt3`$, the first odd mode gives order $`n^{s-2}`$. The remaining modes change only the constant because $`\sum_{k\ge1}k^{1-s}`$ converges. For $`s\gt3`$, the corresponding sum is controlled by $`\sum_{k\ge1}k^{-2}`$ and the answer is of order $`n`$.

At $`s=3`$ the odd-mode sum is comparable to

```math
n\sum_{\substack{1\le k\le n\\ k\ {\rm odd}}}
\frac{1}{k^2\log(en/k)} .
```

The first mode gives the lower bound $`n/\log(en)`$. Up to $`\sqrt n`$ the logarithm is at least half of $`\log(en)`$. Above $`\sqrt n`$ dropping the logarithm gives a tail of order at most $`\sqrt n`$. This proves the matching upper bound and the interval law.

This conclusion fixes the order of the steady current for each fixed bias. A space-time scaling limit, a limiting prefactor, and the behavior of a joint limit with vanishing dephasing require separate arguments.

For a single killing site and an unconstrained far end, the [mixed-boundary calculation](critical-interval.md) uses the same folding estimate to identify the low spectrum of the inverse-cube form.

[Next · Examples and limits](examples.md) · [Overview](../README.md)
