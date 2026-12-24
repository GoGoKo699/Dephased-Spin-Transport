# A two-sided resistance theorem

Take the [driven spin graph](model.md) and its reference network, including both contacts. All bounds below hold at each finite size. Let $`S_*=\max_e s_e`$, $`L=A/\delta`$ and define

```math
K=1+\frac{BA}{2\gamma},\qquad
M=S_*+\Delta+4B .
```

Here $`\delta=p_a-p_b`$, and $`A`$ is the positive difference of the two log odds. The constants below favor simple uniform estimates over optimal prefactors.

**Theorem.** The stationary current from source to drain is strictly positive. Its resistance satisfies

```math
\frac{R_{\rm net}}{L C_f}\le R\le L C_g R_{\rm net},
```

```math
C_f=\frac14+\frac{2S_* K}{\gamma},\qquad
C_g=\frac14+\frac{2 M^2 K}{\gamma^2}.
```

In particular, fixing the rates and interior bath occupations and bounding $`B,\Delta`$ suffice for uniform comparison across graph families. There is no minimum hopping strength or maximum vertex degree in these constants.

## One state, two variational tests

The stationary occupations give a trial voltage at each internal node. The physical currents give a conserved flow of value $`I`$. Both assignments extend to the two contact edges by the exact boundary equations. Let

```math
E_f=\sum_e j_e^2/w_e,\qquad
E_g=\sum_{xy} w_{xy}(u_x-u_y)^2 ,
```

where each spin edge is counted once. The contacts add $`I^2 R_c`$ to either expression. The classical [Thomson and Dirichlet principles](../references/RELATED_WORK.md) imply

```math
I^2 R_{\rm net}\le I^2 R_c+E_f,\qquad
\frac{\delta^2}{R_{\rm net}}\le I^2 R_c+E_g .
```

For clarity, the classical harmonic voltage minimizes the weighted gradient energy. Its cross term with a variation vanishing on the boundary is zero by summing by parts. The minimum equals the voltage drop times its resulting current. Likewise the electrical flow of specified strength minimizes the flow energy because the difference from any competing flow has zero divergence and is orthogonal to voltage gradients. These facts give the two displayed inequalities without imposing a local Ohm law on the quantum currents.

## Bounding the flow

Use the [pair overlaps](coherence.md) and their sum of squares $`H_2`$. Since $`J_{xy}`$ flips precisely the endpoint pair and has norm $`|t_{xy}|`$,

```math
|j_{xy}|\le |t_{xy}|h_{xy},
\qquad E_f\le S_* H_2/2 .
```

This estimate already controls how large the current can get. The opposite direction requires an estimate on the occupations.

## Bounding the gradients

Stationarity of the current operator gives the exact identity

```math
s_{xy}j_{xy}=2|t_{xy}|^2(u_x-u_y)
+\langle i[H-H_{xy},J_{xy}]\rangle .
```

The first term is the expectation of $`2[C_{xy},C_{xy}^\dagger]`$. The dissipative part follows from the two transverse decay rates. To bound the remaining commutator, separate the diagonal and hopping terms.

1. The diagonal commutator can be nonzero only on exchanges supported by $`J_{xy}`$. Each two-configuration block has norm at most $`\Delta |t_{xy}|`$. Its expectation costs at most $`\Delta |t_{xy}|h_{xy}`$.
2. A disjoint edge commutes. An edge $`xz`$ sharing the site $`x`$ gives a commutator of norm at most $`2|t_{xz}t_{xy}|`$. Its two products flip $`x`$ twice, leaving precisely the pair $`y,z`$ changed on every nonzero entry. The analogous edge $`yz`$ leaves $`x,z`$ changed.

Let $`T`$ and $`P`$ be symmetric zero-diagonal matrices with entries $`|t_{xy}|`$ and $`h_{xy}`$, respectively. The latter includes pairs that are not edges. Dividing by one hopping magnitude gives on each edge

```math
2|t_{xy}|\,|u_x-u_y|
\le (S_*+\Delta)h_{xy}+2(TP+PT)_{xy}.
```

The spectral norm of $`T`$ is at most $`B`$ by the absolute row sum. Thus the Frobenius norm of $`TP+PT`$ is at most $`2B\|P\|_F`$. Passing to the Euclidean norm over unordered edges divides the full symmetric norm by at least $`\sqrt{2}`$, while $`\|P\|_F^2=2H_2`$. The triangle inequality gives

```math
4\sum_{xy}|t_{xy}|^2(u_x-u_y)^2\le M^2 H_2,
\qquad E_g\le\frac{M^2 H_2}{2\gamma}.
```

The factor of graph degree that would arise from counting adjacent edges separately has disappeared.

## Putting the estimates together

The [entropy estimate](coherence.md) gives $`I^2 R_c\le IA/4`$ and $`H_2\le 4KIA/\gamma`$. Hence the two variational tests yield

```math
I^2 R_{\rm net}\le C_f IA,\qquad
\delta^2/R_{\rm net}\le C_g IA .
```

The second inequality proves $`I\gt0`$ before any division by the current. Substituting $`R=\delta/I`$ gives the theorem.

## Using the theorem

Given the edge list, contact and dephasing rates, reservoir densities and an upper bound on the exchange detuning, construct the weighted graph in [the model](model.md). Ground the drain and solve the reduced graph Laplacian with unit injection at the source. Its source voltage equals $`R_{\rm net}`$. Apply the two prefactors to obtain an interval for the resistance. Equivalently, divide the imposed density drop by the upper and lower endpoints in reverse order to bound the current.

The circuit has two more nodes than the spin graph. Dense elimination costs cubic arithmetic work and quadratic storage in the number of sites. The caller supplies a detuning bound, which can be expensive to extract from an arbitrary many-body energy table. This procedure gives rigorous bounds in exact arithmetic. The interval can be wide, particularly for weak noise, and numerical solves require their own error control.

[Next · Power-law exchange](power-laws.md) · [Examples and limits](examples.md) · [Overview](../README.md)
