# Escape from a large polygon in a planar infinite-horizon Lorentz gas

A mathematical partial solution of [Physics Commons PC-15761](https://openrsi.foundation/openrsi-physics/#commons/p/PC-15761), posed by [Dettmann, §5.1, Open problem 7](https://arxiv.org/pdf/1402.7010#page=10).

**Result.** In the planar setting below, survival in a sufficiently large fixed box decays exponentially on the logarithmic scale. The escape rate for a large square has order $\log L/L^2$. Its coefficient comes from the covariance of the Brownian scaling limit. The result holds also when the boundary cuts through scatterers.

## Theorem

Use a $\mathbb Z^2$-periodic array of disjoint compact strictly convex scatterers, finitely many modulo translation, with $C^3$ boundaries of positive curvature. Assume there is a positive-width corridor. Motion is at speed one with specular reflection. Start uniformly in the free area of $D_L=x_L+L D$ with independent uniform direction. Here $D$ is a fixed bounded open convex polygon with nonempty interior. The translation $x_L$ may be arbitrary. Absorb at first exit from $D_L$, and denote survival through time $t$ by $P_L(t)$.

Let $\Sigma$ be the covariance in the closed-gas weak limit of displacement divided by $\sqrt{T\log T}$. Put $B_L=L^2/(2\log L)$. With two nonparallel positive-width corridors define
$$
 \lambda=\lambda_1\!\left(-\tfrac12\sum_{i,j=1}^2\Sigma_{ij}\partial_i\partial_j,\ D\right)
$$
with Dirichlet boundary conditions. If all positive-width corridors are parallel, put $\lambda=\pi^2 d/(2 w^2)$ where $d$ is the longitudinal limiting variance and $w$ is the longest parallel chord length in $\overline D$.

In either case, for every sufficiently large fixed $L$,
$$
 P_L(t)=\exp\{-\gamma(L)t+o_L(t)\}\quad (t\to\infty),
 \qquad 0<\gamma(L)<\infty,
 \qquad
 \lim_{L\to\infty} B_L\,\gamma(L)=\lambda .
$$
Here $o_L(t)/t\to0$ at fixed $L$. The proof characterizes $\gamma(L)$ by a zero of a weighted growth rate of surviving collision itineraries.

There is also a uniform estimate. Given $0<\eta<\lambda$, for all sufficiently large $L$ and all $t\ge0$,
$$
 c_\eta e^{-(\lambda+\eta)t/B_L}\le P_L(t)\le
 C_\eta e^{-(\lambda-\eta)t/B_L}
$$
with positive constants independent of the translation and of $L,t$. At fixed $s>0$, $P_L(s B_L)$ converges to the survival probability through $s$ for Brownian motion of covariance $\Sigma$ started uniformly in $D$. Every positive moment of the rescaled exit time converges as well.

The lower bound addresses the possibility of much faster escape than Brownian scaling suggests. The upper bound rules out a hidden slower tail from corridors. A finite-time path limit alone would leave both possibilities open.

## A square with circular scatterers

Take $D=(0,1)^2$ and radius $\rho\in(1/(2\sqrt{2}),1/2)$ at every lattice point. Only the axial corridors are open. By [Cristadoro, Gilbert, Lenci and Sanders, equations (9)–(10)](https://arxiv.org/pdf/1405.0975#page=4),
$$
 \Sigma=\xi I,\qquad
 \xi=\frac{(1-2\rho)^2}{\pi(1-\pi\rho^2)}.
$$
The Dirichlet ground mode is $\sin(\pi x)\sin(\pi y)$, so $\lambda=\pi^2\xi$ and
$$
 \gamma(L)\sim \frac{2\pi(1-2\rho)^2}{1-\pi\rho^2}\frac{\log L}{L^2}.
$$
At $\rho=0.4$ the coefficient is approximately $0.505338$. In this example the whole limiting survival curve is
$$
 \lim_{L\to\infty}P_L(s B_L)=
 \left(\frac8{\pi^2}
 \sum_{j\ge1,\ j\ {\rm odd}}\frac{e^{-j^2\pi^2\xi s/2}}{j^2}\right)^2 .
$$
Indeed the coordinates are independent and integrating the one-dimensional Dirichlet heat kernel over the uniform starts and all endpoints gives the odd sine modes shown.

## Proof and checks

1. [Part 1](tower.md) uses the Young tower of the closed billiard. Full branches compare probabilities of adjacent words. A time weight accounts for the variation in physical duration even among returning paths.
2. [Part 2](blocks.md) determines the leading constant by applying the continuous-time invariance principle to macroscopic blocks. Upper and lower bounds remain valid for arbitrarily many blocks.
3. [Part 3](cuts.md) establishes the fixed-size limit. An admissible word can have some realizations that escape. The proof extracts enough words that can be joined while preserving survival, including near scatterers cut by the boundary.
4. [Part 4](parallel.md) gives the changes for a single corridor direction. Transverse displacements matter for concatenation even though they vanish on the macroscopic spatial scale.

No constant prefactor for the fixed-size exponential is claimed. The argument leaves open higher dimensions, less regular scatterers and general nonconvex regions. It makes no claim about a Lyapunov exponent or entropy of the trapped set.

Expert review applies. For independent numerical checks of the square formula and of the clock weighting on an auxiliary walk, run Python 3.11 with its standard library.

~~~sh
python3.11 -IB -W error verify.py
~~~

See [research and verification notes](log.md) for the checks, references and scope. Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
