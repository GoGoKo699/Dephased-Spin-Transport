# A critical interval with one absorbing end

The [two-terminal calculation](power-laws.md) detects the logarithm in the resistance. What happens to the same inverse-cube network if particles can leave through just one end? For uniform initial density, we need both the slowest rate and the mass in that mode. Even the constant term after the logarithm affects how many particles remain at time $`2N^2/\pi^2`$.

Here we compute those quantities for two networks and for a static operator obtained by eliminating fermionic coherences. [Noise-Assisted Fermionic Reset](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset) explains how the static estimates enter the time-dependent covariance and the quantum channel error.

## The three operators

Number the sites from 1 to $`N`$. Put $`V=e_{1}e_{1}^*`$ and let $`h`$ be real symmetric with zero diagonal and entries $`h_{ij}=|i-j|^{-3/2}`$ elsewhere. Use the Euclidean norm for site vectors and the Hilbert–Schmidt norm for matrices. Define

```math
Bv=i[h,\mathrm{diag}(v)],\qquad K=V+B^*G^{-1}B.
```

The map $`B`$ sends real vectors to imaginary skew-symmetric matrices. Adjoint signs refer to the real Hilbert spaces of Hermitian matrices with the trace inner product. We also use their complexifications. The symbol $`B`$ here denotes a map, distinct from the hopping bound in the [spin model](model.md).

- **Bare network.** Take $`G=I`$ to get $`K_{\rm b}`$. Each off-diagonal pair occurs twice in the matrix norm, giving

```math
\langle v,K_{\rm b}v\rangle
=|v_1|^2+2\sum_{i\lt j}\frac{|v_i-v_j|^2}{(j-i)^3}.
```

- **Network with contact damping.** For $`K_{\rm c}`$ take $`G=W`$, where $`W`$ multiplies entry $`ij`$ by $`1+(\delta_{i1}+\delta_{j1})/2`$ for $`i\ne j`$. This divides the conductances touching site 1 by $`3/2`$. The unit killing term stays unchanged.
- **Static fermionic operator.** Let $`D X=i[h,X]`$ on real symmetric matrices with zero diagonal. Its values are imaginary skew-symmetric. The zero-frequency Schur complement for unit site dephasing and one unit loss has

```math
G=W+DW^{-1}D^*.
```

Here $`W`$ acts on each of the two off-diagonal spaces by the same multipliers. The last operator $`K`$ need only be self-adjoint and positive. We do not assume it generates a classical walk.

## Mixed boundary spectrum

Set $`x_i=(i-1)/N`$ and $`\sigma=(\log N)/N^2`$ with natural logarithms. For integers $`m\ge0`$ write

```math
k_m=(m+1/2)\pi,\qquad \phi_m(x)=\sqrt2\sin(k_m x),
```

```math
\nu_m=2k_m^2,\qquad \nu=\nu_0=\pi^2/2.
```

The limiting modes vanish at the absorbing end and have zero derivative at the free end. Let $`\mu_j`$ be the eigenvalues of $`K`$ in increasing order, with multiplicity. For each of the three choices above and each fixed $`m`$,

```math
\mu_{m+1}/\sigma\longrightarrow\nu_m.
```

For any unit vectors $`v`$ with $`Q(v)=\langle v,Kv\rangle/\sigma\to\nu`$, the values $`\sqrt N v_i`$ converge uniformly to $`\phi_0(x_i)`$ after a choice of phase. In particular the normalized ground vector $`v^{(1)}`$ contributes the following weight to $`\langle\mathbf 1,e^{-tK}\mathbf 1\rangle/N`$ for the all-ones vector $`\mathbf 1`$.

```math
\frac{|\langle\mathbf 1,v^{(1)}\rangle|^2}{N}
\longrightarrow\left(\int_0^1\phi_0(x)\,dx\right)^2=\frac8{\pi^2}.
```

The first eigenvalue has a more precise expansion, common to all three choices.

