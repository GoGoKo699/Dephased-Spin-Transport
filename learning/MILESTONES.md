# From a single spin exchange to the resistance of a network

The first 12 targets establish the measurement and the two mathematical tools it needs, entropy production and electrical network theory. The remaining 18 follow the research argument. More space goes to this phase because the same estimate on quantum coherence must control two different quantities, currents and occupation differences, before it can predict how resistance grows. The last targets connect the critical energy to a distinct one-sink spectral problem.

Section references point to [Landi, Poletti and Schaller’s review of boundary-driven quantum systems](https://arxiv.org/abs/2104.14350v4). Each question pairs an idea with its role in the argument. The listed dependencies are direct prerequisites.

## Phase 1 · Background and preliminaries

### M01 · How can a steady state carry a current?

Two reservoirs favor different occupations. Once the mean occupation at every site stops changing, a steady flow can still enter at one end and leave at the other. This makes particle transport measurable under sustained driving.

No prerequisites · [Experiment](../science/model.md#the-experiment) · [§ II.B](https://arxiv.org/pdf/2104.14350#page=4)

### M02 · What moves across one edge?

An exchange swaps an occupied site and an empty neighbor while preserving the total number of excitations. Its amplitude has a magnitude and a phase. On a loop, relative phases can affect how different routes interfere.

Depends on M01 · [Spin exchange](../science/model.md#the-experiment) · [§ II.D](https://arxiv.org/pdf/2104.14350#page=11)

### M03 · Which energy scales must stay bounded as the graph grows?

The relevant scales are the sum of hopping magnitudes at any one site and the largest change in diagonal energy during one exchange. These local bounds allow many weak neighbors and a total energy that grows with size.

Depends on M02 · [Hamiltonian and bounds](../science/model.md#the-experiment)

### M04 · Why can a contact spin differ from its reservoir?

Injection and removal relax the spin toward a target occupation strictly between zero and one. The relaxation rate times the shortfall gives the incoming current. A finite current therefore requires a drop across the contact itself.

Depends on M01, M02 · [Contact dynamics](../science/model.md#the-experiment) · [§ II.B](https://arxiv.org/pdf/2104.14350#page=4)

### M05 · What does dephasing remove?

Local phase noise damps off-diagonal matrix entries while preserving site occupations. For a spin, the coefficient of the phase-flip dissipator is one quarter of the coefficient of the number-projector dissipator. This conversion fixes the decay rate used for each bond.

Depends on M02 · [Dephasing](../science/coherence.md#dephasing) · [§ II.J, Eqs. 112–113](https://arxiv.org/pdf/2104.14350#page=23)

### M06 · Why is there a unique steady state with no zero eigenvalues?

Time averaging gives a stationary state. Number projectors, connected exchanges and contact flips force its support to contain every configuration. Two distinct stationary states would yield a singular one by subtraction. Full support makes the entropy logarithms well defined.

Depends on M02, M04, M05 · [Stationary state](../science/model.md#why-the-stationary-state-is-well-defined)

### M07 · What makes the bond currents a conserved flow?

The change of a site's occupation under exchange fixes the sign of each outward current. At stationarity the currents sum to zero at interior sites, while the net source and drain currents are equal and opposite. These are the constraints on a circuit flow.

Depends on M04, M05, M06 · [Continuity](../science/model.md#current-and-contacts) · [§ II.D](https://arxiv.org/pdf/2104.14350#page=11)

### M08 · What does resistance measure here?

Resistance is the difference between reservoir occupations divided by the steady particle current, once that current is known to be positive. At fixed drive, linear resistance growth means current falls inversely with length. A time-dependent diffusion law requires further evidence.

Depends on M07 · [Observable](../science/model.md#current-and-contacts) · [§ IV.A](https://arxiv.org/pdf/2104.14350#page=33)

### M09 · Why does the reference conductance involve squared hopping?

On resonance, two spins give an exact bond conductance of twice the squared hopping magnitude divided by the decay rate of their exchange coherence. The two contacts also contribute series resistance. An energy mismatch increases the measured resistance even for this smallest device.

Depends on M03, M05, M08 · [Two-spin test](../science/examples.md#an-exact-two-spin-test) · [Circuit](../science/model.md#the-reference-circuit)

### M10 · What can a trial flow tell us?

At fixed total current, the electrical flow minimizes the sum of squared edge currents divided by conductance. Thomson’s principle therefore accepts any conserved quantum flow as a trial, even when individual bonds do not obey Ohm’s law.

Depends on M07, M09 · [Flow principle](../science/resistance.md#one-state-two-variational-tests)

### M11 · What can a trial voltage tell us?

At fixed boundary voltages, the electrical voltage profile minimizes the sum of squared drops weighted by conductance. This Dirichlet minimum is the squared imposed drop divided by resistance. Site occupations provide the complementary trial for the same circuit.

Depends on M08, M09 · [Voltage principle](../science/resistance.md#one-state-two-variational-tests)

### M12 · Why is each dissipator’s entropy production nonnegative?

Applying a quantum channel to two states cannot increase their relative entropy. If one state is fixed by the channel, the initial decrease measures entropy production for that process. This allows the contacts and dephasing to be treated separately.

Depends on M04, M05, M06 · [Relative entropy](../science/coherence.md#a-budget-from-the-reservoirs) · [§ II.E](https://arxiv.org/pdf/2104.14350#page=13)

## Phase 2 · The research argument from local noise to global resistance

### M13 · How much entropy do the reservoirs supply per unit time?

At stationarity the total entropy production equals the current times the difference in reservoir log odds. The Hamiltonian preserves entropy and the two boundary currents have opposite signs. This identity ties all dissipation to one measured current and fixes its direction.

Depends on M07, M12 · [Reservoir balance](../science/coherence.md#a-budget-from-the-reservoirs) · [§ II.E](https://arxiv.org/pdf/2104.14350#page=14)

### M14 · How much of that production is already required at the contacts?

Local relaxation reduces the occupation mismatch, while correlations and local coherence contribute nonnegative additional production. The slope of the log odds is at least four. Together these facts bound the contact contribution below by four times the squared current times the total contact resistance.

Depends on M04, M12, M13 · [Contact bound](../science/coherence.md#contacts)

### M15 · How does phase noise count mismatched spins?

Group entries of the square root of the state by the sites where row and column differ. Their squared magnitudes sum to one. A local phase flip reverses exactly the entries with a mismatch there, so entropy production bounds the mean mismatch count across all sites.

Depends on M05, M06, M13 · [Mismatch count](../science/coherence.md#a-budget-from-the-reservoirs) · [Phase flips](../science/coherence.md#dephasing)

### M16 · Why can one overlap bound many different observables?

An operator that changes exactly two bits toggles their membership in the mismatch set. The overlap between the original and toggled groups bounds its expectation after accounting for its operator norm. This works even when other spins affect its matrix elements.

Depends on M15 · [Pair overlaps](../science/coherence.md#the-sum-over-pairs)

### M17 · How can a large mismatch set avoid being counted once for every pair?

For the groups containing both endpoints or neither, weighted Cauchy–Schwarz divides each contribution by one less than the larger set’s size. Summing over its pairs then costs only half its size. This controls the first part of the overlap sum.

Depends on M16 · [Weighted count](../science/coherence.md#the-sum-over-pairs)

### M18 · What about sets containing exactly one endpoint?

The mixed contributions are inner products of vectors indexed by sites. The sum of their squared lengths equals the mean mismatch count. This bounds the sum of squared mixed contributions by half the square of that mean and completes the estimate for all pairs.

Depends on M16, M17 · [Mixed contributions](../science/coherence.md#the-sum-over-pairs)

### M19 · Why does the pair estimate stay useful on dense graphs?

Equal superpositions at every site show why a quadratic term in the mean mismatch count is necessary. In the steady state, the total hopping strength at the source caps the current. The entropy bound then controls the sum of squared overlaps by a size-independent multiple of current.

Depends on M03, M13, M15, M18 · [Steady pair bound](../science/coherence.md#the-sum-over-pairs)

### M20 · What prevents an excessively large current?

Each bond current is bounded by the hopping magnitude times its pair overlap. Squaring and dividing by the reference conductance cancels the hopping magnitude. Adding the contact estimate gives the flow inequality that will bound resistance from below.

Depends on M10, M14, M19 · [Flow estimate](../science/resistance.md#bounding-the-flow)

### M21 · How does an occupation difference enter the current equation?

The steady current has zero time derivative. Its own exchange bond contributes the occupation difference times twice the squared hopping magnitude, and the baths damp the current. The remaining terms identify precisely where a local Ohm law can fail.

Depends on M05, M07, M09 · [Current equation](../science/resistance.md#bounding-the-gradients)

### M22 · Which other spins can affect this equation?

Diagonal energies change the cost of the same exchange. A disjoint edge commutes with the current, while an adjacent edge flips the shared site twice. The two outer sites therefore require a pair overlap even if they have no direct bond.

Depends on M03, M16, M21 · [Commutator terms](../science/resistance.md#bounding-the-gradients)

### M23 · How can all occupation differences be bounded together?

Matrix multiplication collects paths through a shared site. The bound on absolute hopping sums controls how much this multiplication can enlarge the matrix of pair overlaps. This gives a bound on the weighted voltage energy without a factor counting neighbors.

Depends on M03, M11, M19, M22 · [Gradient estimate](../science/resistance.md#bounding-the-gradients)

### M24 · Why must the current be strictly positive?

The imposed occupation difference gives a strictly positive minimum voltage energy on the connected circuit. If the current vanished, the contact and gradient estimates would force that energy to vanish. This rules out zero current before either inequality is divided by it.

Depends on M11, M13, M14, M23 · [Positivity](../science/resistance.md#putting-the-estimates-together)

### M25 · What does one circuit solve guarantee?

The two energy inequalities put the quantum resistance between fixed multiples of the circuit resistance. A unit-current solve with the drain grounded gives that resistance as the source voltage. The resulting current interval can widen as noise weakens or a reservoir approaches an empty or full state.

Depends on M08, M20, M24 · [Comparison](../science/resistance.md) · [Calculation](../science/resistance.md#using-the-theorem)

### M26 · Which changes to a network can matter for its resistance?

A weak bridge adds a large series resistance. A weak bypass leaves an existing conducting route available. Changing a loop phase can alter the quantum current while preserving every circuit weight. These examples separate growth with system size from exact numerical agreement.

Depends on M02, M25 · [Loop phases](../science/examples.md#same-magnitudes-different-phases) · [Weak links](../science/examples.md#bridges-and-bypasses)

### M27 · When can a long chain be replaced by a pure power network?

Exchange magnitudes comparable to an inverse power of distance have a bounded sum per site when the exponent exceeds one. Squaring doubles the decay exponent. Comparing trial voltage energies removes bounded variations in amplitudes and contact damping before any use of spatial symmetry.

Depends on M03, M09, M11, M25 · [Interval law](../science/power-laws.md) · [§ IV.E](https://arxiv.org/pdf/2104.14350#page=39)

### M28 · Why is it legitimate to fold a cycle onto an interval?

Reflection preserves the opposite terminals and averaging cannot raise the voltage energy. Each interval pair has at most four lifted pairs, with one retaining its distance. The two resistances therefore differ by at most a factor of four, making Fourier analysis available.

Depends on M11, M27 · [Cycle comparison](../science/power-laws.md#folding-a-cycle)

### M29 · How do the boundaries select the modes?

For opposite terminals, the source and drain cancel on even modes and reinforce on odd ones. Resistance sums the inverse eigenvalues of the surviving modes with a normalization set by the cycle length. The longest wavelengths carry the largest contributions.

One absorbing end changes the question. A folded cycle with doubled endpoints controls fluctuations, while the pin fixes the left value. The free end has zero limiting slope. The lowest normalized sine therefore completes a quarter period across the interval. Its squared overlap with a constant approaches 8/π².

Depends on M25, M28 · [Mixed spectrum](../science/critical-interval.md#mixed-boundary-spectrum) · [Fourier modes](../science/power-laws.md#the-low-frequencies)

### M30 · Why does an exchange exponent of three halves produce a logarithm?

At that exponent, conductance decays as inverse distance cubed. Each doubling of distance below a wavelength contributes comparable weight. Summing the odd modes gives resistance of order length divided by its logarithm. Below the threshold the power of length is twice the exchange exponent minus two. Above it resistance grows linearly.

For the single sink this same logarithm multiplies the slow rate. Controlling the residual of a sampled sine gives the additive constant that a comparison up to factors cannot see. The fermionic channel needs an additional dynamical estimate and a count argument. Long-range spin exchange does not inherit the fermionic cutoff.

Depends on M08, M27, M29 · [Rate correction](../science/critical-interval.md#resolving-the-constant-term) · [Critical sum](../science/power-laws.md#summing-the-resistance) · [Scope](../science/examples.md#scope-of-the-result)

## Apply the final milestone

**Test a third reservoir.** On a resonant three-site path with symmetric couplings, equal contact strengths and occupations 0.8, 0.5, 0.2, symmetry places the middle network node at log odds zero. Its contact contributes zero current to the classical calculation, although the minimum energy is positive. Identify the step in the proof that compares only the sum of current–voltage products.

[Full derivation](../science/extension.md) · [Overview](../README.md)
