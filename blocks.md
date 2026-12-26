# 2. Escape on the transport scale and beyond it

Continue with the notation of [part 1](tower.md). The closed gas has a continuous-time weak invariance principle by [Chernov and Dolgopyat, Theorem 5](https://math.umd.edu/~dolgop/LorLog3.pdf#page=8). With at least two nonparallel positive-width corridors, the displacement process divided by $\sqrt{T\log T}$ on time intervals scaled by $T$ converges to Brownian motion of positive definite covariance $\Sigma$ per unit time. Here the gas has fixed geometry and unit speed. To use the process on any fixed time interval, rescale the theorem on the unit interval by a constant and use Brownian scaling.

The theorem for smooth compactly supported initial densities extends to absolutely continuous compactly supported starts by approximation in total variation, uniformly in the observation scale. It also applies when starting at a collision with base law $\nu$ in a bounded lift. Indeed its projection is absolutely continuous with respect to $\mu$ by (1). Advance by an independent uniform time between zero and $d_*/2$. The suspension formula gives an absolutely continuous initial law, and the displacement paths change by at most $d_*$ in the uniform norm by unit speed. Translating an initial label has no effect on displacements.

Write $W$ for this limiting Brownian motion and $\zeta_D$ for its first exit time from $D$. Then
$$
 \frac{B_L\log B_L}{L^2}
 =1-\frac{\log(2\log L)}{2\log L}\longrightarrow1.
$$
Thus the space and time scales are $L$ and $B_L$. Let $\lambda$ be the lowest Dirichlet eigenvalue of $-\tfrac12\sum_{ij}\Sigma_{ij}\partial_i\partial_j$ on $D$. Two elementary bounds for the killed process will be useful. Fix any closed disc $K$ of positive radius strictly inside $D$. For large $s$,
$$
 \sup_{x\in\overline D}\Pr_x(\zeta_D>s)\le C e^{-\lambda s},
 \qquad
 \inf_{x\in K}\Pr_x(\zeta_D>s,\ W_s\in K^\circ)
 \ge c e^{-\lambda s}.
\tag{11}
$$
Indeed the killed heat semigroup at time one maps $L^2$ to $L^\infty$ by comparison with the free Gaussian kernel. It is compact on $L^2$ by the same kernel bound, self-adjoint and positivity improving in the connected interior. Its simple principal eigenfunction is continuous and strictly positive there. Apply the spectral decomposition to $1_D$ and $1_{K^\circ}$ and smooth the remainder by one time unit. This gives (11) since the second eigenvalue has a strict gap. The absorbing boundary causes no ambiguity in path limits. By the strong Markov property, after hitting a boundary point the projection on a supporting normal crosses out immediately almost surely. A first hit exactly at a fixed positive time has probability zero by the Gaussian density.

## Typical exits

Let the initial point be uniform in the free area of $D_L$ with independent uniform direction. Discarding cells intersecting the boundary changes probabilities by $O(1/L)$. In each remaining full cell the displacement law is the same, and the rescaled cell position $(c-x_L)/L$ converges in law to a uniform point of $D$. The within-cell displacement of the starting point is bounded in physical units. Applying the path limit and the boundary observation gives, for fixed $s>0$,
$$
 P_L(s B_L)\ \longrightarrow\
 \frac1{|D|}\int_D\Pr_x(\zeta_D>s)\,dx .
\tag{12}
$$
The following estimates control arbitrarily long times as well.

## A long block of complete returns

Fix $s>1$, put $n=\lfloor sB_L/h\rfloor$, and let $L$ tend to infinity first. Under $\nu$,
$$
 H_n/B_L\longrightarrow s
$$
by (5). The same holds for $h_w^\pm/B_L$ by (4). These random clocks converge jointly with the path on any fixed longer time interval by convergence in probability to a constant. For a sequence of labels $c$ with $(c-x_L)/L\to x$, the rescaled initial points converge uniformly to $x$.

For fixed $a\ge0$ consider $z=a/B_L$. On the union of admissible cylinders for one label, every path through time $H_n$ stays in a fixed bounded enlargement of the polygon in **physical** units. In fact (3) bounds the discrepancy at collision points from a witnessing trajectory. Convexity fills the flights. Therefore the limsup of the probability of this union is at most $\Pr_x(\zeta_D>s)$ whenever the initial scaled labels converge to $x\in\overline D$. One can first stop at $s-\delta$ on the event $H_n/B_L\ge s-\delta$, apply the closed-set bound in a fixed scaled enlargement, and let both the enlargement and $\delta$ decrease to zero.

On that same union the exponential weights $e^{a h_w^+/B_L}$ have bounded second moment with the indicator included, by (8) at $2a$. Thus replacing the weight by $e^{as}$ costs $o(1)$ in the integral. The label attaining the maximum has a convergent subsequence in scaled coordinates along any sequence realizing the limsup. It follows that
$$
 \limsup_{L\to\infty} Z_n(a/B_L)
 \le e^{as}\sup_{x\in\overline D}\Pr_x(\zeta_D>s).
\tag{13}
$$

For the reverse estimate use labels with $(c-x_L)/L\in K$, numbering at least $c_1 L^2$. For each such label retain all words of length $n$ satisfying the following conditions.

1. Almost every realization on the cylinder stays inside $D_L$ up to the terminal collision.
2. The terminal label, translated and scaled as above, belongs to $K$.
3. $h_w^-\ge(s-1)B_L$.

Uniformly over these labels, the retained probability is at least
$$
 b_s=\tfrac12\inf_{x\in K}\Pr_x(\zeta_D>s,\ W_s\in K^\circ)
\tag{14}
$$
for $L$ large at fixed $s$. To verify this along a convergent subsequence of starting labels, take the limiting paths staying in the interior through $s$ with endpoint in $K^\circ$. Each such continuous path has a positive minimum distance to the boundary and its endpoint a positive distance to $K^c$. In the joint path and clock limit one may first impose fixed positive margins, then decrease them to zero. Equation (3) then places the whole cylinder inside, the bounded representative error preserves the terminal label condition, and (4) gives the third condition. Compactness of $K$ gives uniformity. This argument bounds the probability of cylinders that can actually be concatenated.

After each retained word allow all retained words for its terminal label. The measure of paths surviving $j$ such stages is at least $(b_s/G)^j$ by (2), and their duration is at least $j(s-1)B_L$. Consequently
$$
 Z_{jn}(a/B_L)\ \ge\
 \left(e^{a(s-1)} b_s/G\right)^j .
\tag{15}
$$
This also proves finiteness from below of (6), since its limit holds along all multiples of $n$.

## Uniform tails and location of the zero

Fix $0<\eta<\lambda$. For $a=\lambda-\eta$, choose $s$ so large in (11), (13) that $G Z_n(a/B_L)<1/2$ for all large $L$. By (6) the pressure is negative. The sum in (9) is bounded by a geometric series independently of $L$, and $n/B_L$ is bounded at this fixed $s$. For $a=\lambda+\eta$, choose $s$ large in (11), (14) so that $e^{a(s-1)} b_s/G>1$. Equation (15) makes the pressure positive. In the lower comparison of part 1 use
$$
 j=\left\lceil \frac{t+d_*/2}{(s-1) B_L}\right\rceil
$$
retained blocks. These arguments prove that for all sufficiently large $L$ and every $t\ge0$,
$$
 c_\eta e^{-(\lambda+\eta)t/B_L}\le P_L(t)
 \le C_\eta e^{-(\lambda-\eta)t/B_L}.
\tag{16}
$$
The constants are independent of $L,t$ and of the translation. In particular (12) also yields convergence of all positive moments of the exit time divided by $B_L$, by integration of tails.

Take $A_0=2\lambda$ in part 1. Convexity and strict increase give a unique zero $z_L$ in $(0,A_0/B_L)$ and
$$
 B_L z_L\longrightarrow\lambda .
\tag{17}
$$
Equation (16) determines the joint asymptotic whenever $L\to\infty$ and $t/B_L\to\infty$. To identify the exact logarithmic rate for each sufficiently large **fixed** $L$, the possible discrepancies between surviving paths and cylinders must still be addressed. This is the purpose of [part 3](cuts.md).