```math
N^2\mu_1=\nu\log N+c_*+O(1/\log N),
```

```math
c_*=\nu\gamma_{\rm E}+2\int_0^1\frac{a(y)-a(0)}y\,dy,
```

```math
a(y)=4(1-y)\frac{\sin^2(\pi y/4)}{y^2},\qquad a(0)=\nu/2.
```

Here $`\gamma_{\rm E}`$ is Euler's constant and $`c_*=-2.25138354\ldots`$. For example, at $`t=N^2/\nu`$ the unnormalized sum $`\langle\mathbf 1,e^{-tK}\mathbf 1\rangle`$ tends to $`(8/\pi^2)e^{-c_*/\nu}=1.27916492\ldots`$. All higher modes together contribute at most $`N e^{-t\mu_2}`$, which vanishes since $`\nu_1=9\nu`$.

**General hypothesis.** The proof applies to any self-adjoint $`G`$ with $`cI\le G\le CI`$ for fixed positive constants and the following estimate on each fixed sampled sine $`f_i=\phi_m(x_i)/\sqrt N`$.

```math
\|(G^{-1}-I)Bf\|_2=O_m(N^{-3/2}\log^{3/2} N).
```

The estimate on smooth inputs is essential to this argument. Comparing the forms up to constant factors would leave the leading coefficient undetermined.

## Compactness from the cycle

