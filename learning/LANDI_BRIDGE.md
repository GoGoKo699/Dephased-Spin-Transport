# From boundary driving to a resistance bound

Imagine two spins connected by one exchange. The left reservoir favors occupation 0.8, the right one 0.2. A counter records the mean number of particles entering from the left per unit time. In a steady state the counter on the right records the same rate leaving. If that rate is 0.2, the resistance in our convention is $`(0.8-0.2)/0.2=3`$. What can we still calculate when the device grows to thousands of interacting spins?

Use Gabriel T. Landi, Dario Poletti and Gernot Schaller, [*Non-equilibrium boundary-driven quantum systems: models, methods and properties*](https://arxiv.org/abs/2104.14350v4), **arXiv v4, 22 November 2022**. Section and equation numbers below refer to [that PDF](https://arxiv.org/pdf/2104.14350v4). The [milestones](MILESTONES.md) follow the argument in this repository.

## Start with the two counters · M01–M09

Read [II.B](https://arxiv.org/pdf/2104.14350v4#page=4) for the local contact model and [II.D](https://arxiv.org/pdf/2104.14350v4#page=11) for continuity. Our [model](../science/model.md) counts occupied spins. The target occupation at a contact plays the role of the review's filling parameter. The sum of the raising and lowering rates is our $`\kappa_x`$. With $`Z=2n-1`$, a magnetization change is twice the occupation change. Fix the current sign by counting particles leaving a site.

In [II.J](https://arxiv.org/pdf/2104.14350v4#page=23), compare Eqs. (112) and (113). If the number-projector coefficient is $`\gamma`$, the corresponding phase-flip coefficient must be $`\gamma/4`$ for the same physical noise. Indeed

```math
\gamma\mathcal D[n]\rho
=\frac{\gamma}{4}(Z\rho Z-\rho).
```

An exchange coherence differs at two sites. Each contributes a decay rate $`\gamma/2`$. The two contacts add half their respective relaxation rates. Put both contact rates, hopping and number dephasing equal to one. The [resonant dimer](../science/examples.md) has internal resistance one and two contact resistances of one each. This realizes the opening example. Its spin occupations are 0.6 and 0.4.

## Use the same experiment twice · M10–M15

A circuit carrying a given current dissipates the least electrical power among all conserved flows of that strength. Fixing the voltage instead gives another minimum, this time over choices of internal voltages. The [two variational tests](../science/resistance.md#one-state-two-variational-tests) use the measured quantum currents in the first problem and the spin occupations in the second. The occupations need not equal the classical solution.

Read [II.E](https://arxiv.org/pdf/2104.14350v4#page=13) to distinguish particle flow from heat flow. In this problem the baths fix occupations. The difference of their log odds multiplies the current in the [entropy balance](../science/coherence.md). That identity bounds how many sites can differ, on average, between the row and column of a matrix element of the square root of the state.

## Count coherences without counting neighbors · M16–M25

One site may have thousands of weak neighbors. Estimating its contribution independently for each incident edge would use the same entropy production thousands of times. Instead, group the entries of the square root by the entire set of differing sites. A current changes a pair of bits. The [overlap of two groups](../science/coherence.md#the-sum-over-pairs) controls its expectation.

The extra step for a lower bound on current is to examine the time derivative of the current itself. In that equation, two adjacent exchanges change the two outer sites. The same pair estimate therefore also bounds the occupation gradients. Now the [two minima](../science/resistance.md#putting-the-estimates-together) restrict the current from opposite sides.

## Return to the length dependence · M26–M30

Read [IV.A](https://arxiv.org/pdf/2104.14350v4#page=33) and [IV.E](https://arxiv.org/pdf/2104.14350v4#page=39) for steady transport regimes and dephasing. Compare the [weak bridge and the bypass](../science/examples.md#bridges-and-bypasses). Only the bridge forces all the current through the weak edge.

For the [long-range interval](../science/power-laws.md), a jump of length $`r`$ enters the long-wavelength gradient energy with a factor proportional to $`r^2`$. At the threshold its conductance falls as $`r^{-3}`$. The resulting harmonic sum explains why a logarithm appears. Folding the cycle and summing the Fourier modes turns this intuition into a bound for actual endpoint driving.

## From resistance to the last surviving particles · M28–M30

Read [III.B](https://arxiv.org/pdf/2104.14350v4#page=28) for closed covariance equations, then revisit the dimer. Leave only the left loss port, with rate one. At unit number dephasing the off-diagonal damping is now 3/2. The static conductance is 4/3. For the bare network it would be 2. With one absorbing end, a network of conductance $`g`$ has the matrix

```math
\begin{pmatrix}1+g&-g\\-g&g\end{pmatrix}.
```

Its lowest eigenvalue is $`(1+2g-\sqrt{1+4g^2})/2`$. The two choices of conductance give different finite answers. On longer chains, coherences also couple to one another. The [shift estimate](../science/critical-interval.md#what-becomes-of-the-coherences) explains why their feedback on a smooth mode is too small to affect even the constant term in the scaled rate.

The left sink forces the limiting density mode to vanish there. The free end permits a flat slope. This selects a quarter sine, whose squared average fixes the weight from a uniform start. [The fermionic application](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset/blob/05f02c7ce166eebb1907e4c615e8a26afb467584/science/critical_reset.md) needs that weight as well as the rate. Replacing the quantum dynamics by a classical walk at every time would skip the step that bounds the rest of the propagator.

The review supplies the physical background. The simultaneous pair estimate and the finite-drive circuit comparison are derived here. See [related work](../references/RELATED_WORK.md) for earlier predictions of transport exponents and the inverse-cube singularity.

[Overview](../README.md) · [Milestones](MILESTONES.md) · [Finite checks](../verification/README.md)
