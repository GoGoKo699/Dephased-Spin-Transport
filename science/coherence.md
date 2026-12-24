# How much coherence can a steady current sustain?

In the [spin network](model.md), one current is an off-diagonal expectation on a pair of sites. Bounding each pair separately would charge a site once per neighbor. That estimate deteriorates on a long-range graph. We instead use the entropy produced at each site once, then bound **all pairs at once**.

Throughout, traces are ordinary unnormalized traces, $`\rho`$ is the trace-one stationary state, and logarithms are natural. Use $`\ell(p)=\log(p/(1-p))`$ and let $`A=\ell(p_a)-\ell(p_b)`$.

## A budget from the reservoirs

Write $`F=\sqrt{\rho}`$. Split its matrix entries in the occupation basis by the set $`S`$ of sites at which the row and column configurations differ. Denote the resulting matrices by $`F_S`$. Define

```math
d_S=\|F_S\|_2,\qquad
\sum_S d_S^2=1,\qquad D=\sum_S |S|d_S^2 ,
```

where the norm is Hilbert–Schmidt. Thus $`D`$ is the mean number of mismatched bits for the probability weights $`d_S^2`$.

**Entropy bound.** The dephasing and contact contributions satisfy

```math
2\gamma D+4I^2 R_c\le IA .
```

To see this, associate each dissipator $`\mathcal L`$ with a faithful invariant state $`\tau`$. Its entropy production is the initial rate of decrease of quantum relative entropy under this dissipator alone,

```math
\Pi_{\mathcal L}
=-\mathrm{Tr}\big[(\mathcal L\rho)(\log\rho-\log\tau)\big].
```

This is nonnegative by [data processing](../references/RELATED_WORK.md). Choose the maximally mixed state for dephasing and for each contact the Bernoulli state of mean $`p_x`$ tensored with the maximally mixed rest. On summing, the terms containing $`\log\rho`$ cancel by stationarity because the commutator produces zero entropy. Only the terms $`\ell(p_x)\mathrm{Tr}(n_x\mathcal B_x\rho)`$ remain. The two particle flows are $`I,-I`$, so the sum is $`IA`$. This is an identity for the specified jumps, with no assignment of a temperature to the entire spin graph.

### Dephasing

The local generator is $`\gamma(Z_x\rho Z_x-\rho)/4`$. Put $`\omega=Z_x\rho Z_x`$. Its entropy production is $`\gamma/4`$ times the relative entropy of $`\rho`$ to $`\omega`$. The two directions of that relative entropy are equal by unitary symmetry. Moreover,

```math
\mathrm{Tr}\big[(\rho-\omega)(\log\rho-\log\omega)\big]
\ge 4\|\sqrt{\rho}-\sqrt{\omega}\|_2^2.
```

Expand the trace in the two eigenbases. Each squared overlap multiplies the scalar inequality $`(r-s)(\log r-\log s)\ge 4(\sqrt r-\sqrt s)^2`$, which follows by Cauchy–Schwarz on the integral of $`1/\sqrt t`$ between the two eigenvalues. Conjugating $`F_S`$ by $`Z_x`$ changes its sign exactly when $`x\in S`$. The squared norm on the right before multiplication by four is therefore $`4\sum_{S\ni x}d_S^2`$. Summing the production over sites gives at least $`2\gamma D`$.

### Contacts

For a local bath, split the relative entropy to its product reference into the two marginal relative entropies and the mutual information. The other sites' marginal stays fixed. Mutual information cannot increase under a local channel. At the contact itself, split the marginal relative entropy into the following two terms.

- The classical relative entropy of the occupation to the target Bernoulli distribution.
- The relative entropy of the marginal state to its diagonal part. This decreases under the bath by data processing because the bath commutes with taking that diagonal part.

The decay rate of the first term alone thus lower bounds the full production. Using $`\dot u_x=\kappa_x(p_x-u_x)`$ under this bath alone gives

```math
\Pi_{\mathcal B_x}\ge
\kappa_x(u_x-p_x)(\ell(u_x)-\ell(p_x))
\ge 4\kappa_x(u_x-p_x)^2 .
```

Here $`\ell'(u)\ge4`$. The two contacts contribute at least $`4I^2R_c`$, proving the entropy bound.

## The sum over pairs

For each unordered pair $`x,y`$, including pairs without a direct edge, define

```math
h_{xy}=\sum_S d_S d_{S\triangle\{x,y\}},\qquad
H_2=\sum_{x\lt y}h_{xy}^2 .
```

An operator $`O`$ that changes precisely those two bits whenever it has a nonzero entry obeys

```math
|\langle O\rangle|\le \|O\|_{\infty} h_{xy}.
```

Indeed $`\langle O\rangle=\mathrm{Tr}(F^\dagger O F)`$. Left multiplication by $`O`$ takes sector $`S`$ into the sector indexed by its symmetric difference with the pair. Orthogonality and Cauchy–Schwarz give the bound, even when the matrix elements depend on all the spectator spins.

**Pair bound.** For any state,

```math
H_2\le 8 D(1+D).
```

To prove it, abbreviate $`S\cup\{x\}`$ by $`S+x`$ and likewise for two sites. Sum over sets disjoint from the pair in both expressions below.

```math
P_{xy}=\sum_S d_S d_{S+x+y},\qquad
M_{xy}=\sum_S d_{S+x} d_{S+y}.
```

The sectors containing neither or both sites give $`2P_{xy}`$. Those containing exactly one give $`2M_{xy}`$. Weighted Cauchy–Schwarz gives

```math
P_{xy}^2\le (1+D)\sum_S\frac{d_{S+x+y}^2}{|S|+1}.
```

After summing over pairs, a set of size $`k\ge2`$ contributes with multiplicity $`\binom{k}{2}/(k-1)=k/2`$. Consequently $`\sum_{x\lt y}P_{xy}^2\le(1+D)D/2`$.

For the mixed sectors, define vectors $`v_x(S)=d_{S+x}`$ if $`x\notin S`$ and zero otherwise. Then $`M_{xy}=\langle v_x,v_y\rangle`$ and $`\sum_x\|v_x\|^2=D`$. The sum of squared inner products over unordered distinct pairs is at most $`D^2/2`$. Finally $`h_{xy}=2(P_{xy}+M_{xy})`$, giving the stated bound.

The quadratic term matters. In the product of $`N`$ equal positive superpositions, all mismatch sets have the same weight, $`D=N/2`$ and every pair has $`h_{xy}=1`$. A universal bound linear in $`D`$ would fail. In a steady state the source limits the current to $`0\le I\le B`$ by the entropy bound and the norms of outgoing currents. Hence

```math
H_2\le\frac{4IA}{\gamma}
\left(1+\frac{BA}{2\gamma}\right).
```

This is where the fixed drive and local strength assumptions remove the dependence on the number of neighbors.

[Next · Two resistance bounds](resistance.md) · [Overview](../README.md)