We adapt the [folding argument](power-laws.md#folding-a-cycle) by duplicating the endpoints. Lift $`g_i=\sqrt N v_i`$ to the cycle of length $`2N`$ in the order

```math
(g_1,\ldots,g_N,g_N,\ldots,g_1).
```

Folding contracts distance and gives at most four lifts of any unordered pair. The inverse-cube energy on the cycle divided by $`2N`$ is thus bounded by a constant times $`\|Bv\|_2^2\le C\sigma Q(v)`$. The pinned site contributes separately through $`V`$.

Use Fourier coefficients averaged over the cycle with frequencies $`-N\lt\ell\le N`$. For each nonzero frequency, sum distances $`r\le N/|\ell|`$ in the cycle multiplier. In that range $`1-\cos(\pi\ell r/N)`$ is bounded below by a constant times $`(\ell r/N)^2`$. Counting the antipodal neighbor once gives a lower bound of order

```math
(\ell/N)^2\log(eN/|\ell|)\ge c\sigma |\ell|^{3/2}.
```

For the inequality use $`\log N/\log(eN/|\ell|)\le 1+\log|\ell|`$. Parseval and Cauchy–Schwarz now give

```math
\sum_{\ell\ne0}|\ell|^{3/2}|\widehat g_\ell|^2\le C Q(v),
```

```math
|g_i-g_j|\le C\sqrt{Q(v)}\,|x_i-x_j|^{1/4}.
```

Indeed, splitting the sum of $`\ell^{-3/2}\min(1,\ell^2 u^2)`$ at $`1/u`$ bounds it by $`C\sqrt u`$. The killing term gives $`|g_1|\le\sqrt{N\sigma Q(v)}`$. Bounded $`Q`$ therefore gives uniformly bounded, equicontinuous linear interpolants, extended constantly from $`x_N`$ to 1. Each subsequential uniform limit vanishes at 0. Its squared integral equals the limit of $`\|v\|^2`$ by Riemann summation.

## What becomes of the coherences?

We verify the general hypothesis. The row sums of $`h`$ are bounded by $`2\sum_{r\ge1}r^{-3/2}`$, so $`D`$ has bounded norm uniformly in $`N`$. Consequently $`I\le G\le CI`$ in all three cases. Put $`Y=Bf`$. The mean value theorem gives

```math
|Y_{ij}|\le C_m N^{-3/2}|i-j|^{-1/2}\quad(i\ne j).
```

For $`W-I`$ only the first row and column matter, giving $`\|(W-I)Y\|_2^2\le C_m N^{-3}\log N`$. To estimate $`D^*Y`$ consider the truncated shift $`S_r e_j=e_{j+r}`$ for $`j+r\le N`$, zero otherwise. The entries of its commutator are

```math
[S_r,Y]_{ij}=Y_{i-r,j}-Y_{i,j+r},
```

with out-of-range entries set to zero. When both entries are in range their endpoints differ by the same translation $`r`$. For separation $`d=|i-r-j|\gt0`$, integrating the second derivative of $`\phi_m`$ bounds the difference of the two sampled increments by $`C_m rd/N^{5/2}`$. Multiplication by $`d^{-3/2}`$ leaves $`C_m r/(N^{5/2}\sqrt d)`$. At zero separation both entries vanish. There are at most $`2N`$ entries per separation. The common support thus costs at most $`C_m r^2 N^{-4}\log N`$ in squared norm.

The unmatched entries occupy at most $`r`$ rows and $`r`$ columns. Each such strip of width one costs at most $`C_m N^{-3}\log N`$ by the entry bound. Combining the two estimates gives

```math
\|[S_r,Y]\|_2\le C_m N^{-3/2}\sqrt{r\log N}.
```

The adjoint shift obeys the same bound. Since $`h=\sum_{r=1}^{N-1}r^{-3/2}(S_r+S_r^*)`$ and $`D^*Y`$ is the off-diagonal projection of $`-i[h,Y]`$,

```math
\|D^*Y\|_2\le\|[h,Y]\|_2
\le C_m N^{-3/2}\log^{3/2}N.
```

Using $`G^{-1}-I=G^{-1}(I-G)`$ proves the hypothesis for the static fermionic operator. The contact case uses only the first row and column estimate. The bare case is immediate.

## Residual of a sampled sine

For every vector $`v`$ we claim the following dual estimate (1).

```math
|\langle v,(K-\nu_m\sigma I)f\rangle|
\le C_m N^{-2}\sqrt{Q(v)}.
```

First take the bare operator in the residual. The pin vanishes on $`f`$. Write $`H_r^{(p)}=\sum_{j=1}^r j^{-p}`$, $`H_r=H_r^{(1)}`$, with empty sums zero. Taylor expansion of the left and right jumps gives entry $`i`$ of $`N^{5/2}(K_{\rm b}-\nu_m\sigma I)f`$ as

```math
\begin{aligned}
&2N\phi_m'(x_i)(H_{i-1}^{(2)}-H_{N-i}^{(2)})\\
&-\phi_m''(x_i)(H_{i-1}+H_{N-i}-2\log N)\\
&+O_m(1).
\end{aligned}
```

The cubic remainder costs $`O_m(1/N)`$ per jump after scaling. The first harmonic difference with exponent two is bounded in magnitude by $`C(1/i+1/(N+1-i))`$. Since $`\phi_m'(1)=0`$, the right endpoint contributes only a bounded term there. In total the scaled residual is bounded by

```math
C_m\left(1+\frac Ni+\log\frac N{N+1-i}\right).
```

The average against $`|g_i|`$ is $`O_m(\sqrt{Q(v)})`$. In fact, for the singular term on the left, compactness gave

```math
|g_i|\le C\sqrt{Q(v)}\big((i/N)^{1/4}+\sqrt{N\sigma}\big).
```

Both $`\sum_{i=1}^N(i/N)^{1/4}/i`$ and $`\sqrt{N\sigma}H_N`$ stay bounded. The logarithm on the right is integrable. Undoing the scaling proves (1) for the bare residual. Pairing the general hypothesis with $`\|Bv\|_2\le C\sqrt{\sigma Q(v)}`$ adds at most $`C_m N^{-5/2}\log^2 N\sqrt{Q(v)}`$, which proves (1).

## Identifying the low spectrum

Taking $`v=f`$ in (1) first bounds $`Q(f)`$ because $`N^{-2}/\sigma=1/\log N`$. Then (1) and Riemann summation give convergence of the form on any fixed finite span of sampled sines to the diagonal form with entries $`\nu_m`$. This gives the upper eigenvalue bounds by the min–max principle.

For the lower bounds take a sequence of unit vectors of bounded $`Q`$ with interpolants converging uniformly to $`g`$. Let $`w`$ sample any finite linear combination of the sines with coefficients $`b_m`$, with the same normalization as $`f`$. Positivity of $`Q(v-w)`$ gives

```math
Q(v)\ge 2\Re\langle v,K w\rangle/\sigma-Q(w).
```

Use (1) term by term and optimize over the coefficients. This yields

```math
\liminf Q(v)\ge\sum_{m\ge0}\nu_m|\langle g,\phi_m\rangle|^2.
```

The sines form a complete orthonormal basis on the unit interval, by even reflection at 1 followed by the ordinary sine expansion on $`[0,2]`$. For the first $`j`$ eigenvectors take a common subsequence realizing the lower limit of $`\mu_j/\sigma`$ and converging uniformly after interpolation. Their limits stay orthonormal. Some unit combination is orthogonal to the first $`j-1`$ sines. Applying the lower bound to that combination gives at least $`\nu_{j-1}`$, proving spectral convergence. Equality at the first level forces $`g`$ to be $`\phi_0`$ up to phase. Compactness then gives the stated uniform convergence and weight.

## Resolving the constant term

Use $`m=0`$ and denote the coefficients of $`f`$ in an orthonormal eigenbasis of $`K`$ by $`a_j^{\rm eig}`$. Taking the squared dual norm in (1) gives

```math
\sum_j\frac{(\mu_j-\nu\sigma)^2}{\mu_j}|a_j^{\rm eig}|^2
\le\frac C{N^4\sigma}.
```

The gap $`\mu_2/\sigma\to9\nu`$ bounds $`\sum_{j\ge2}\mu_j|a_j^{\rm eig}|^2`$ by the same order. Thus the Rayleigh quotient of $`f`$ differs from $`\mu_1`$ by $`O(1/(N^2\log N))`$. The correction from $`K_{\rm b}`$ to $`K`$ is smaller by the estimate after (1).

It remains to evaluate the bare quotient. Summing the squared sampled sine gives $`\|f\|^2=1-1/N`$. The squared difference quotient has integral

```math
a(y)=\int_0^{1-y}\left(\frac{\phi_0(x+y)-\phi_0(x)}y\right)^2dx.
```

The sine difference formula gives the expression in the theorem. The integrand has a bounded first derivative in $`x`$ uniformly for $`0\lt y\le1`$. Grouping edges by distance and replacing the inner averages by these integrals gives

```math
N^2\langle f,K_{\rm b}f\rangle
=2\sum_{r=1}^{N-1}\frac{a(r/N)}r+O(\log N/N).
```

Subtract $`a(0)=\nu/2`$ inside the sum. The constant part contributes $`\nu H_{N-1}`$. The remainder is a Riemann sum for the integral in $`c_*`$ with error $`O(1/N)`$ because the singularity at zero is removable. Normalizing by $`\|f\|^2`$ changes the scaled answer by $`O(\log N/N)`$. This proves the expansion.

## What transfers to the physical models?

The common ingredient is the critical interval energy. The [spin resistance theorem](resistance.md) treats stationary current between two reservoirs with interior occupations. Long spin exchange and fermion hopping act differently when an occupied site lies between the endpoints. For example, a fermion hopping from 1 to 3 past an occupied site 2 acquires a minus sign. Ordinary spin exchange has a positive matrix element for positive coupling. The Jordan–Wigner parity string accounts for the difference.

The [fermionic reset proof](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset/blob/main/science/critical_reset.md) uses the controlled correction above and separately bounds the frequency dependence of the Schur complement, the other decay modes and [the probability of nonvacuum output](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset/blob/745e83f8b47ae3f75bbbb2e0a573e8f1bc5f4d44/science/extinction.md). Those steps are needed to pass from this static theorem to a reset time.

[Power laws](power-laws.md) · [Overview](../README.md)
