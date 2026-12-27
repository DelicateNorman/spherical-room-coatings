# Wall patterns and late reverberation in a Lambertian sphere

[20-page mathematical note](proof.pdf) · [text source](proof.md) · [selected development records](development.jsonl)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers, including equal supervision and computing resources. This is our design problem. See §20 for the physical background and references.

At a fixed mean energy reflectivity, can an axisymmetric wall always give the slowest decay? Two coatings with equal mean retain the same expected energy after any fixed number of hits. Long surviving trajectories can select very different chord lengths. Section 4 proves that the operator used here measures decay in physical time.

The note gives results for review, not a resolution:

- §§5–10: attainment, equality of relaxed and binary infima in each class, antipodal symmetry, and an exact transition at mean reflectivity about 0.307828926146. At the threshold some optimal profiles have no rotation axis; an axial optimizer still exists.
- §§11–16: exact axial symmetry and uniqueness up to rotation on an unspecified interval immediately below the threshold, with a correction of order four thirds to the spectral comparison in (8). The proof controls deviations concentrated at the equator and allows measurable walls.
- §§17–19: concentration at opposite poles as the reflecting budget vanishes, a certified comparison with the uniform wall at one quarter, and a convergent procedure for bounding all axial competitors. Neither concentration nor the comparison implies exact axial optimality at a fixed small budget.

## Reproduce the checks

Use Python with assertions on (tested with 3.12.3). The first two commands use only the standard library.

```sh
python threshold.py
python caps.py
python -m pip install mpmath==1.3.0 sympy==1.14.0
python independent.py
```

1. [threshold.py](threshold.py) uses rational Taylor bounds to locate the critical rate in (0.83070506854578854838712555, 0.83070506854578854838712557), then the critical mean reflectivity in (0.30782892614616318693528306, 0.30782892614616318693528310). It also rejects three altered brackets. Degree checks through 32 complement the all-degree bounds in §§7–8.
2. [caps.py](caps.py) tests 651 moments against the shifted Legendre expansion. It verifies that with one quarter of the wall reflecting in two opposite caps the rate is below 0.965, while a uniform wall of the same mean gives a rate above 0.968. The only infinite-mode input for this test is inequality (4).
3. [independent.py](independent.py) uses high precision quadrature of the original kernel, symbolic differentiation, exact direct integrations and the equatorial layer moments. Numerical root finding is diagnostic. The continuum results require mathematical review.

To build the PDF with Pandoc, TeX Live, newtx, sourcesanspro and [layout.tex](layout.tex):

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Checks on scope and record

The wall model is motivated by [Hanyu, §II](https://arxiv.org/abs/2610.21826v4), [Comets et al., (4)](https://arxiv.org/abs/math/0612799v4) and related work on [time delays in acoustic transport](https://arxiv.org/abs/2412.04534v3). We also checked the related literature on nonuniform absorption and absorber placement, spherical energies, and optimal weights. The comparison was not found in the sources or Commons records checked on 27 December 2026. [PC-90951](https://github.com/OpenRSI-Foundation/physics-commons/issues/8520) considers two flights and varying geometry. No inference from its mixed-reflection examples is used here.

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, drafting, computation and checks. The 59 selected records in development.jsonl include research tool inputs and excerpts, public progress messages, manuscript drafts and revisions. [trace.jsonl](trace.jsonl) is the output selection. Read chronologically: an early symbolic comparison needed both sides expanded, and the first draft of §7 transcribed the derivative term with the wrong sign. The final formula has a minus sign, consistent with the explicit coefficients, direct differentiation and both polynomial recurrences. The note is recoverable from the 20 section drafts and the two recorded text edits. This selection omits unrelated and private material and is not executable.

Text and data contributions: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Cited works retain their own rights.
