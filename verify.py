"""Independent normalization and physical-time diagnostics for PC-15761."""

from math import cos, erf, erfc, exp, fsum, isclose, log, pi, sqrt


def heat_by_modes(variance):
    """One-dimensional heat content on (0, 1) by odd Dirichlet modes."""
    return fsum(8 * exp(-pi**2 * n**2 * variance / 2) / (pi * n) ** 2
                for n in range(1, 100, 2))


def heat_by_images(variance):
    """Integrate the triangular wave from the odd, 2-periodic extension of 1."""
    sigma = sqrt(variance)
    assert erfc(32 / (sqrt(2) * sigma)) < 1e-18

    def term(j):
        a = j / (sqrt(2) * sigma)
        b = (j + 1) / (sqrt(2) * sigma)
        mass = erf(b) - erf(a)
        first = sqrt(2 / pi) * sigma * (exp(-a * a) - exp(-b * b))
        return (-1)**j * ((2 * j + 1) * mass - 2 * first)

    return fsum(term(j) for j in range(32))


def check_square():
    rho = 2 / 5
    width = 1 - 2 * rho
    xi = width**2 / (pi * (1 - pi * rho**2))
    fixed_point_weight = 1 / (4 * pi * rho)
    mean_free_time = (1 - pi * rho**2) / (2 * rho)
    by_collisions = (4 * fixed_point_weight * width**2 / 2) / mean_free_time
    assert isclose(xi, by_collisions, rel_tol=1e-14)
    eigenvalue = pi**2 * xi
    print(f"disk radius {rho}, variance {xi:.12f}, lambda {eigenvalue:.12f}")
    print(f"coefficient of log(L)/L^2 = {2 * eigenvalue:.12f}")
    for s in (1, 5, 10, 20):
        fourier = heat_by_modes(xi * s)**2
        images = heat_by_images(xi * s)**2
        assert abs(fourier - images) < 1e-13
        print(f"s = {s:2d}, square heat content {fourier:.12f}")


def renewal_rate(length):
    """Absorbing symmetric nearest-neighbor walk, independent clocks 1 or 3."""
    slope = cos(pi / length)
    lo, hi = 0.0, 1.0
    for _ in range(60):
        z = (lo + hi) / 2
        if slope * (exp(z) + exp(3 * z)) / 2 < 1:
            lo = z
        else:
            hi = z

    # Arrays indexed by integer physical time and site, with zero absorbing ends.
    rows = [[0.0] + [1.0] * (length - 1) + [0.0]]
    for t in range(1, 2001):
        row = [0.0]
        for x in range(1, length):
            row.append(sum(0.5 if dt > t else
                           0.25 * (rows[t-dt][x-1] + rows[t-dt][x+1])
                           for dt in (1, 3)))
        rows.append(row + [0.0])

    # The even separation removes the period-two oscillation of this example.
    direct = log(fsum(rows[1000]) / fsum(rows[2000])) / 1000
    assert abs(direct - hi) < 1e-12
    print(f"walk length {length:2d}, root {hi:.12f}, renewal rate {direct:.12f}")


if __name__ == "__main__":
    check_square()
    for box in (5, 9, 16):
        renewal_rate(box)
