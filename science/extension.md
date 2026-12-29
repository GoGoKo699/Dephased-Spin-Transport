# An entropy-production law for many reservoirs

## What to compute

Attach a reservoir to each site in a nonempty subset of a finite connected graph. Keep the [spin-exchange model](model.md), with maximum degree d ≥ 1, dephasing coefficient γ > 0, hopping row sum at most B and diagonal energy change at most Δ. A contacted site x has one bath of rate κ_x > 0 and target occupation p_x ∈ [δ,1−δ] for fixed 0 < δ < 1/2. Put κ_x = 0 elsewhere. Define

    ℓ(p) = ln(p/(1−p)),    L = 1/[δ(1−δ)],
    s_xy = γ + (κ_x+κ_y)/2,    S = max_edges s_xy,    M = S+Δ+4B.

Take conductances w_xy = 2|t_xy|²/s_xy. For each contact add an external node of voltage ℓ(p_x), joined to x by a conductance κ_x. Solve one weighted Laplace equation for the internal voltages. Call the minimum of Σ_e w_e (voltage drop on e)², **including the contact edges and counting every edge once**, E. The harmonic solution achieves this minimum because the variation around it has zero cross term.

Write u_x for the stationary spin occupation and I_x = κ_x(p_x−u_x) for current into the network at a contact. Define Σ = Σ_contacts I_x ℓ(p_x), the stationary entropy production in natural units per unit time for the specified generators. The current sum vanishes, so adding a common voltage offset changes neither Σ nor E.

**Theorem.** For any number of contacts,

    E / [L² (1/4 + d²M²/(2γ²))] ≤ Σ ≤ [1/4 + d²S/(2γ)] E.

The constants are uniform at bounded d,B,Δ, contact rates and inverse dephasing rate, with δ fixed. No lower bound on hopping strength or contact rate appears. When the terminal voltages are not all equal, the stationary entropy production is strictly positive. The conclusion compares a scalar functional. It does not predict each lead current or assign a thermal energy current to the exchange Hamiltonian.

## The local entropy budget

The stationary state is faithful. The [support argument](model.md#why-the-stationary-state-is-well-defined) needs only one contact with both toggles present. Number projectors force a support spanned by configurations, exchange moves and one toggle connect them all, and stationarity implies support invariance. The same argument rules out two distinct stationary states by taking a maximal positive subtraction. Logarithms of the stationary state are therefore finite.

Split √ρ by the mismatch set A between occupation strings, write d_A for the Hilbert–Schmidt norms of these components and D = Σ_A |A| d_A². The d_A² form a probability law. The [local entropy-production proof](coherence.md) applies to each bath. Each dephasing contribution is at least 2γ Pr(x ∈ A). Each contact contributes at least

    κ_x (u_x−p_x)(ℓ(u_x)−ℓ(p_x)) ≥ 4 I_x²/κ_x.

This follows by taking the drop of relative entropy to the contact Bernoulli state and splitting off the diagonal occupation entropy. The discarded mutual information and relative entropy of coherence decrease under that local channel. Summing the full production cancels the terms involving ln ρ by stationarity, as the Hamiltonian has zero entropy derivative. The invariant reference states leave precisely Σ. Hence

    2γD + 4 Σ_contacts I_x²/κ_x ≤ Σ.

With many reservoirs Σ can grow with the number of sites. An estimate quadratic in D would lose uniform comparison.

## Count only pairs at distance one or two

For distinct sites put h_xy = Σ_A d_A d_(A △ {x,y}), where △ denotes symmetric difference. Orient each pair of terms of this involution by x ∈ A. Cauchy–Schwarz gives

    h_xy² = 4 (Σ_(A containing x) d_A d_(A △ {x,y}))²
           ≤ 4 Pr(x ∈ A) Pr(x ∉ A) ≤ 4 Pr(x ∈ A).

Let H² be the sum of h_xy² over unordered pairs at graph distance one or two. There are at most d+d(d−1) = d² such partners per site. Summing the displayed inequality over ordered pairs and dividing by two yields H² ≤ 2d² D ≤ d² Σ/γ. The unrestricted sum can be quadratic in D for product superpositions.

## The two network tests

The physical edge currents j_xy and contact currents I_x make a conserved flow at each spin. By the [pair-overlap estimate](coherence.md), |j_xy| ≤ |t_xy| h_xy. Their total squared flow cost is bounded by

    Σ_spin j_xy²/w_xy + Σ_contacts I_x²/κ_x ≤ S H²/2 + Σ/4.

Pair this flow with the gradient of the minimizing voltage. Summation by parts leaves only the contact boundary term Σ, since each spin has zero net current. Weighted Cauchy–Schwarz gives Σ² ≤ E (S H²/2 + Σ/4). This proves the upper bound, with the zero case immediate.

For the lower bound set T_xy = |t_xy| and P_xy = h_xy on pairs at distance one or two, setting all other entries of P to zero. The [stationary current identity](resistance.md#bounding-the-gradients) on each spin edge gives

    2|t_xy| |u_x−u_y| ≤ (S+Δ) h_xy + 2(TP+PT)_xy.

Only the two endpoint contacts act on the current operator. Disjoint hopping terms commute with it. Every remaining hopping commutator flips a pair joined by a path through one of the endpoints, so the restriction of P loses no term. The diagonal commutator costs at most Δ |t_xy| h_xy. Take the Euclidean norm on unordered edges and bound the matrix products using ‖T‖ ≤ B and ‖P‖_F = √2 H. The factor √2 cancels when restricting a symmetric matrix from ordered to unordered entries. It follows that

    4 Σ_spin |t_xy|² (u_x−u_y)² ≤ M² H².

The occupation gradient energy on spin edges is at most M² H²/(2γ). On contact edges the occupation drops give cost Σ_contacts I_x²/κ_x ≤ Σ/4. Clip u to [δ,1−δ] and then apply ℓ at every node, including the bath vertices where the prescribed values result. The composition is L-Lipschitz, so this admissible trial voltage has energy at most L² (M² H²/(2γ) + Σ/4). Taking the minimum gives the lower inequality even when Σ vanishes.

## Scope and a finite check

For two contacts, E equals the squared log-odds drop divided by the network resistance. The [two-terminal argument](resistance.md) exploits the bounded source current to avoid a degree restriction there. With many drives this proof instead charges all local mismatches a bounded number of times. The [background on entropy and electrical variation](../references/RELATED_WORK.md) identifies the two ingredients.

Run `python verification/check_extension.py` with NumPy. It solves a three-spin stationary master equation with three contacts, loop phase and interaction, checks charge conservation and the entropy budget, then compares to the harmonic boundary problem. An equal-bath run checks zero production.
