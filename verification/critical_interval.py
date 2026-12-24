"""Finite spectral and quadrature checks for the interval with one sink."""
import numpy as np

# Reference triples from diagonalizing the two weighted Laplacians in the
# fermionic reset calculation. Each row gives N^2 mu_1, weight, mu_2/mu_1.
REFERENCE = {
    8: ((4.78475890266, .961303517689, 11.3044839168),
        (4.30767859404, .956837867785, 12.4057865123)),
    32: ((10.5682198788, .927430111093, 9.77824325459),
         (9.85603838794, .933798152933, 10.2041864628)),
    128: ((18.3470578620, .887401871475, 9.05336236282),
          (17.7762373292, .894024673011, 9.15448733049)),
    256: ((22.4273970909, .870864497104, 8.92154593080),
          (21.9964044902, .875810431805, 8.96842501093)),
}


def close(actual, expected, name, atol=2e-10):
    np.testing.assert_allclose(actual, expected, atol=atol, rtol=0, err_msg=name)


def constants():
    """Integrate the squared sine increments directly on the triangle."""
    x, w = np.polynomial.legendre.leggauss(32)
    x, w = (x + 1) / 2, w / 2
    k = np.pi / 2
    # Each row integrates 0 <= u <= 1-y at fixed displacement y.
    y = x[:, None]
    u = (1 - y) * x[None, :]
    dq = np.sqrt(2) * (np.sin(k * (u + y)) - np.sin(k * u)) / y
    a = (1 - x) * ((dq * dq) @ w)
    close(a, 4 * (1 - x) * (np.sin(k * x / 2) / x)**2, "integrated increments")
    nu = 2 * k**2
    c = nu * np.euler_gamma + 2 * (w @ ((a - k**2) / x))
    weight = (w @ (np.sqrt(2) * np.sin(k * x)))**2
    mean = weight * np.exp(-c / nu)
    close((c, weight, mean), (-2.25138354176651, 8 / np.pi**2, 1.27916492227486),
          "continuum constants")
    print(f"PASS  c_*={c:.10f}  weight={weight:.10f}  mean={mean:.10f}")


def network(n, contact):
    """Add the two-site forms, using zero-based indices."""
    i, j = np.triu_indices(n, 1)
    g = 2.0 / (j - i)**3
    if contact:
        g[i == 0] /= 1.5
    K = np.zeros((n, n))
    K[0, 0] = 1
    np.add.at(K, (i, i), g)
    np.add.at(K, (j, j), g)
    K[i, j] = K[j, i] = -g
    return K


def check_networks(n):
    bare = network(n, False)
    contact = network(n, True)
    f = np.sqrt(2 / n) * np.sin(np.pi * np.arange(n) / (2 * n))
    close(f @ f, 1 - 1 / n, "sine norm")
    # Summing cos^2 on the finite grid gives the extra cosine over n.
    r = np.arange(1, n)
    y = r / n
    a_grid = 4 * (np.sin(np.pi * y / 4) / y)**2 * (1 - y + np.cos(np.pi * y / 2) / n)
    close(n**2 * (f @ bare @ f), 2 * np.sum(a_grid / r), "finite sine energy")
    for label, K, target in zip(("bare", "contact"), (bare, contact), REFERENCE[n]):
        values, vectors = np.linalg.eigh(K)
        first = vectors[:, 0]
        close(K @ first, values[0] * first, "first eigenpair")
        row = n**2 * values[0], first.sum()**2 / n, values[1] / values[0]
        close(row, target, f"{n} {label} spectrum", atol=2e-8)
        print(f"PASS  N={n:3} {label:7} {row[0]:12.8f} {row[1]:.8f} {row[2]:11.8f}")


def check_schur(n):
    """Compare the real Hermitian blocks to an independent matrix-unit solve."""
    eye = np.eye(n)
    sink = np.diag(eye[0])
    i, j = np.triu_indices(n, 1)
    h = np.zeros((n, n))
    h[i, j] = h[j, i] = (j - i)**(-1.5)
    # Orthonormal imaginary skew basis i(E_ij-E_ji)/sqrt(2).
    def commutator_column(X):
        return np.sqrt(2) * (h @ X - X @ h)[i, j]

    B = np.column_stack([commutator_column(np.diag(v)) for v in eye])
    D = np.column_stack([commutator_column((np.outer(eye[a], eye[b])
                                          + np.outer(eye[b], eye[a])) / np.sqrt(2))
                         for a, b in zip(i, j)])
    w = 1 + (i == 0) / 2
    close(sink + B.T @ B, network(n, False), "bare form")
    no_coherence = sink + (B.T / w) @ B
    close(no_coherence, network(n, True), "contact form")
    G = np.diag(w) + (D / w) @ D.T
    K = sink + B.T @ np.linalg.solve(G, B)

    # Solve the full steady off-diagonal equations in row-major coordinates.
    A = 1j * (np.kron(h, eye) - np.kron(eye, h.T))
    A += np.diag((1 - eye).ravel()) + (np.kron(sink, eye) + np.kron(eye, sink)) / 2
    d = np.flatnonzero(eye)
    o = np.flatnonzero(1 - eye)
    response = np.linalg.solve(A[np.ix_(o, o)], A[np.ix_(o, d)])
    direct = A[np.ix_(d, d)] - A[np.ix_(d, o)] @ response
    close(K, direct, "static Schur complement")
    error = np.linalg.norm(direct - no_coherence)
    if not error > 1e-3:
        raise AssertionError("omitting the coherent correction escaped detection")
    print(f"PASS  N={n:3} static Schur, omitted-term error={error:.6f}")


if __name__ == "__main__":
    constants()
    print("      size  model       N^2 mu_1   weight     mu_2/mu_1")
    for size in REFERENCE:
        check_networks(size)
    for size in (4, 8):
        check_schur(size)
