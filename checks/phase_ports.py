"""Numerical 25-mode examples. Synthetic data only, no device measurements."""

import numpy as np

n = 25
ports = np.arange(n)
eye = np.eye(n)
tol = 2e-12

def check(actual, expected):
    error = np.max(np.abs(np.asarray(actual) - expected))
    assert error < tol, error

def intensity_test(unitary, vector):
    # The first four comparisons intentionally miss the cyclic distinction.
    rows = (7 * ports + 3) % 25
    cols = np.array(
        [0, 5, 10, 15, 20, 1]
        + [num for num in range(2, 25) if num % 5]
    )
    row_phase = np.exp(2j * np.pi * ports / 29)
    col_phase = np.exp(2j * np.pi * ports**2 / 31)
    device = (row_phase[:, None]
              * unitary[np.ix_(rows, cols)]
              * col_phase[None, :])

    data = np.array([
        np.abs(device @ (
            (eye[:, [0]] + coeff * eye[:, 1:6]) / np.sqrt(2)
        ))**2
        for coeff in (1, -1j)
    ])
    assert data.shape == (2, 25, 5)
    check(data.sum(axis=1), 1)

    def moments(prob):
        ratio = (25 * prob[0] - 1) + 1j * (25 * prob[1] - 1)
        ratio /= np.maximum(1.0, np.abs(ratio))
        return np.abs(np.mean(ratio**5, axis=0))

    ideal = moments(data)
    expected = np.ones(5) if vector else np.array([1, 1, 1, 1, 0])
    check(ideal, expected)

    noisy = 0.98 * data + 0.02 * eye[:, 0][None, :, None]
    errors = np.abs(noisy - data).sum(axis=1)
    assert errors.max() < 0.05
    measured = moments(noisy)
    assert np.all(
        np.abs(measured - ideal)
        <= 5 * errors.sum(axis=0) + tol
    )
    assert bool(measured.min() > 0.5) == vector
    print("  five moments:", np.round(ideal, 10))
    print("  noisy M:", round(measured.min(), 10),
          "max L1:", round(errors.max(), 10))

def experiment(vector, alternative=False):
    mod = 5 if vector else 25
    half = 3 if vector else 13
    labels = (np.column_stack((ports // 5, ports % 5))
              if vector else ports[:, None])

    def character(power):
        return np.exp(2j * np.pi * (power % mod) / mod)

    def quadratic(points):
        return character(half * np.sum(points**2, axis=-1))

    if vector and not alternative:
        mat_a = np.array([[1, 3], [3, 0]])
        mat_b = np.array([[0, 2], [2, 1]])
        check((mat_a @ mat_b) % 5, np.eye(2))
        check((mat_a + mat_b) % 5, np.eye(2))
        outer_x = (labels @ mat_b.T) % 5
        outer_z = (labels @ mat_a.T) % 5
        name = "F5^2, scalar matching"
        expected_return = 1.0
    else:
        outer_x = (2 * labels) % mod
        outer_z = (2 * labels) % mod
        name = "F5^2, alternative" if vector else "Z/25"
        expected_return = 1 / 25

    print(name)
    for points in (outer_x, outer_z):
        assert len(np.unique(points, axis=0)) == 25

    raw_u = character(-(outer_x @ labels.T)) / 5
    raw_v = (quadratic(labels)[:, None]
             * character(-(labels @ outer_z.T)) / 5)
    serial = raw_u @ raw_v
    gauss = quadratic(labels).sum() / 5
    check(abs(gauss), 1)
    check(serial, gauss * quadratic(
        outer_x[:, None, :] + outer_z[None, :, :]
    ).conj() / 5)

    for matrix in (raw_u, raw_v, serial):
        check(matrix.conj().T @ matrix, eye)
        check(np.abs(matrix)**2, 1 / 25)

    phase = quadratic(outer_z).conj()
    left = raw_u * phase[None, :]
    right = phase.conj()[:, None] * raw_v
    check(left @ right, serial)

    meet = left * right
    diagonal = gauss.conjugate() * quadratic(
        labels - outer_x - outer_z
    )
    check(5 * meet, diagonal[:, None] * serial)
    check(meet.conj().T @ meet, eye / 25)
    check(np.abs(meet)**2, 1 / 625)

    overlap = np.vdot(serial, 5 * meet) / 25
    best_phase = overlap / abs(overlap)
    residual = np.linalg.norm(
        5 * meet - best_phase * serial, "fro"
    ) / 5
    check(residual, np.sqrt(2 - 2 * np.sqrt(expected_return)))

    coherent = np.exp(2j * np.pi * ports**2 / 29) / 5
    probes = np.column_stack((eye, coherent))
    out = meet @ probes
    success = np.sum(np.abs(out)**2, axis=0)
    check(success, 1 / 25)
    conditional = np.abs(out)**2 / success[None, :]
    check(conditional, np.abs(serial @ probes)**2)

    joint = np.abs(np.diag(serial.conj().T @ meet))**2
    returns = joint / success[:25]
    check(returns, expected_return)
    check(joint, expected_return / 25)

    print("  amplitude residual:", round(residual, 12))
    print("  success:", round(success[0], 12))
    print("  conditional return:", round(returns[0], 12))
    print("  joint return:", round(joint[0], 12))
    if not alternative:
        intensity_test(left, vector)

experiment(True)
experiment(False)
experiment(True, alternative=True)
print("All numerical checks passed.")
