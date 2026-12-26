# 3. The logarithmic escape rate at fixed size

We prove the converse to (10). For every sufficiently large fixed $L$ and
$$
 z_L<z\le 2\lambda/B_L,\qquad P=\mathcal P_L(z)>0,
$$
we shall show $P_L(t)\ge c_{L,z}e^{-zt}$ for all $t$. The dependence of this last constant on the fixed polygon is harmless. Taking $z$ down to the zero in [part 2](blocks.md), and using (10) from [part 1](tower.md) below that zero, proves
$$
 -\lim_{t\to\infty}\frac{\log P_L(t)}{t}=z_L .
$$

## Safe cuts in the middle of a word

Index the $n$ return symbols by $0,\ldots,n-1$. Consider an admissible word from a specified label. Choose a regular witnessing trajectory with all its collisions inside, avoiding all exceptional null sets for subwords. Let $I$ be the integer indices from $\lceil 2n/5\rceil$ through $\lfloor 3n/5\rfloor$. Fix $k\ge2$ large, allowed to depend on $L$, and let $n$ grow. A cut immediately before symbol $i\in I$ is safe if, for every $p\in I$, **every** collision starting a flight of return $p$ has distance from the absorbing boundary greater than
$$
 A\theta^{k-1+|p-i|}.
\tag{18}
$$
Use $A$ from (3) and its consequence for centred words. We also require the $2k$ symbols in $[i-k,i+k)$ to belong to a fixed finite alphabet chosen below. At a safe cut record this list of symbols and the current translation label.

Suppose two safe cuts $i<j$ have the same record, with $j-i\ge2k$. Their intervening word $w$ runs from a label back to that same label. Write the common $2k$-symbol list as $uv$, with $k$ symbols on each side. Any realization of $u w v$, translated to the specified label at the start of $w$, survives all of $w$, including the terminal collision. Indeed for $p=i,\ldots,j$ the common symbols around $p$ extend at least
$$
 m=k-1+\min(p-i,j-p)
$$
returns on each side, since $[p-m,p+m]\subset[i-k,j+k)$. The labels agree by the jumps. Hence (3) bounds the discrepancy in each such collision by $A\theta^m$, which is smaller than the available margin at the nearer cut. Convexity controls the flights. In this argument “any” is understood up to the tower null sets. In particular words with the same record and length can be joined in any order. Each starts with $v$ and ends with $u$, so retaining $u$ before the first and $v$ after the last suffices.

## Bad cuts cost exponentially small probability

We show that words for which this construction loses too many cuts are exponentially rare, with an exponent bounded away from zero independently of large $L$. Work first with the unweighted base probability.

If (18) fails, the interval $[p-m,p+m]$ with $m=k-1+|p-i|$ contains $i$ and lies in the original word for $n$ sufficiently large. It specifies a rare event depending only on those $2m+1$ symbols. Namely, some regular realization of this interval has a collision in its central return within $A\theta^m$ of the boundary for some label of that collision in $\mathcal C_L$. Every realization of that interval then has such a collision within $2A\theta^m$ for some allowed label, by (3). The label may be chosen at the collision itself since the preceding jumps are common.

For a fixed label and one side line, the collision probability of a strip of width $2\delta$ about the line is at most $C\sqrt{\delta}$ for small $\delta$. Indeed the collision density has bounded arclength marginal. On each scatterer the linear coordinate normal to the line has two nondegenerate extrema by strict positive curvature. Near the extrema its inverse has square-root modulus and away from them it is locally Lipschitz. Sum over the finitely many components and sides and over the possible labels. The expected number of these hits in one return is bounded by (1), with the same law at the central return by stationarity. Thus the probability of the interval event is at most
$$
 C_L\theta^{m/2}.
\tag{19}
$$
In particular for all sufficiently large $k=k(L)$ it is at most $e^{-b_1(2m+1)}$ for every $m\ge k-1$, with $b_1>0$ independent of $L$.

If at least $n/20$ cuts fail (18), take their witnessing intervals, select a longest one, remove all those meeting it and repeat. Each removed interval lies in the selected interval expanded by the length of the selected interval on both sides. The selected disjoint intervals therefore have total length at least $n/60$. Each has length at least $2k-1$. For any prescribed disjoint list of $q$ such intervals the probability of all the events is at most $G^{2q}$ times the product of their bounds by (2), after summing the unrestricted gaps. The number of interval lists, summed over $q\le n/(2k-1)$, is at most
$$
 \sum_{q\le n/(2k-1)}\binom{n+2q}{2q}.
