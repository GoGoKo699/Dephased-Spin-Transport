# Dephased Spin Transport

**Can an ordinary resistor network predict the current through interacting quantum spins?** Yes, up to factors independent of the number of spins. Independent dephasing at any fixed positive rate suffices, even when the reservoirs maintain a finite density difference.

On a connected graph, give each edge a conductance proportional to the squared exchange amplitude. Include the damping from the reservoirs on adjacent edges and add both contact resistances. For bounded total hopping per site and bounded energy change per exchange, the quantum resistance (imposed occupation difference divided by steady current) obeys

```math
c\,R_{\rm net}\le R\le C\,R_{\rm net}.
```

The constants can depend on those bounds, the dephasing rate, the contact rates and the two fixed reservoir occupations strictly between zero and one. The result allows complex hopping phases and arbitrarily weak links.

## What happens on a long chain?

Connect the reservoirs to opposite ends of an interval of $`N`$ spins and let the magnitude of every exchange be comparable to $`r^{-\alpha}`$ at distance $`r`$.

| Decay exponent | Stationary resistance |
| --- | --- |
| $`1\lt\alpha\lt3/2`$ | $`\Theta(N^{2\alpha-2})`$ |
| $`\alpha=3/2`$ | $`\Theta(N/\log N)`$ |
| $`\alpha\gt3/2`$ | $`\Theta(N)`$ |

At the threshold the current is larger by a factor of order $`\log N`$ than on a uniform nearest-neighbor chain. Each doubling of the jump length contributes a comparable amount to the long-wavelength response. This logarithm survives diagonal interactions and arbitrary exchange phases.

## How the comparison works

The reservoirs supply a finite rate of entropy production. This limits the total coherence available to carry currents. The same bound limits the occupation differences that interactions and interference can sustain. Applying the two variational principles of electrical networks then bounds resistance from both sides.

Given the hoppings, rates, occupations and a bound on the energy change, a single classical Laplacian solve gives an interval for the resistance. The [explicit constants](science/resistance.md) can be loose. Even [two detuned spins](science/examples.md) show why exact equality fails.

## Follow the argument

1. [Model and measurement](science/model.md) defines the spin dynamics, terminals and circuit.
2. [Entropy and coherence](science/coherence.md) bounds a sum over all pairs without a factor for the number of neighbors.
3. [Resistance theorem](science/resistance.md) uses currents as a trial flow and occupations as a trial voltage.
4. [Power laws](science/power-laws.md) derives the three regimes by folding a cycle and summing its odd Fourier modes.
5. [Examples and limits](science/examples.md) separates changes in prefactor from a change in size dependence.

[Related work](references/RELATED_WORK.md) and the [bibliography](references/references.bib) trace the earlier strong-noise reductions, chain results and scaling predictions. The comparison here concerns stationary particle transport at each fixed positive dephasing rate. It leaves the dynamical scaling limit and the exact transport coefficient open.

## Study and verification

The [study guide](learning/LANDI_BRIDGE.md) translates the local master equations in Landi, Poletti and Schaller into this model. Use the [30 milestones](learning/MILESTONES.md) to trace the proof from a single exchange to the critical logarithm. The [reading guide for language models](llms.txt) maps questions to the relevant files.

With Python 3.10+ and NumPy 1.24+, run this command from the repository root.

```sh
python3 verification/run_all.py
```

The [finite checks](verification/README.md) solve small stationary quantum systems and compare interval, folded and Fourier network calculations with [numerical references](verification/expected.json). The analytical arguments establish the size-uniform estimates.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
