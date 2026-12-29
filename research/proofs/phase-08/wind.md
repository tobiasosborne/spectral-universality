# P8-WIND · How can a threshold count be checked with integers?

[Register](../../dag.md#p8-wind) · [Count theorem](count.md)

**Inputs.** Use [P8-COUNT](count.md), steps 1–3, with rational
centres and nonnegative rational radii through $M\ge1$, and a rational
cut $0<t\le1$. The hypothesis is a nonempty spectral box. The default
tail uses only trace $\le1$. An optional rank cap $M$ must be supplied
independently. A rational upper bound on the determinant error valid
for $|x|\ge t$ may instead be imported with its proof. For the bit
bound take every input numerator and denominator to have at most $B$
bits including signs. Use arithmetic with reduction to lowest terms.

**Output.** The [exact implementation](certify.py) returns a count
certified for every spectrum in the box or reports an unresolved cut.
Its half-plane version of P8-COUNT has the same uniform guarantee
with the same determinant error bound. A loose bit upper bound per
cut is $O(M^{16}(B+\log(2M))^3)$, with no inverse distance to a
numerical zero. The statement concerns the algorithm. The script
and [its tests](test_certify.py) are reproducible aids, without
a formal verification claim.

**⟨1⟩1.** With $R=1/t$ compute $P$ by P8-COUNT (1) and let
$b_0=1$, $b_n=n^{-1}\sum_{k\le n}\epsilon_k b_{n-k}$. Use
$$
 E_*=\sum_{n=1}^M R^n\sum_{j=1}^n b_j/(n-j)!
      +\frac{R^{M+1}}{(M+1)!}\frac1{1-R/(M+2)}.               \tag{1}
$$
Replace the last term by zero for rank at most $M$. If $R\ge M+2$
without the rank input, one may reject immediately.

**Proof.** The $b_n$ are the exponential series coefficients used
to majorize the noisy formal factor in P8-COUNT step 1. Convolve with
$1/j!$ and charge only the terms through $M$. For the tail use the
first omitted term and the largest subsequent ratio. The resulting
bound is valid on the whole indicated exterior. Whenever the generic
factorial bound in P8-COUNT can be below one, $R<M+2$. In that range
one may take the smaller of the geometric bound and
$3^{\lceil R\rceil}R^{M+1}/(M+1)!$.

**⟨1⟩2.** On the line $x=t+iu$, write $P(x)=U(u)+iV(u)$.
With an error bound $0\le D_*<1$ as in step 1, form
$$
 F(u)=U(u)^2+V(u)^2-D_*^2(t^2+u^2)^M.
$$
Pass if $F(0)>0$ and $F$ has no real roots. The certified count is
the number $n_+$ of roots of $P$ with real part strictly greater
than $t$, with multiplicity.

**Proof.** Passage is exactly the strict squared modulus inequality
on the entire vertical line. Close it in the right half-plane by
a sufficiently large semicircle centred at $t$. There
$P(x)/x^M\to1$ uniformly as the radius increases, hence its modulus
is eventually $>D_*$. The homotopy argument of P8-COUNT step 2
works on this contour. The vertical-edge estimate of its step 3
holds at **all** real $u$, so its step 4 also works for this test
whenever the error bound used satisfies (4).

**⟨1⟩3.** For a nonconstant real rational polynomial $f$ of degree
$d$, write $S(g;f)$ for the signature of
$$
 \left(\operatorname{tr}_{\mathbb Q[u]/(f)}
           \mathrm{Mult}(g u^{i+j})\right)_{0\le i,j<d}.
$$
This is the sum of $\operatorname{sign}g$ over the **distinct**
real roots of $f$. In particular use $S(1;F)$ in step 2.

**Proof.** This is [P8-HER, Theorem 5.1.3](../../glossary.md#p8-her)
after dividing $f$ by its leading coefficient. Directly, the trace
of multiplication by any polynomial is the sum of its values at
complex roots weighted by multiplicities, by triangularization on
each local algebra. For a test polynomial $v$ of degree $<d$ the
quadratic form is thus a sum of $m_z g(z)v(z)^2$. Evaluation onto
the real values and one complex value per conjugate pair is surjective
by interpolation. Nonzero conjugate pairs contribute one positive and
one negative square, each real point contributes its sign once, and
the evaluation kernel contributes only zero directions.

**⟨1⟩4.** For some integer $1\le s\le 2M+1$, $f=U-sV$ has only
simple **real** zeros, meaning that all its real zeros are simple.
Test by $S(1;f)=S((f')^2;f)$. Set $g=V+sU$. Then
$$
 n_+=\frac{M+S(f'g;f)}2 .                                    \tag{2}
$$

**Proof.** Both $f$ and $g$ have degree $M$ because the leading
coefficient of $P(t+iu)$ is $i^M$. By step 2 no real point has
$U=V=0$. Each repeated real zero requires $V\ne0$ and a critical
point of $U/V$ giving that slope. If the ratio is nonconstant its
derivative numerator has degree $\le2M-1$. If constant, avoid that
one slope. A vanishing $V$ polynomial also causes no problem, since
then $U$ is nonvanishing on the line. Step 3 supplies the test.

As $u$ runs from $-\infty$ to $\infty$, the continuous argument
change of $(1+is)P(t+iu)$ is $\pi(M-2n_+)$ by factoring $P$.
Away from zeros of $f$, use $\arctan(g/f)$ modulo $\pi$. Its two
end limits agree. At each zero the continuous adjustment is
$-\pi\operatorname{sign}(f'g)$, since the argument crosses the
imaginary axis with derivative $-f'/g$. Summing gives (2).

**⟨1⟩5.** The rational computation has the stated polynomial bit
bound for (1) or a supplied rational $D_*$. Larger bounds may report
an unresolved cut immediately.

**Proof.** Put $b=B+\log(2M)$ and clear the input denominators by
their product $Q$ with $O(MB)$ bits. In both Newton recursions the
$n$th denominator divides $n!Q^n$, and magnitudes are bounded by
$(1+2^B)^n$ by induction. Substitution, factorials, (1) and the
fixed products of polynomials in steps 2–4 admit common denominators
and integer coefficients of $O(M^2 b)$ bits, using $Q^{O(M)}$,
a fixed power of $(M+2)!$ and the single geometric denominator.
Expand $3^{\lceil R\rceil}$ only when $R<M+2$.

For degree $O(M)$, compute traces of powers through degree $O(M)$
by the monic Newton recurrence, counting complex multiplicities.
After clearing common denominators the entries have $O(M^3 b)$
bits. Indeed successive power sums have denominators dividing
successive powers of the leading integer coefficient and magnitudes
bounded by the degree times the corresponding power of one plus the
largest absolute monic coefficient. This last root bound follows by
the geometric series. Take Schur complements at a nonzero diagonal,
or at a two-by-two off-diagonal pivot if the diagonal is zero.
Congruence adds the pivot signature, the second kind having signature
zero. Reduced entries are ratios of minors of the initially cleared
matrix, by the bordered determinant formula. Their bit lengths are
$O(M^4 b)$ by expanding determinants. A bounded number of operations
between reductions preserves that order. There are $O(M^3)$ rational
operations per trial and $O(M)$ trials. Even charging cubic bit cost
per reduced arithmetic operation gives the claimed bound.

**⟨1⟩QED.** Steps 1–2 transfer the count to one polynomial.
Steps 3–4 compute it exactly. Step 5 gives the cost. Every rejection,
including equality in the modulus test, is inconclusive. The scheme
can check a supplied certificate by recomputation. It does not infer
a rank cap from numerical output.