$$
This counts even weakly ordered endpoints with repetitions. Its logarithm divided by $n$ is $O(\log k/k)+o(1)$ as $n$ grows, by $\binom{N}{h}\le(eN/h)^h$. Enlarge $k$ so this cost and $2\log G/(2k-1)$ together are less than $b_1/120$ asymptotically. The union bound is exponentially small.

Choose the finite alphabet with omitted one-symbol probability at most $e^{-M k}$, where $M$ is an arbitrarily large fixed constant. A symbol outside the alphabet spoils at most $2k$ cuts. If at least $n/20$ cuts fail this alphabet test, at least $\lceil n/(40k)\rceil$ positions are omitted symbols. A union bound over subsets with that many positions costs at most $2^n$, and (2) bounds the probability for a given subset of size $q$ by $(G^2e^{-M k})^q$. Taking $M$ sufficiently large gives an exponential bound here too.

We have thus defined an exceptional event $E_n$ on words of probability at most $e^{-b_2n}$ for all sufficiently large $n$, with $b_2>0$ independent of $L$. Outside it any admissible witness has at least $n/12$ safe cuts. The exceptional set does not require the witness to be selected measurably, since it is a union of cylinders over a countable alphabet.

This remains an exponentially small error in the weighted sum for any fixed starting label. Indeed by Cauchy–Schwarz and (8) the exceptional contribution is at most
$$
 \nu(E_n)^{1/2}
 \left(E_\nu\exp\left(2z\sum_{i=0}^{n-1} M_L(a_i)\right)\right)^{1/2}
 \le e^{-b_2 n/2+C n/B_L}.
\tag{20}
$$
Here $2z\le4\lambda/B_L$. The lower bound on $L$ needed to absorb the last term is independent of the choices of $k$ and the finite alphabet.

## Extracting enough repeatable words

There are finitely many cut records at fixed $L$. Let their number be $R$. Outside $E_n$ some record occurs at least $n/(12R)$ times. Its first and last occurrences are separated by $\ell\ge\varepsilon n$ with $\varepsilon=1/(24R)$ for large $n$. In particular $\ell\ge 2k$.

Choose a maximizing initial label in $Z_n(z)$. By (6), (20), the nonexceptional part has weight at least $e^{Pn}/(2G)$ for large $n$. Group these words by one such pair $i,j$ and record. Some group has weight at least $e^{Pn}/(2G R n^2)$. Let $\mathcal W$ be its distinct middle words, all of length $\ell=j-i$ with the same cut record. Splitting each original word into prefix, middle and suffix bounds the group weight above by
$$
 G^2 Z_i(z) Z_{n-j}(z)
 \sum_{w\in\mathcal W} p(w)e^{z h_w^+}.
$$
This uses only (2), additivity of elapsed time before taking suprema and the fixed translation at the cuts. Prefixes and suffixes are admissible, even if some new combinations would fail.

For every $\delta>0$, (6) gives $Z_m(z)\le C_\delta e^{(P+\delta)m}$ for all $m$. Take $\delta=\varepsilon P/2$. By (4) we obtain
$$
 \sum_{w\in\mathcal W} p(w)e^{z h_w^-}
 \ \ge\ c_{L,z}\, n^{-2}\exp(P\ell-\delta n)
 \ \ge\ c_{L,z}\, n^{-2} e^{P\ell/2}.
$$
We can now fix a sufficiently large $n$ and a **finite** subcollection with sum $S>G$. No estimate uniform in $L$ on the number of records is required.

## From words to all physical times

Use independent auxiliary choices from this finite subcollection with probabilities $p(w)e^{z h_w^-}/S$. These choices only sum the weights of cylinders. They impose no independence assumption on the billiard. Stop the list as soon as the sum of $h_w^-$ reaches $t+d_*/2$. All lists terminate, and the overshoot is bounded by $H_*=\max h_w^-$ in the subcollection.

For a stopped list $w_1,\ldots,w_j$, the cylinder $[u w_1\cdots w_j v]$ has probability at least
$$
 G^{-(j+1)} p(u)p(v)\prod_{i=1}^{j}p(w_i)
 \ \ge\
 G^{-1} p(u)p(v)e^{-z(t+d_*/2+H_*)}
 \prod_{i=1}^{j}\frac{p(w_i)e^{z h_{w_i}^-}}{S}.
$$
The inequality uses $S>G$. These cylinders are disjoint because each middle word has the same symbol length and no stopped list is a strict prefix of another. The auxiliary probabilities sum to one. Translate at the common label just after $u$. By the safe-cut argument all these paths survive for $t+d_*/2$ from there. Invariance of $\nu$ under $F^k$ gives the same lower bound for the survival event on the base, by taking its preimage under $F^k$. Apply the lower comparison of part 1 with one label. This proves the claimed fixed-size lower estimate and completes the proof.
