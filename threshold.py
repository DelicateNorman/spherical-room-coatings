"""Exact rational enclosures of the degree-two transition. No external packages."""

from fractions import Fraction as F
from math import factorial
from sys import flags


def moment(k, n):
    # integral of r^k P_n(1-r^2/2) against r dr/2
    out = F(2 ** (k + 1), k + 2)
    for i in range(n):
        out *= F(2 * i - k, k + 4 + 2 * i)
    return out


def enclosure(s, n, N=42):
    assert 0 < s <= 1 and n >= 0
    total = sum(s**k * moment(k, n) / factorial(k) for k in range(N + 1))
    head = (2 * s) ** (N + 1) / factorial(N + 1)
    err = head / (1 - 2 * s / (N + 2))
    return total - err, total + err


def verify(a, b, u, v):
    assert 0 < a < b < 1 and 0 < u < v < F(1, 3)
    assert enclosure(a, 2)[1] < 0 and enclosure(b, 2)[0] > 0
    # q=1/lambda_0 is strictly decreasing
    assert u * enclosure(b, 0)[1] < 1 < v * enclosure(a, 0)[0]
    return True


if __name__ == "__main__":
    if flags.optimize:
        raise RuntimeError("Enable assertions")
    a, b = map(F, ("0.83070506854578854838712555", "0.83070506854578854838712557"))
    u, v = map(F, ("0.30782892614616318693528306", "0.30782892614616318693528310"))
    assert verify(a, b, u, v)
    print("s bracket", a, b)
    print("q bracket", u, v)
    for n in range(1, 33):
        assert moment(1, n) == F(-4, (2 * n - 1) * (2 * n + 1) * (2 * n + 3))
        if n != 2:
            assert enclosure(a, n)[1] < 0 and enclosure(F(1), n)[1] < 0
    print("chord coefficients 1 to 32; sign checks except resonant mode: OK")
    for bad in [
        (b, b + (b - a), u, v),
        (a, b, v, v + (v - u)),
        (a, b, u, u + (v - u) / 5),
    ]:
        try:
            verify(*bad)
        except AssertionError:
            print("false bracket rejected")
        else:
            raise RuntimeError("accepted wrong data")
