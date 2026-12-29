# P8-SEP · Does a known gap remove the multiplicity penalty?

[Register](../../dag.md#p8-sep) · [Count theorem](count.md)

**Inputs.** In [P8-box](../../glossary.md#p8-box) take a floor $b\in(0,1)$
and a known $0<g<b$. Every weight is either $\ge b$ or $\le b-g$.
Distinct weights at or above $b$ differ by at least $g$. Their exact
positive integer multiplicities are unknown. Use $P$ of [P8-COUNT](count.md)
of degree $M$ and the rational test [P8-WIND](wind.md), with
$$
 \rho=\min(b/16,g/12,1/M),\quad a=b-4\rho,\quad
 K=\lceil2/a\rceil,\quad
 H=e^{-2/a}(\rho/8)^K.
$$
Write $D_*$ for a certified determinant error as in P8-COUNT (2)
valid for $|x|\ge a$. Let $0<\eta<1$ be an absolute weight tolerance.

**Output.** It suffices that
$$
 2D_*< e^{-2/a}\left(\frac{\rho}{96K}\right)^K,\qquad
 2\rho D_*/H\le \eta/2 .                                    \tag{1}
$$
Then the levels at or above $b$ have exact multiplicities and
weight errors at most $\eta$. The method uses polynomially many bit
operations in $M$, $K$, the bit sizes of rational inputs and
$\log(1/\eta)$, with rational lower bounds used in (1). For fixed
$b,g$ and the envelope of [P8-LOW](lower.md), the expansions there
and in [P8-COST](cost.md) hold for this task with $a$ there replaced
by $b$ and **$r=1$ regardless of multiplicity**, under the interior
conditions of step 6 for the lower bound. Step 7 specializes to
dimension cutoffs.

**⟨1⟩1.** With (1), even the coarse P8-COUNT test recovers the
exact multiplicities and disjoint rational intervals of length
$\rho/8$ for every distinct retained weight.

**Proof.** Use P8-COUNT (4) with $h=1,r=K$ and tolerance $\rho/8$,
using $D_*$ for every cut in P8-WIND. Omitted entries clip to $a$,
and included entries are at least $4\rho$ above it. Group overlapping
brackets as in P8-COUNT step 7. Their intersection is an interval
for the common value. Choose its midpoint $c$.

**⟨1⟩2.** On $\rho/2\le |x-c|\le2\rho$ the true
$f(x)=x^M D(-1/x)$ is nonzero and $|P(x)/f(x)-1|\le D_*/H<1/2$.
Inside the inner circle both functions have precisely $d$ zeros,
where $d$ is the group's multiplicity.

**Proof.** The annulus has $|x|\ge a$, $|x|\le2$ and distance
$\ge\rho/4$ from every weight. This follows from step 1, the gaps
and $g\ge12\rho$. Each factor at $p_j\ge a/2$ has modulus at least
$\rho/8$, and the product over smaller weights is at least $e^{-2/a}$
by the triangle inequality and the trace. Apply (1) and the homotopy
of P8-COUNT step 2 on both circles. The whole inner disc avoids zero
in the $x$ plane.

**⟨1⟩3.** For the $d$ roots $z_j$ of $P$ inside, repeated by
multiplicity, and the true common weight $p$,
$$
 \left|\sum_{j=1}^d(z_j-c)-d(p-c)\right|\le 2\rho D_*/H .      \tag{2}
$$

**Proof.** The left side is the absolute value of
$(2\pi i)^{-1}\int (x-c)(P'/P-f'/f)\,dx$ on $|x-c|=\rho$ by
residues. On the annulus use the single-valued log of $P/f$
from the disc about 1 of radius $1/2$. Integrate by parts on
the closed contour. Its log modulus in the sense $|\log(P/f)|$
is bounded by $2D_*/H$ by the series. Multiply by $\rho$.

**⟨1⟩4.** For an integer $J\ge2$ the rational number
$$
 B_J=\frac1J\sum_{u^J=1}
       (\rho u)^2\frac{P'(c+\rho u)}{P(c+\rho u)}
$$
differs from $\sum_{j=1}^d(z_j-c)$ by at most
$2M\rho\,2^{-(J-1)}$.

**Proof.** Factor $P$. An internal root gives the summand
$\rho u/(1-w/u)$ with $w=(z_j-c)/\rho$, $|w|<1/2$.
The average selects powers $w^{1+kJ}$ for $k\ge0$, with the
$k=0$ term equal after scaling to $z_j-c$. An external root
with $|w|>2$ instead gives $-\rho\sum_{l\ge0}u^{l+2}/w^{l+1}$.
Its first possible contribution has $l=J-2$. Sum the geometric
tails and use $1/(1-2^{-J})\le2$. For rational data take the
constant coefficient of the reduction of
$(\rho u)^2P'(c+\rho u)/P(c+\rho u)$ modulo $u^J-1$. There is
a unique inverse of the denominator in this algebra by step 2.
Evaluation on the distinct roots of unity and averaging proves
the rational formula.

**⟨1⟩5.** Choose $J\ge2$ with $2M\rho\,2^{-(J-1)}\le\eta/2$.
Then $c+B_J/d$ has the required error and polynomial cost.

**Proof.** Combine steps 3 and 4 and divide by $d\ge1$. The cut
search takes the polynomial count of P8-COUNT and P8-WIND.
Its bracket endpoints use repeated rational subdivisions with
denominators growing by a factor at most $3K$ per step. In step 4
solve a $J$-dimensional rational linear system for multiplication
modulo $u^J-1$ with $J=O(1+\log(M/\eta))$. Common denominators
and magnitudes for its entries have polynomial bit lengths by
P8-WIND step 5 and binomial expansion. Reduced elimination entries
are ratios of minors, of polynomial bit length as well.

**⟨1⟩6.** The sharp asymptotic statements in the output hold for
the sorted envelope with the same $A,\beta$ as P8-LOW. For the
lower bound take its sufficient constant $C$ at $r=1,a=b$,
assume $g<b/2$, and if a fixed vacuum $v$ is prescribed require
$v>b+g$ and $v+b<1$. For the spin-state cost lower bound impose
P8-COST (6) and its constant conditions.

**Proof.** In the upper design take $M=n_+$ of P8-LOW at $r=1$.
Now $\rho=1/M$ eventually, $K$ stays bounded and
$(b/a)^M=O(1)$. The proof of P8-LOW steps 1–2 gives a tail
$o(\eta M^{-D})$ for **any fixed** $D$, since its spare exponent
is a positive multiple of $L/\log L$. Use a common error
$\epsilon_k=c_0\eta b^M M^{-D}$ with $D>\lceil4/b\rceil+2$.
Then (1) holds. The added $O(\log M)$ log-precision cost does
not affect either expansion in P8-LOW or the proof of P8-COST
steps 1 and 4. For the reverse bounds take the pairs in P8-LOW
steps 3–6 with just one moving retained weight, choosing a small
local radius $h$ there. All supplementary low weights are $\le b/8$
or eventually smaller, and the optional vacuum is separated as
required. They therefore lie in this gap class. Apply its step 7
and P8-COST steps 2–6. Allowing repeated retained weights in the
larger class cannot remove these examples.

**⟨1⟩7.** With a fixed known vacuum $v$ and dimension cutoff
$E>0$, put $q=e^{-2\pi E}$. Suppose
$|p_j-vq|\ge\xi>0$ for every state, and the distinct included
weights are $g_0$-separated. Take
$b=vq+\xi< v$ and $g=\min(2\xi,g_0,b/3)$. Then step 6 applies
for dimension accuracy as well when its additional lower-bound
conditions hold. With an unknown vacuum and a lower bound $v_-$,
a sufficient version can use $b=v_-q$ if the gap hypotheses at
that floor are available, followed by a cutoff comparison with
some certified margin.

**Proof.** In the first case the included weights are precisely the
ones at or above $b$. Differences of log weights divided by $2\pi$
are between $1/(2\pi)$ and $1/(2\pi b)$ times absolute weight
differences on $[b,1]$. Project estimates to this interval first.
Changing the target accuracy by a fixed factor does not change
the expansions. In the second case use P8-COUNT step 6 with weight
brackets, propagating uncertainty in the vacuum as well. Decide
only separated comparisons. For a common angular scale and the
total multiplicities these data can then be used by Phase II.

**⟨1⟩QED.** The coarse pass in step 1 needs only polynomial
resolution in the inverse moment order at fixed gaps. Steps 2–5
estimate the **mean** of each polynomial root group with linear
error in the determinant bound. Steps 6–7 establish the stated
rates and conversion. Without the prior excluding distinct levels
inside each certified group, (2) estimates only a group sum. Equality of its summands needs a separate input.
