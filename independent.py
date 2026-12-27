"""Independent quadrature, differentiation, and an equatorial competitor."""

import mpmath as mp
import sympy as sp

mp.mp.dps = 55


def lam(s, n):
    return mp.quad(
        lambda r: r * mp.exp(s * r) * mp.legendre(n, 1 - r * r / 2) / 2, [0, 2]
    )


s = mp.findroot(lambda v: lam(v, 2), (0.7, 0.9))
q = 1 / lam(s, 0)
print("quadrature s, q", mp.nstr(s, 36), mp.nstr(q, 36))
assert abs(s - mp.mpf("0.83070506854578854838712556")) < mp.mpf("1e-26")
assert abs(q - mp.mpf("0.30782892614616318693528308")) < mp.mpf("2e-26")
for i in [1, 3, 4, 8, 16, 32]:
    print(
        "degree",
        i,
        "coefficient",
        mp.nstr(lam(s, i), 10),
        "ratio to chord",
        mp.nstr(-lam(s, i) * (2 * i - 1) * (2 * i + 1) * (2 * i + 3) / 4, 10),
    )

r, t = sp.symbols("r t", positive=True)
p = [0, 1, 1 - r]
for j in range(2, 19):
    p.append(sp.expand((2 * j - 1) * p[-1] + r * r * p[-2]))
f = sp.exp(r)
for n in range(1, 20):
    f = sp.factor(-sp.diff(f, r) / r)
    assert sp.simplify(-f * r ** (2 * n - 1) / sp.exp(r) - p[n]) == 0
    if n < 19:
        assert sp.expand((2 * n - 1 - r) * p[n] - r * sp.diff(p[n], r) - p[n + 1]) == 0
    if n > 1:
        assert sp.expand(sp.diff(p[n], r) + p[n] + r * p[n - 1]) == 0
    Y = sp.legendre(n, 1 - r * r / 2)
    assert sp.integrate(Y * r * r / 2, (r, 0, 2)) == -sp.Rational(
        4, (2 * n - 1) * (2 * n + 1) * (2 * n + 3)
    )
print("19 derivatives, both recurrences and direct chord moments OK")

x, w, a, b = sp.symbols("x w a b", real=True)
p2 = (3 * x * x - 1) / 2


def avg(f):
    return sp.integrate(f, (x, 0, 1))


assert sp.expand(
    avg((2 * (1 + a) * p2) ** 2 + b * b * (1 - x**2) ** 2 / 2)
) == sp.expand(sp.Rational(4, 5) * (1 + a) ** 2 + sp.Rational(4, 15) * b**2)


def layer(f):
    return sp.expand(
        w**2 * (sp.integrate(f, (x, 0, w)) - sp.integrate(f, (x, w, 2 * w)))
    )


assert layer(1) == 0 and layer(p2) == -3 * w**5
print("layer mass, quadrupole correction", layer(1), layer(p2))
