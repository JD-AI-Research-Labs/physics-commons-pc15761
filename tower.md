# 1. From a billiard clock to a sum over words

Use the planar periodic gas and absorbing convex polygon $D_L=x_L+L D$ of the [statement](README.md). Parts 1–3 give the proof with two nonparallel corridors. [Part 4](parallel.md) details the changes for parallel corridors. Write $T$ for the closed collision map modulo the lattice, $\mu$ for its invariant probability and $\tau$ for the free flight time. In arclength and outgoing angle from the normal the density of $\mu$ is proportional to $\cos\varphi$. Choose a bounded lift of each scatterer as in [Pène and Terhesiu, §1](https://arxiv.org/pdf/2001.02270#page=2). Record each collision by its component, point and angle in this model and a label $c\in\mathbb Z^2$ translating it to the plane. The next label is $c+\kappa$. Since the scatterers are separated, $\tau\ge d_*>0$. Grazing orbits and the infinite flights have measure zero.

## Closed-system inputs

We give details of which properties of a Young tower enter. These are properties of the periodic billiard before opening it.

### The return map

[Melbourne, Pène and Terhesiu, §2](https://arxiv.org/pdf/2108.13748#page=4) describe the two-sided tower for infinite horizon, its quotient, exponential tails, the flight label and its tail. A tower point projects to a collision, and advancing one level advances the collision map once. Write $\nu$ for normalized probability on the base, $F$ for the return map there and $r\ge1$ for the number of collisions until return. Given the present return symbol $a$, both $r(a)$ and the successive lattice jumps up to return are fixed. The tower projects to $\mu$. Thus for a collision observable $g$,
$$
 E_\nu\sum_{j=0}^{r-1}g(T^j x)=\bar r\,\mu(g),
 \qquad \bar r=E_\nu r .
\tag{1}
$$
Here and below $x$ denotes the projected base point. We have $E_\nu e^{b r}<\infty$ for some $b>0$. The jump tail under $\mu$ is $O(u^{-2})$ above $u$. In particular $\tau\in L^{3/2}(\mu)$ because $\tau\le|\kappa|+C_0$ for a fixed representative bound $C_0$. For the jumps, points on the same one-flight continuity component have the same lifted destination scatterer given the starting label. Indeed the target depends continuously on the collision state there and the scatterers are separated.

### Comparing word probabilities

A word $w$ of length $n$ specifies the first $n$ successive return symbols. Write $[w]$ for its cylinder and $p(w)=\nu[w]$. On collapsing stable leaves, the map on symbols is full-branch Gibbs–Markov. In particular every symbol branch maps onto the base, and the logarithms of inverse branch weights have a common Lipschitz bound in the separation metric. This metric is $\beta^s$ for $0<\beta<1$, where $s$ is the number of initial return symbols on which the points agree. An inverse branch contracts by $\beta$. See also [Pène and Terhesiu, §5.2](https://arxiv.org/pdf/2001.02270#page=19). Hence for a fixed $G\ge1$,
$$
 G^{-1} p(v)p(w) \le p(vw) \le G p(v)p(w).
\tag{2}
$$
Indeed, the logarithm of the inverse Jacobian of any word branch has uniformly bounded oscillation by summation of a geometric series in the remaining separation time. Its Jacobian integrates to the word probability and the image is the full base. Integrating over the second cylinder proves (2). The bound includes all positive-measure symbols, even for an infinite alphabet. Summing proves the same comparisons for nonnegative functions of the two consecutive words.

### Geometric control

We also use exponential shrinking inside a common itinerary. See [Pène and Terhesiu, §6, pp. 38–39](https://arxiv.org/pdf/2302.04254#page=38) for the collision continuity components, diameter estimate and tower separation. For clarity, two points sharing a word of complete returns comprising $N$ **flights**, started with the same translation label, satisfy
$$
 |q_j-q'_j|\le C\big(\theta^j+\theta^{N-j}\big)
 \qquad (0\le j\le N),\qquad 0<\theta<1.
\tag{3}
$$
Here $q_j$ are the lifted collision points. Each return branch follows the same tower partition elements until it returns (each level atom is a union of branch levels, as in [Young, §1.3, property (ii)](https://math.nyu.edu/~lsy/papers/towers-billiards.pdf#page=6)), so the common itinerary at collision $j$ extends by at least $\min(j,N-j)-2$ collisions in each direction whenever this number is positive. The corresponding two-sided continuity component has exponentially small diameter. Equivalently, in [Young's product construction, §§1.1–1.2](https://math.nyu.edu/~lsy/papers/towers-billiards.pdf#page=4), intersect the local stable leaf of the first point with the unstable leaf of the second. Stable saturation and the return separation inequality (iii) give separation time at least $N$ for the unstable comparison. The stable and unstable bounds (P3), (P4a) give the two terms of (3). The billiard inputs for infinite horizon are those above. A fixed number of end collisions costs just a bounded distance since the lattice jumps agree. Bounded representatives of the finitely many disjoint components preserve the interior estimate. All statements can be taken on the invariant full-measure set of regular tower trajectories.

In particular, if two words agree on the $2m+1$ returns centred at a return $p$, and the label there agrees, all collisions in return $p$ are within $A\theta^m$ of their counterparts, for a fixed $A$. This follows from (3) since every surrounding return contains at least one flight.

## Time and pressure

Let $H_n$ be the physical time to complete $n$ returns, starting at their first collision. On each word $w$ of length $n$ let $h_w^-,h_w^+$ be its essential infimum and supremum. The clock has uniformly bounded oscillation on each cylinder. In formulas,
$$
 h_w^+-h_w^-\le V
\tag{4}
$$
with $V$ independent of length. Sum the triangle inequality for flight lengths using (3). The geometric series comes from the two ends of the **entire** word. Also $h_w^-\ge n d_*$. By (1), ergodicity and integrability,
$$
 H_n/n\longrightarrow h=\bar r\,\mu(\tau)\qquad \nu\text{-almost surely}.
\tag{5}
$$
For example, the collision ergodic theorem applies on the projected base by (1), and the number of collisions per return tends to $\bar r$ by the ergodic theorem on the Gibbs–Markov quotient.

Call $(c,w)$ admissible if a positive-measure subset of $[w]$ starting at label $c$ has all its collisions, from the first through the terminal one inclusive, inside $D_L$. Convexity ensures the intervening flights stay inside. Let $\mathcal C_L$ consist of the $O(L^2)$ labels with some lifted representative meeting the polygon, for $L$ large. Admissible words start and end at these labels and split into admissible subwords. Translation increments of each subword are fixed by its symbols. Admissibility need not survive concatenation.

Choose a fixed $J$ large enough that on the **whole** cylinder of an admissible word all its flights are at most $JL$ for $L\ge1$. Indeed the witnessing flights are bounded by the diameter of $D_L$, and (3) adds a bounded error. Increase $J$ if necessary to dominate the polygon diameter in units of $L$. Put, with the maximum over $\mathcal C_L$,
$$
 Z_n(z)=\max_c\sum_{w:\,(c,w)\ {\rm admissible},\,|w|=n}
 p(w)e^{z h_w^+},\qquad Z_0(z)=1.
$$
Only $0\le z\le A_0/B_L$ with $A_0$ fixed and $B_L=L^2/(2\log L)$ will be needed. We always take $L$ sufficiently large. These sums are finite by the exponential moment of $r$ and (2). Splitting at a return and taking the maximum over the new label gives $Z_{n+m}\le G Z_n Z_m$. Thus the following limit exists by subadditivity,
$$
 \mathcal P_L(z)=\lim_{n\to\infty} n^{-1}\log Z_n(z)
 =\inf_{n\ge1} n^{-1}\log(GZ_n(z)).
\tag{6}
$$
Use $\log 0=-\infty$ provisionally. The lower construction in [part 2](blocks.md) ensures positive sums of at least exponential size. Where finite the pressure is convex by Hölder's inequality and increases at least by $d_*(z'-z)$ from $z$ to $z'>z$. In particular any interior sign change has a unique zero.

## Estimates for an incomplete block

Let $U(a)$ be the sum of $|\kappa|+C_0$ over the flights of return $a$. By (1) on the tower, Hölder's inequality, the $3/2$ moment above and the exponential moment of $r$,
$$
 E_\nu[U e^{b' r}]<\infty
\tag{7}
$$
for some $b'>0$. Indeed, under tower probability the column height has the size-biased law $r\,d\nu/\bar r$, which still has an exponential moment. Set
$$
 M_L(a)=\min(U(a),JL r(a)).
$$
The duration on an admissible word is at most the sum of these bounds. Starting at a collision inside, the time spent up to exit or completion of any return is bounded by the same $M_L$, since even the part of a last flight before exit fits inside the polygon. For every fixed $a_0\ge0$, uniformly for large $L$,
$$
 E_\nu \exp\left(\frac{a_0}{B_L}
 \sum_{i=0}^{n-1} M_L(a_i)\right)\le \exp(C_{a_0} n/B_L).
\tag{8}
$$
For one symbol subtract 1, use $e^u-1\le u e^u$ and (7), noting $a_0 JL/B_L\to0$. For each next symbol condition on the prefix. Apply (2) to the nonnegative increment $e^{a_0 M_L/B_L}-1$ to bound its conditional mean by $G$ times the unconditional one. Multiply the resulting bounds $1+C_{a_0}/B_L$. Applying (2) to the uncentred factors directly would accumulate a spurious $G^n$.

## Passage to uniformly sampled flow points

The equilibrium measure for position and direction is the suspension of $\mu$ under $\tau$. This follows by the change of variables from collision arclength, outgoing angle and elapsed time $u$ since collision to position and velocity angle, with Jacobian $\cos\varphi$. Lift with counting measure in the labels. Conditioning the position to lie in $D_L$ normalizes by a quantity comparable to $L^2$, by periodicity and positive free area. For some constants independent of large $L$, the following two comparisons hold.

**Lower comparison.** Suppose a set of base points of probability $p$ at each of $N_c$ distinct starting labels stays inside up to $t+d_*/2$. Take the tower at level zero and $0<u<d_*/2$. These starts give $P_L(t)\ge c_0 N_c p/L^2$, using the projection identity. The sets may differ between labels.

**Upper comparison.** For any block length $n\ge1$ and $0\le z\le A_0/B_L$,
$$
 e^{zt}P_L(t)
 \le C e^{C' n/B_L}\sum_{j\ge0} Z_{jn}(z).
\tag{9}
$$
To see this, integrate the suspension on the tower. If the starting level is $\ell<r(a)$, the initial flight can already have begun outside. On survival the remaining observed part of this first return is at most $JLr(a)$, even if the free flight itself is arbitrarily long. If the observation ends before reaching the next base, each fixed collision point and elapsed time has at most $C L^2$ translations starting inside. Sum the interval lengths for $u$ over all initial levels, bounded by $U(a)$. Equation (7) bounds this contribution after normalization.

Otherwise split at that next base. There follow $j$ complete blocks of $n$ returns and a final incomplete block. For fixed tower point and $u$, sum over the label at the split in place of the starting label, since the displacement in labels is a translation. There are at most $C L^2$ choices there. For each such label the contribution to $e^{zt}$ is bounded by the product of

* $e^{zJLr(a)}$ on the initial return, with integration over $u$ and summation over $\ell$ costing at most $U(a)$,
* the admissibility indicator times $e^{z h_w^+}$ on the next $jn$ returns,
* $\exp(z\sum M_L)$ on the following $n$ returns, including any unused part of the last block.

These are nonnegative symbol functions on consecutive words after the indicated bounds. Apply (2) twice, (7), (8), and sum over $j$. This proves (9), including paths avoiding every completed block. In particular if $\mathcal P_L(z)<0$, the sum converges and
$$
 \liminf_{t\to\infty}-t^{-1}\log P_L(t)\ge z .
\tag{10}
$$
The converse, which must account for admissibility at the joins, is proved in [part 3](cuts.md).
