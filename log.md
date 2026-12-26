# Research and verification notes, 26 December 2026 UTC

## Selection and prior work

The [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt), [Founding Collection](https://openrsi.foundation/openrsi-physics/data/commons_founding.json) and [contribution index](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json) were checked. [PC-15761](https://openrsi.foundation/openrsi-physics/#commons/p/PC-15761) is listed as open under ID PC-015761, with expert review. Searches of the Physics Commons GitHub issues under both number formats and the terms “Lorentz gas” and “escape” found no earlier solution to this question. The catalogue suggests simulation as one possible starting point. The related [issue 6905](https://github.com/OpenRSI-Foundation/physics-commons/issues/6905) concerns a different question about transport in the closed gas. The proof here does not use it.

The comparison included PC-15439 on exclusion-process cutoff and PC-15446 on spin-glass susceptibility. PC-15761 offered a direct way to test a transport prediction with an explicit coefficient. In particular a finite-time Brownian limit might miss trajectories that survive much longer. [Dettmann, §5.1, Open problem 7](https://arxiv.org/pdf/1402.7010#page=10) asks for this escape law. Searches for infinite horizon, Lorentz gas, large domains, survival, exit and escape rates found work on transport, injection and small holes. They did not identify this fixed-box result. The search cannot establish priority.

## Research path

* A finite-horizon comparison outside the domain looked useful for qualitative decay, with little control on constants. An approach using standard pairs would have required uniform clock estimates for the surviving families.
* Switched to the full branches of the Young tower. Comparing whole return words incurs one bounded probability factor at a join. Use a macroscopic block to make this cost negligible per unit rescaled time. Weight the surviving paths by their actual durations and cap individual flights only when estimating moments.
* The first version required the sides to miss all scatterers. To remove that restriction, look for repeated local contexts separated from near contacts with the absorbing sides. A collision close enough to obstruct many cuts imposes a long symbolic constraint. Count disjoint constraints and extract repeatable words from the remaining mass.
* For the lower bound in physical time, stop the concatenation when the sum of the minimum word durations passes the observation time. This avoids any assumption of a nonlattice clock.
* For parallel corridors, a purely longitudinal limit does not give a uniform interior-return argument at the transverse edges of the starting set. The mixed scaling limit controls the sign of the smaller displacement. The bounded-coboundary argument handles a vanishing transverse variance.

## Sources used for the proof

* [Chernov and Dolgopyat, Theorems 5 and 7](https://math.umd.edu/~dolgop/LorLog3.pdf#page=8) for the closed continuous-time path limits at fixed geometry.
* [Melbourne, Pène and Terhesiu, §2](https://arxiv.org/pdf/2108.13748#page=4) for the tower, full branches, exponential collision-count tails and the label observable. [Pène and Terhesiu, §§1, 5.2](https://arxiv.org/pdf/2001.02270#page=19) specify the scattering-cell convention and quotient map.
* [Pène and Terhesiu, §§2, 6](https://arxiv.org/pdf/2302.04254#page=38) for the cover conventions, continuity components and tower separation. [Young, §§1.1–1.3](https://math.nyu.edu/~lsy/papers/towers-billiards.pdf#page=4) for the abstract branch and product structure. The infinite-horizon applicability comes from the billiard papers.
* [Cristadoro, Gilbert, Lenci and Sanders, equations (4), (9)–(10)](https://arxiv.org/pdf/1405.0975#page=4) for the axial disk example.

## Reproduction

Run from the root of these materials with Python 3.11 and its standard library.

~~~sh
python3.11 -IB -W error verify.py
~~~

The first check derives the axial covariance from four directed tangencies per corridor and the mean free time. It evaluates the square heat content by both sine modes and reflection. In one dimension the odd two-periodic extension of the initial value one gives the absorbed heat solution by convolution with the Gaussian. After averaging the start over the interval, the integrand at displacement $u\ge0$ becomes $(-1)^j(1-2(u-j))$ on $j\le u<j+1$, extended evenly. The script integrates this triangular wave up to 32 using Gaussian zeroth and first moments. The omitted Gaussian mass is below $10^{-18}$. For the displayed times the omitted modes are bounded by $e^{-\pi^2\,100^2\,\xi/2}$ since the coefficients sum to one. The two floating-point evaluations agree to absolute error below $10^{-13}$.

The second check tests the sign and physical units of the pressure root on a separate exactly tractable process. A symmetric walk on sites $1,\ldots,m-1$ is absorbed on reaching $0,m$. Each jump takes an independent time of one or three with equal probability. Its weighted transition matrix is the ordinary killed matrix times $(e^z+e^{3z})/2$. The positive sine eigenvector gives leading eigenvalue $\cos(\pi/m)(e^z+e^{3z})/2$. The program sets this equal to one, then independently computes survival from a uniform start by conditioning on the first jump in physical time. The slope between times 1000 and 2000 agrees with the root to within $10^{-12}$ for all three examples. An even time difference keeps the same parity.

~~~text
disk radius 0.4, variance 0.025600721745, lambda 0.252668996007
coefficient of log(L)/L^2 = 0.505337992013
s =  1, square heat content 0.554538385430
s =  5, square heat content 0.186008588371
s = 10, square heat content 0.052511801045
s = 20, square heat content 0.004196869538
walk length  5, root 0.103304456900, renewal rate 0.103304456900
walk length  9, root 0.030863132734, renewal rate 0.030863132734
walk length 16, root 0.009677447945, renewal rate 0.009677447945
~~~

The numerical diagnostics check formulas and conventions. They make no measurements of the escape rate in a finite Lorentz gas. The result rests on the written proof. The problem has no official checker.

## Audit

**First pass.** The summary still excluded the new parallel-corridor case. It now includes that case with its separate formula. The upper bound there needs a closed chord, since a trajectory starting on a supporting side can run along that side in the limit. Clarified the two cell labels used with the tube tower, the relation between return branches and continuity components, and the distinction between return count and flight count. Added the separation metric and the longitudinal variance reference for checking the extension.

**Second pass, final mathematical text and program.** Rechecked the statement and scope against the catalogue and Dettmann's question, the closed-system inputs against the cited passages, and all four proof parts. In particular the clock weight has the positive sign, the first incomplete flight is integrated with its length bias, and a last incomplete block is bounded before any word is discarded. Rechecked the two ends of the overlap windows, the tangential strip bound, the interval count, the exponential cost in (20), the disjoint stopping cylinders and the extension at zero transverse variance. Independently dividing the axial collision covariance by the mean free time gives the coefficient in the summary, including the factor two from $B_L$. Reran the reproduction command, checked the recorded output, local links and equations (1)–(20), and compared the claims and limitations across the files. No further finding. This is an internal audit before external expert review.
