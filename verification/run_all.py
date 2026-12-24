"""Check finite spin systems and folded power networks with NumPy."""
import argparse
from itertools import combinations
import json
from pathlib import Path

import numpy as np


def close(actual, expected, label):
    np.testing.assert_allclose(actual, expected, atol=2e-10, rtol=2e-8, err_msg=label)


def le(left, right, label):
    if not np.all(np.asarray(left) <= np.asarray(right) + 2e-10 + 2e-8 * np.abs(right)):
        raise AssertionError(f"{label}: {left} > {right}")


def resistance(weights, sink=-1):
    """Measure the resistance between grounded site 0 and the sink."""
    laplacian = np.diag(weights.sum(axis=1)) - weights
    rhs = np.zeros(len(weights))
    rhs[sink] = -1
    return rhs[1:] @ np.linalg.solve(laplacian[1:, 1:], rhs[1:])


def logit(p):
    return np.log(p / (1 - p))


def check_spins(n, hopping, potential, gamma, p=(0.84, 0.13), rates=(1.1, 0.8)):
    """Solve the trace-normalized stationary equation in row-major order."""
    m = 2**n
    ids = np.arange(m)
    eye = np.eye(m)
    plus = np.zeros((n, m, m))
    for x in range(n):
        empty = ids[(ids & (1 << x)) == 0]
        plus[x, empty + (1 << x), empty] = 1
    number = plus @ plus.transpose(0, 2, 1)
    ends = [0, n - 1]
    kappa = np.zeros(n)
    kappa[ends] = rates
    p = np.asarray(p)
    potential = np.asarray(potential)
    hamiltonian = np.diag(potential).astype(complex)
    weights = np.zeros((n, n))
    amplitudes = np.zeros_like(weights)
    edges = []
    delta = 0.0
    for (x, y), t in hopping.items():
        hop = t * (plus[x] @ plus[y].T)
        hamiltonian += hop + hop.conj().T
        current = 1j * (hop - hop.conj().T)
        s = gamma + (kappa[x] + kappa[y]) / 2
        weights[x, y] = weights[y, x] = 2 * abs(t)**2 / s
        amplitudes[x, y] = amplitudes[y, x] = abs(t)
        i, j = np.nonzero(hop)
        delta = max(delta, np.max(abs(potential[i] - potential[j])))
        edges.append((x, y, current, s))

    def dissipator(a):
        b = a.conj().T @ a
        return np.kron(a, a.conj()) - (np.kron(b, eye) + np.kron(eye, b.T)) / 2

    H = hamiltonian
    generator = -1j * (np.kron(H, eye) - np.kron(eye, H.T))
    for a in number:
        generator += gamma * dissipator(a)
    baths = []
    for x, prob in zip(ends, p):
        bath = kappa[x] * (prob * dissipator(plus[x]) + (1 - prob) * dissipator(plus[x].T))
        baths.append(bath)
        generator += bath

    system = generator.copy()
    system[0] = eye.ravel()
    rhs = np.zeros(m * m)
    rhs[0] = 1
    rho = np.linalg.solve(system, rhs).reshape(m, m)
    close(generator @ rho.ravel(), 0, "stationarity")
    close(np.trace(rho), 1, "trace")
    close(rho, rho.conj().T, "Hermiticity")
    eig, basis = np.linalg.eigh(rho)
    if not np.all(eig > 0):
        raise AssertionError("Density matrix is not positive definite")
    root = (basis * np.sqrt(eig)) @ basis.conj().T
    log_rho = (basis * np.log(eig)) @ basis.conj().T

    def mean(a):
        return np.trace(rho @ a).real

    # Each matrix entry belongs to the sector given by the XOR of its indices.
    masks = np.bitwise_xor.outer(ids, ids)
    d = np.sqrt(np.bincount(masks.ravel(), weights=abs(root.ravel())**2))
    close(d @ d, 1, "sector normalization")
    D = sum(mask.bit_count() * value**2 for mask, value in enumerate(d))
    pair = {(x, y): d @ d[ids ^ (1 << x) ^ (1 << y)] for x, y in combinations(range(n), 2)}
    h2 = sum(value**2 for value in pair.values())
    le(h2, 8 * D * (1 + D), "pair bound")

    u = np.array([mean(a) for a in number])
    contacts = kappa[ends] * (p - u[ends])
    I = contacts[0]
    bias = p[0] - p[1]
    if I <= 0:
        raise AssertionError("Current did not follow the bias")
    sigma = I * (logit(p[0]) - logit(p[1]))
    dephasing = sum(mean(log_rho - z @ log_rho @ z) for z in 2 * number - eye) * gamma / 4
    le(2 * gamma * D, dephasing, "dephasing entropy")
    total = dephasing
    for x, prob, bath in zip(ends, p, baths):
        drho = (bath @ rho.ravel()).reshape(m, m)
        production = -np.trace(drho @ (log_rho - logit(prob) * number[x])).real
        le(kappa[x] * (prob - u[x]) * (logit(prob) - logit(u[x])), production, "bath entropy")
        total += production
    close(total, sigma, "entropy balance")

    divergence = np.zeros(n)
    flow = gradient = 0.0
    for x, y, J, s in edges:
        j = mean(J)
        close(mean(1j * (H @ J - J @ H)), s * j, "edge current equation")
        le(abs(j), amplitudes[x, y] * pair[x, y], "pair current")
        divergence[x] += j
        divergence[y] -= j
        flow += j**2 / weights[x, y]
        gradient += weights[x, y] * (u[x] - u[y])**2
    source = np.zeros(n)
    source[ends] = contacts
    close(divergence, source, "continuity")
    S = max(edge[-1] for edge in edges)
    B = max(amplitudes.sum(axis=1))
    le(flow, S * h2 / 2, "flow bound")
    le(gradient, (S + delta + 4 * B)**2 * h2 / (2 * gamma), "gradient bound")
    network = resistance(weights) + sum(1 / kappa[ends])
    contact_cost = sum(contacts**2 / kappa[ends])
    le(4 * contact_cost + 2 * gamma * D, sigma, "joint entropy bound")
    le(I**2 * network, contact_cost + flow, "Thomson principle")
    le(bias**2 / network, contact_cost + gradient, "Dirichlet principle")
    return dict(current=I, resistance=bias / I, network=network, entropy=sigma,
                D=D, pair_sum=h2, flow=flow, gradient=gradient)


