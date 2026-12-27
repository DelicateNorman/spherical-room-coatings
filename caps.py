"""A rational Rayleigh witness for a binary wall with mean reflectivity 1/4."""

from math import comb
from fractions import Fraction as F
from threshold import enclosure, moment


def direct(k, ell):
    return sum(
        F((-1) ** j * comb(ell, j) * comb(ell + j, j) * 2 ** (k + 1), k + 2 * j + 2)
        for j in range(ell + 1)
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for ldeg in range(1, 22):
        for k in range(31):
            assert direct(k, ldeg) == moment(k, ldeg)
    print("651 exact shifted-Legendre moments agree")
    s = F(965, 1000)
    b = F(3, 4)
    coeff = (b - b**3) / (2 * (1 - b))
    norm2 = 5 * coeff**2
    eps = F(1, 50)
    for ell in [4, 6]:
        assert enclosure(s, ell)[0] > -eps
    assert -8 * moment(1, 8) < eps
    low = enclosure(s, 0)[0] + norm2 * enclosure(s, 2)[0] - (3 - norm2) * eps
    assert low > F(4003, 1000)
    high = enclosure(F(968, 1000), 0)[1]
    assert high < F(3996, 1000)
    print("spherical harmonic mean", coeff, "squared projection", norm2)
    print("caps: four times Rayleigh > 4.003; uniform: four times eigenvalue < 3.996")
