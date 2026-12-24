# Dephased Spin Transport

**Can an ordinary resistor network predict the current through interacting quantum spins?** Yes, up to factors independent of the number of spins. Independent dephasing at any fixed positive rate suffices, even when the reservoirs maintain a finite density difference.

On a connected graph, give each edge a conductance proportional to the squared exchange amplitude. Add the two contact resistances. For bounded total hopping per site and bounded energy change per exchange, the quantum resistance obeys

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

At the middle exponent, doubling the length costs slightly less than twice the resistance at the level of the scaling function. The logarithm comes from the accumulated contribution of many jump lengths.

## How the comparison works

The reservoirs supply a finite rate of entropy production. This limits the total coherence available to carry currents. The same budget limits the occupation differences that interactions and interference can sustain. Applying the two variational principles of electrical networks then bounds the resistance from both sides.

Start with the [model and measurement](science/model.md).
