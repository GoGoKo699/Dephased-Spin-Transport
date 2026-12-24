# What changes the resistance?

## An exact two-spin test

Put a single edge of magnitude $`t\gt0`$ between the two contacts, removing its phase by a local rotation. Let $`d=V(10)-V(01)`$, $`s=\gamma+(\kappa_a+\kappa_b)/2`$, and $`z=\langle \sigma_a^+\sigma_b^-\rangle`$. The only exchange coherence obeys

```math
0=(-s+id)z-it(u_a-u_b),\qquad I=-2t\,\mathrm{Im}\,z .
```

Solving for the current and adding the two contact drops gives

```math
R=R_c+\frac{s^2+d^2}{2t^2s},\qquad
R_{\rm net}=R_c+\frac{s}{2t^2}.
```

Set both contact rates, the hopping magnitude and the dephasing rate to one. The circuit gives 3. The spin resistance is 3 on resonance and 5.25 at detuning 3. This is why even a two-spin device requires an energy-change bound for uniform comparison. It also shows how fast contacts damp exchange. Increasing both contact rates without limit eventually increases resistance.

## Same magnitudes, different phases

A triangle can carry flux that local phase rotations cannot remove. In the [three-site calculation](../verification/run_all.py) the two successive hoppings are 0.8 and 1.1, the dephasing rate is 0.5, and the contacts have rates 1.1 and 0.8 and target occupations 0.84 and 0.13. Keep the same eight diagonal energies and rotate the direct hopping by a quarter turn.

| Direct hopping | Network resistance | Spin resistance | Current |
| --- | ---: | ---: | ---: |
| 0.7 | 2.819315 | 2.962793 | 0.239639 |
| 0.7i | 2.819315 | 3.005531 | 0.236231 |

The two currents differ. Moving phases between edges while preserving the loop phase leaves the observables unchanged, as verified by a separate stationary solve. These [numerical values](../verification/expected.json) illustrate the distinction between size scaling and exact equality.

## Bridges and bypasses

On a nearest-neighbor path with contacts at opposite ends the internal circuit resistances simply add. With fixed rates, fixed interior occupations and the uniform strength bounds,

```math
R\asymp R_c+\sum_e |t_e|^{-2}
```

in fixed time units. Uniformly positive hopping magnitudes therefore give linear resistance even for disordered, interacting chains. If a single bond has magnitude $`N^{-\beta}`$ with $`\beta\gt0`$ and the others remain of order one, resistance is of order $`N+N^{2\beta}`$. The weak link dominates for $`\beta\gt1/2`$.

On a graph with loops the sum over all edges would be wrong. A weak added bypass cannot force the effective resistance to diverge when a fixed conducting path remains. The network comparison preserves precisely this distinction. It does not require the quantum current to be monotone under adding an edge.

## Scope of the result

- The observable is the stationary particle current for the stated local baths. A linear resistance law alone does not prove a time-dependent diffusion equation, thermal conduction or a specific density profile.
- The constants can deteriorate as dephasing vanishes or a bath approaches an exactly empty or full target. The proof covers fixed positive noise and interior occupations, including finite differences.
- Long-range spin exchange and long-range free-fermion hopping have different operator algebras. The [interval result](power-laws.md) uses the spin algebra and uniformly summable hopping magnitudes. Extending it to nonsummable amplitudes needs new control of the adjacent-edge commutators.

[Theorem](resistance.md) · [Earlier work](../references/RELATED_WORK.md) · [Reproduce the checks](../verification/README.md) · [Overview](../README.md)
