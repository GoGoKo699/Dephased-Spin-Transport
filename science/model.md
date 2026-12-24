# From spin exchange to a resistance measurement

Place two reservoirs on a graph. Each tries to set the occupation of its own spin. All spins can exchange excitations coherently, while independent phase noise acts at every site. How much current is left once the occupations have settled?

## The experiment

Use a finite connected simple graph with distinct terminals $`a,b`$. Write $`n_x=|1\rangle\langle1|_x`$, $`Z_x=2n_x-1`$ and $`\sigma_x^+=|1\rangle\langle0|_x`$, with lowering operator its adjoint. Set $`\hbar=1`$. Orient each edge once. On an edge from $`x`$ to $`y`$ put

```math
C_{xy}=t_{xy}\sigma_x^+\sigma_y^-,
\qquad H_{xy}=C_{xy}+C_{xy}^\dagger .
```

The amplitudes are nonzero on edges, zero elsewhere, and $`t_{yx}=\overline{t_{xy}}`$. Complex phases can give nonzero flux around loops. Spin operators on distinct sites commute. The Hamiltonian and the two bounds on its strength are

```math
H=V(n)+\sum_e H_e,\qquad
B=\max_x\sum_y |t_{xy}|,
```

```math
\Delta=\max_{\eta\sim\eta'} |V(\eta)-V(\eta')|.
```

Here $`V`$ is real and diagonal in the occupation basis. Adjacent configurations exchange a zero and a one along one edge. Only the **energy change** enters. For example, if $`V=\sum_x h_{x} n_{x}+\sum_{x\lt y}U_{xy}n_xn_y`$, then $`\Delta\le 2\max_x|h_{x}|+2\max_x\sum_y|U_{xy}|`$ with symmetric coefficients and zero diagonal. Higher-body terms are allowed too.

For a jump $`L`$, write $`\mathcal D[L]\rho=L\rho L^\dagger-\{L^\dagger L,\rho\}/2`$. The density matrix evolves by

```math
\dot\rho=-i[H,\rho]+\gamma\sum_x\mathcal D[n_x]\rho
+\sum_{x\in\{a,b\}}\mathcal B_x\rho ,
```

```math
\mathcal B_x=\kappa_x\big[p_x\mathcal D[\sigma_x^+]
+(1-p_x)\mathcal D[\sigma_x^-]\big].
```

Take $`\gamma,\kappa_a,\kappa_b\gt0`$ and $`0\lt p_b\lt p_a\lt1`$. Set $`\kappa_x=0`$ elsewhere. Each isolated contact relaxes occupation toward $`p_x`$ at rate $`\kappa_x`$. These parameters specify particle injection and removal. Energy exchange with the noise is allowed.

## Why the stationary state is well defined

A stationary state exists by time averaging in finite dimension. Its support is invariant under each jump. Indeed, the diagonal matrix element of the stationary equation on a vector in the kernel is a sum of nonnegative jump contributions, each of which must vanish. The commuting number projectors then make the support a span of occupation configurations.

Every jump has diagonal $`L^\dagger L`$. In the matrix block from the support to its orthogonal complement, all dissipative terms therefore vanish. Stationarity implies that the Hamiltonian also preserves the support, since the state is invertible on it. Each allowed exchange connects two configurations by a single nonzero matrix entry. The support is closed under every such exchange and both toggles at a contact. Edge swaps on a connected graph generate all permutations, so the contact can toggle any chosen bit after swaps. The support is the whole space.

If two distinct faithful stationary states existed, subtract the largest positive multiple of one that leaves the other positive semidefinite. The nonzero difference would give a singular stationary state after normalization, a contradiction.

## Current and contacts

Take expectations in this state. With $`u_x=\langle n_x\rangle`$, the outward current operator and its expectation are

```math
J_{xy}=i(C_{xy}-C_{xy}^{\dagger}),\qquad
j_{xy}=\langle J_{xy}\rangle=-j_{yx}.
```

Indeed $`i[H_{xy},n_x]=-J_{xy}`$. Dephasing preserves occupations. Thus the divergence $`\sum_y j_{xy}`$ vanishes in the interior, equals $`I`$ at the source and $`-I`$ at the drain, where

```math
I=\kappa_a(p_a-u_a)=\kappa_b(u_b-p_b).
```

Write $`\delta=p_a-p_b`$. The observable of interest is the stationary resistance $`R=\delta/I`$. Its units are time, with dimensionless occupations. The comparison proof establishes positive current.

## The reference circuit

Join two additional nodes, held at occupations $`p_a,p_b`$, to the corresponding spins by conductances $`\kappa_a,\kappa_b`$. On every spin edge put

```math
s_{xy}=\gamma+\frac{\kappa_x+\kappa_y}{2},
\qquad w_{xy}=\frac{2|t_{xy}|^2}{s_{xy}} .
```

A single transverse factor decays at rate $`\gamma/2`$ under its local number dephasing, and a contact adds $`\kappa_x/2`$. Thus $`s_{xy}`$ is the exact damping rate of the two-site current operator. With $`R_c=1/\kappa_a+1/\kappa_b`$, the total effective resistance is

```math
R_{\rm net}=R_c+R_{\rm eff}(a,b;w).
```

This choice is exact for a resonant dimer. In a larger graph, coherent paths generally change the answer. The task is to bound their combined effect.

[Next · Entropy and pair coherences](coherence.md) · [Overview](../README.md)