def check_fold(n, alpha):
    """Reflect a cycle of length 2(n-1) and combine parallel edges."""
    m = 2 * (n - 1)
    sites = np.arange(m)
    dist = abs(np.subtract.outer(sites, sites))
    powers = np.zeros(n)
    powers[1:] = np.arange(1, n, dtype=float)**(-2 * alpha)
    path = powers[dist[:n, :n]]
    cycle = powers[np.minimum(dist, m - dist)]
    projection = np.eye(n)[np.minimum(sites, m - sites)]
    folded = projection.T @ cycle @ projection
    np.fill_diagonal(folded, 0)
    le(path, folded, "folded edge lower bound")
    le(folded, 4 * path, "folded edge upper bound")
    r_path, r_fold = resistance(path), resistance(folded)
    close(r_fold, resistance(cycle, n - 1), "reflection symmetry")
    # Opposite terminals give Fourier weight 4/m for odd modes and 0 otherwise.
    modes = np.arange(1, m, 2)
    eigenvalues = (1 - np.cos(2 * np.pi * np.outer(modes, sites) / m)) @ cycle[0]
    close(r_fold, (4 / m) * sum(1 / eigenvalues), "cycle spectrum")
    le(r_fold, r_path, "Rayleigh lower bound")
    le(r_path, 4 * r_fold, "Rayleigh upper bound")
    return dict(path=r_path, folded=r_fold)


def run():
    results = {}
    for detuning in (0, 3):
        case = check_spins(2, {(0, 1): 0.8j}, [0, detuning, 0, 0], 0.7)
        s = 0.7 + (1.1 + 0.8) / 2
        exact = 1 / 1.1 + 1 / 0.8 + (s**2 + detuning**2) / (2 * 0.8**2 * s)
        close(case["resistance"], exact, "exact dimer")
        results[f"dimer_delta_{detuning}"] = case

    v = [0, 0.4, -0.7, 1.1, 0.2, -0.1, 0.6, 1.8]
    chain = {(0, 1): 0.8, (1, 2): 1.1}
    results["open_chain"] = check_spins(3, chain, v, 0.5)
    results["weak_bridge"] = check_spins(3, {(0, 1): 0.01, (1, 2): 1.1}, v, 0.5)
    for name, t in [("zero_flux", 0.7), ("flux", 0.7j), ("weak_bypass", 1e-5j)]:
        results[name] = check_spins(3, {**chain, (0, 2): t}, v, 0.5)
    close(results["flux"]["network"], results["zero_flux"]["network"], "phase-blind weights")
    le(results["flux"]["current"] + 0.001, results["zero_flux"]["current"], "flux sensitivity")
    le(abs(results["weak_bypass"]["current"] - results["open_chain"]["current"]), 1e-5, "weak bypass")
    le(results["weak_bridge"]["current"], 0.001 * results["open_chain"]["current"], "weak bridge")
    gauge = {(0, 1): 0.8j, (1, 2): -1.1j, (0, 2): 0.7j}
    shifted = check_spins(3, gauge, v, 0.5)
    for key, value in shifted.items():
        close(value, results["flux"][key], "gauge invariance")

    bits = (np.arange(16)[:, None] >> np.arange(4)) & 1
    v = bits @ [0.1, 0.7, -0.5, 0.3] + 1.3 * np.prod(bits[:, [0, 1, 3]], axis=1)
    links = {(x, y): np.exp(0.6j * (x + 1) * (y + 1)) / (y - x)**1.32
             for x, y in combinations(range(4), 2)}
    results["interacting_four_sites"] = check_spins(4, links, v, 0.2, p=(0.93, 0.22))
    for n, alpha in [(2, 1.25), (8, 1.1), (33, 1.32), (64, 1.5), (97, 1.75)]:
        results[f"fold_n{n}_alpha{alpha}"] = check_fold(n, alpha)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="replace the numerical reference after checks")
    args = parser.parse_args()
    results = run()
    path = Path(__file__).with_name("expected.json")
    if args.refresh:
        rounded = {k: {s: float(f"{v:.12g}") for s, v in row.items()} for k, row in results.items()}
        path.write_text(json.dumps(rounded, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
        print("Updated expected.json")
    else:
        expected = json.loads(path.read_text(encoding="utf-8"))
        if results.keys() != expected.keys():
            raise AssertionError("Case names differ from expected.json")
        for case, row in results.items():
            if row.keys() != expected[case].keys():
                raise AssertionError(f"Quantity names differ for {case}")
            for key, value in row.items():
                close(value, expected[case][key], f"{case}.{key}")
            print(f"PASS  {case}")
        print("All identities, inequalities and numerical references passed.")
