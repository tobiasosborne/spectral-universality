# P1-CAL · Can ordinary spin positivity fix the phases of cycle factors?

[Register](../../dag.md#p1-cal) · Proposed

**Inputs.** At the same three cuts of the same normalized finite spin
state, let $w$ range over a specified list of words. Use
[replica](../../glossary.md#replica) and
[P3-TRIPLE](../phase-03/triples.md) steps 1–3. Fix a positive
conversion $G_w$ for each word, for instance the smooth metric factor
of [P1-exterior](../../glossary.md#p1-exterior). Assume a scalar
factorization for the words under test, including the witnesses below,

$$
 Y_w=W_N(w)/G_w =
 \left(\prod_i r_{p(i),\ell_i}\right)(z_w+\epsilon_w),
 \quad r_{p,1}=1,\quad r_{p,k}\in\mathbb C^\times,\quad
 |\epsilon_w|\le e_w .                                          \tag{1}
$$

The factors may drift with $N$ but are common at each size and
independent of the word. At a sphere witness $z_w=1$ in
[P4-frame](../../glossary.md#p4-frame). This is an input about the
calibrated scalar, weaker than a Hilbert sewing law. There is no
assumption on the signs or nonvanishing of $z_w$ elsewhere. The
positive-factor case is supplied, for example, by (1) of
[P1-SEW](sewing.md) under that theorem's separate hypotheses.
Compare the Laurent reconstruction with unrestricted complex factors
in [P4-EULER](../phase-04/euler.md). The argument here is independent
and uses strict positivity of specific raw spin contractions.

Take one of the following sets of allowed lengths, including fixed
points. Test every indicated sphere word at error
$\delta=\max_{\rm witnesses} e_w\le 1/40$.

* For $\{1,\ldots,m\}$, $m\ge2$, use the three inverse pairs $D_{pq,k}$
  at each $2\le k\le m$ and the word $T_k$ below at $3\le k\le m$.
* For $\{1,2,4\}$ use the six inverse pairs and $U$ below. This
  version requires no length three.

Here $D_{pq,k}$ has a $k$-cycle and its inverse at $p,q$ and identity
at the remaining junction, on $k$ copies. Use the spelling
$(1,a,ab)$ for relative permutations $(a,b,(ab)^{-1})$. The triples
for $T_k$ and $U$ start with

$$
 T_k:\quad a=(1\,\ldots\,k-1),\quad b=(k-1\,\,k),\qquad
 U:\quad a=(1\,2\,3\,4),\quad b=(1\,2)(3\,4).
$$

**Output.** There is $s_N=\pm1$ with
$\left|r_{p,k}/\lvert r_{p,k}\rvert-s_N^{k-1}\right|\le8\delta$ at every allowed length,
where the outer absolute value is taken after forming the phase.
The sign disappears in **every** closed word. The six measured
inverse pairs suffice for calibration on $\{1,2,4\}$ once the
factorization is known to hold also at $U$. More generally three
positive measurements per nontrivial length suffice, without retaining
the other witness values. Define for distinct $p,q,r$,

$$
 t_{p,k}=\left(\frac{Y_{D_{pq,k}}Y_{D_{pr,k}}}{Y_{D_{qr,k}}}\right)^{1/2}
 \quad(k>1),\qquad t_{p,1}=1,\qquad
 v=-\tfrac32\log(1-\delta).
$$

Use the positive square root. If $b_w$ counts the nontrivial cycles
at all junctions, the normalized measurement satisfies

$$
 \left|\frac{W_N(w)}{G_w\prod_i t_{p(i),\ell_i}}-z_w\right|
 \le e^{b_w v} e_w+
       \big(e^{b_w v}-1+8 b_w\delta\big)|z_w| .                 \tag{2}
$$

If the $r$ are positive to begin with, drop $8b_w\delta$ and use
only the inverse pairs, for **any** set of lengths. At fixed words
(2) is additive even at zeros. It describes exact measurements
with finite scaling bias. Relative errors in the auxiliary readouts
require additional allowance as given below.

**⟨1⟩1.** All witnesses are connected sphere words with strictly
positive real raw overlaps.

> **⟨2⟩1.** The three total ramifications on the $k$ letters sum
> to $2k-2$ in $D_{pq,k},T_k$ and on four letters to six in $U$.
>
> **Proof.** The inverse pairs have two full cycles. For $T_k$,
> $ab=(1\,\ldots\,k)$ and the defects are $k-2,1,k-1$.
> For $U$, $ab=(1\,3)$ and the defects are $3,2,1$. There is a
> full cycle in every case. Apply P3-TRIPLE step 3.
>
> **⟨2⟩2.** An inverse pair has value $\operatorname{Tr}\rho_D^k>0$
> for the intervening arc $D$ with just these endpoints.
>
> **Proof.** Relabel so only this arc is permuted. Tracing the
> other two gives one density matrix per sheet and the cycle
> contracts them in a single trace.
>
> **⟨2⟩3.** For $\rho=\operatorname{Tr}_A|\psi_N\rangle\langle\psi_N|$
> on $BC$, with marginals $\rho_B,\rho_C$,
> $$
> W(T_k)=\operatorname{Tr}\big(\rho^{k-1}(I_B\otimes\rho_C)\big),
> \qquad
> W(U)=\operatorname{Tr}\big[(\rho(\rho_B\otimes I_C))^2\big].
> $$
>
> **Proof.** With the spelling above the contracted entries are
> $\rho_{b_jc_j,b_{a(j)}c_{ab(j)}}$. For $T_k$ the first $k-2$
> factors link both labels to the next copy. The next reads
> $(b_1,c_k)$, and the last traces its own $B$ and reads $c_1$.
> This gives the first trace. For $U$, $c_2,c_4$ are traced on
> their own copies, inserting $\rho_B$ between the two remaining
> $\rho$ entries. Copies one and three exchange $C$, giving the
> second trace.
>
> **⟨2⟩4.** Both traces in step 3 are strictly positive.
>
> **Proof.** Positivity and the marginal kernel imply
> $\operatorname{supp}\rho\subset\operatorname{supp}\rho_B
> \otimes\operatorname{supp}\rho_C$. Indeed a zero marginal
> expectation is a sum of nonnegative diagonal expectations, each
> forcing a kernel vector. In the first trace the second operator
> is positive definite on the support of the first in the sense
> of its quadratic form. In the second use the squared
> Hilbert–Schmidt norm of
> $(\rho_B^{1/2}\otimes I_C)\rho(\rho_B^{1/2}\otimes I_C)$,
> which is nonzero.
>
> **⟨2⟩QED.** Steps 1–4 establish all witness claims.

**⟨1⟩2.** At each length $k$ there is a common sign $s_k$
within $8\delta$ of every phase $u_{p,k}=r_{p,k}/|r_{p,k}|$.

**Proof.** By step 1 and (1) the product of phases on any witness
is within $2\delta$ of one. Indeed its product with $1+\epsilon_w$
is positive real and has modulus within $\delta$ of one. For any
two distinct junctions $u_{p,k}u_{q,k}$ has that bound. The square
of one phase is the product of two such pair phases divided by
the third, so differs from one by at most $6\delta$. Its distance
to the nearer sign is at most $6\delta$, since the distance to the
farther sign is at least one. Each other phase differs from that
same sign by at most $8\delta$, by the pair bounds.

**⟨1⟩3.** With $s_N=s_2$, necessarily $s_k=s_N^{k-1}$. On any word
the product of phases differs from one by at most $8b_w\delta$.

**Proof.** At $T_k$ the product $s_{k-1}s_2s_k$ is within
$26\delta<2$ of one. It is one, forcing the recursion. In the
restricted set, $U$ similarly gives $s_4s_2^3=1$ since $34\delta<2$.
The product of all signs is one because the product of the relative
permutations is identity and a cycle of length $k$ has sign
$(-1)^{k-1}$. Telescope the remaining unit phases using step 2.

**⟨1⟩4.** For the positive calibrations,
$|\log(t_{p,k}/|r_{p,k}|)|\le v$.

**Proof.** Each inverse pair has positive $Y$ and magnitude
$|r_{p,k} r_{q,k}||1+\epsilon|$. The last factor has log magnitude
bounded in absolute value by $-\log(1-\delta)$. Substitute the
three pairs in the displayed square root. If each pair measurement
is multiplied by a positive factor with log magnitude bounded by
$\nu$, replace $v$ by $v+3\nu/2$. This extra error does not enter
the phase argument, which concerns the true spin contractions.

**⟨1⟩5.** Equation (2) holds.

**Proof.** The product of true factors divided by the product of
the positive calibrations has modulus between $e^{-b_wv}$ and
$e^{b_wv}$. Its difference from one is bounded by the maximal
modulus change plus the phase bound of step 3. Apply (1).
For positive true factors step 4 suffices by itself. A separate
absolute error in a numerator is divided by the actual positive
divisor used there.

**⟨1⟩QED.** Steps 1–3 prove the spin phase constraint, and steps 4–5
give calibration and stability. The sign of an individual even-cycle
factor is a local gauge here. Complex **closed** amplitudes remain
complex. In particular no interferometric phase at positive genus
has been inferred from real sphere values.

## Scope

All lengths may be tested in increasing finite lists with the lattice
limit first at each fixed list. The argument does not prove (1) for
an arbitrary microscopic state. It shows that within that model the
finite spin witnesses remove even drifting scalar phases without any
additional high-genus positivity premise. For $m=1$ there are only
fixed points and empty calibration products.
