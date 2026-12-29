# P5-HANKEL · Can a scalar cut divisor identify a Hankel profile?

[Register](../../dag.md) · Proposed

**Inputs.** Let $f$ be entire, with some constants $c,C>0$, $p\ge1$
such that
$$
 |f(z+t)|\le C\exp(C(1+|z|)^p-ct)
 \quad(z\in\mathbb C,\ t\ge0).
 \tag{1}
$$
Consider the additive Hankel operator $H_{f,s}$ with kernel
$f(s+x+y)$ on $L^2(\mathbb R_+)$ in fixed coordinates. No complex
conjugation is taken. Write $H_s=H_{f,s}$, $f_s(x)=f(s+x)$ and
$$
 D_\pm(s)=\det(I\pm H_s),\quad D(s)=\det(I-H_s^2),\quad
 r_f=\partial_s\log(D_-/D_+).
 \tag{2}
$$
Supply just the full zero divisor in $s$ of $D$. Use
[P5-DIV](divisor.md), [P5-FRED](../../glossary.md#p5-fred) and,
for the sparse version, [P5-SPARSE](sparse.md).
[P5-BOTH](../../glossary.md) Lemma 2.2 contains a general forward
derivative identity. The symmetric specialization is derived below.

**Output.** The divisor recovers $f$ up to exactly $f\mapsto-f$,
including the zero profile. It determines both $D_\pm$ up to
interchange and all normalized determinants obtained from the
recovered profile, subject to that sign. In particular
$$
 -(\log D)''=r_f^2,\qquad
 r_f(s)=\big((I-H_s^2)^{-1}f_s\big)(0)
 \tag{3}
$$
where the inverse exists, with meromorphic continuation. At each
zero, with $d=\operatorname{Res} r_f$, the three orders are
$$
 \operatorname{ord}D=d^2,\qquad
 \operatorname{ord}D_-=(d^2+d)/2,\qquad
 \operatorname{ord}D_+=(d^2-d)/2 .
 \tag{4}
$$
The square condition alone is insufficient for realization. Recovery
uses a contraction with an explicit tail norm and requires no
polynomial differential law for $f$.

**⟨1⟩1.** The operators are trace-class entire, and all three
determinants are entire of finite order with right limit one.

> **⟨2⟩1.** Uniformly for $|s|\le R$ there is a rank-one expansion
> indexed by $n,j\ge0$ with term trace norms bounded by
> $C_1 e^{C_1(1+R)^p}e^{-cn}2^{-j}$.
>
> **Proof.** Restrict $x$ to $[n,n+1)$ and expand
> $f(s+n+y+(x-n))$ at $x=n$. Cauchy's inequality on the circle
> of radius two gives the displayed bound on the $j$th coefficient
> times $e^{-cy}$ by (1). The $x$ factor is the indicator times
> $(x-n)^j$. Take the product of the two $L^2$ norms and absorb
> fixed constants. Summability and local holomorphy in trace norm
> follow. On unit discs at real $s\to+\infty$ the same estimate
> has prefactor $O(e^{-cs})$, by including the real translation
> in $t$ in (1).
>
> **⟨2⟩2.** $\log^+|D_\pm(s)|=O((1+R)^{3p})$ for $|s|\le R$.
>
> **Proof.** Keeping $n,j\le L(1+R)^p$ for a sufficiently large
> constant $L$ costs trace norm at most one by ⟨2⟩1. The sum of
> singular values beyond that rank is at most one by rank
> approximation. Bound the determinant by the product of one plus
> each singular value using exterior powers. The first
> $O((1+R)^{2p})$ factors cost $O((1+R)^p)$ each in the log by
> ⟨2⟩1.
>
> **⟨2⟩QED.** The determinant is continuous in trace norm and
> entire along holomorphic operator families by locally uniform
> finite-rank approximation. Multiplicativity gives $D=D_-D_+$.
> The trace norm bound on the right gives the stated normalizations.

**⟨1⟩2.** The second identity in (3) holds on a far right tail.

**Proof.** On this tail $\|H_s\|_1<1$. For every $m\ge1$,
$$
 \partial_s\operatorname{Tr}H_s^m=-\tfrac m2 H_s^m(0,0).
$$
Indeed in the cyclic trace integral translate every variable by
$s/2$, so only the lower endpoints move. Equivalently differentiate
the product by half the sum of the spatial derivatives and integrate
by parts. Each endpoint gives the same open chain. This includes
$m=1$, using the diagonal trace integral justified by ⟨1⟩1 or
continuous-kernel compression. Exponential bounds and their Cauchy
derivatives justify the integrations. Subtract the two trace log
series. The odd terms give
$r_f=\sum_{l\ge0}H_s^{2l+1}(0,0)$, equal to (3) by the Neumann
series. Continuous evaluation here uses the row integral after
the zeroth term. Termwise differentiation is legitimate on compact
subsets of the small trace-norm region by holomorphy.

**⟨1⟩3.** The first identity of (3) and the orders in (4) follow.

**Proof.** Write $K=H_s^2$, $g=(I-K)^{-1}f_s$, and use the bilinear
pairing $(a,b)=\int_0^\infty a b$. Integration at the inner endpoint
gives
$\partial_s K=-f_s\otimes f_s^{\mathsf T}$ and
$(\partial_x+\partial_y)K(x,y)=-f_s(x)f_s(y)$.
On the tail differentiate the log determinant and the inverse to get
$$
 h=(\log D)'=(f_s,g),\qquad h'=2(f_s',g)-h^2 .
$$
Here $f_s'$ is also the spatial derivative. Use $f_s=g-Kg$ to
differentiate in the spatial variable. Symmetry of $K$ under transpose
and the preceding kernel identity give
$2(f_s',g)=-g(0)^2+h^2$. Both $g$ and its first spatial derivative
decay exponentially there by the integral equation. Thus (3) holds
on a tail. Both logarithmic expressions continue meromorphically,
and the inverse expression agrees wherever invertible by analytic
continuation on the complement of the discrete zeros. At a zero of
$D$ the first identity makes its order the square of the difference
of the two orders from the ratio in (2). Their sum is that order,
giving (4).

**⟨1⟩4.** Recover $D$ and the signed alternatives for $r_f$.

**Proof.** Apply P5-DIV ⟨1⟩3–4 to ⟨1⟩1. If no growth exponent
is known, any two candidates have a common bound for some integer
exponent, giving uniqueness. For a convergent product choose any
genus $g$ with $\sum_{a\ne0}|a|^{-g-1}<\infty$ over the zeros and determine the unknown
polynomial by a finite-degree tail calibration when a bound is
given. Alternatively the degree can be eliminated without knowing
it. On a zero-free far real ray lift the log of this product.
Its difference from a log tending to zero is a polynomial by
P5-DIV (2) with a large enough degree, since changing a converging
genus adds only a polynomial. Search integer degrees for a polynomial
leaving a remainder with a finite limit, using the descending
coefficient limits in P5-DIV ⟨1⟩4. This is an exact limiting
prescription, without a finite stopping certificate from samples.
On the model the meromorphic square root of $-(\log D)''$ exists
and is unique up to sign unless zero. The sign swap corresponds
to $f\mapsto-f$. The two factors also follow by integrating
$(h\pm r_f)/2$ on the tail with right limit one and continuing.

**⟨1⟩5.** The signed $r_f$ determines the profile on a sufficiently
far real right tail, with a uniform contraction estimate.

**Proof.** On $s\ge S$ take the norm
$\|v\|_*=\sup e^{c(s-S)}|v(s)|$ on continuous functions.
A profile with faster decay also belongs to this space. For general
$v$ write $B_{2l+1}(v)(s)=H_{v,s}^{2l+1}(0,0)$ by its open-chain
integral, with $B_1(v)=v$. On a ball of radius $M$,
$$
 \|B_{2l+1}(v)\|_*\le M\theta^{2l},\qquad
 \operatorname{Lip}_* B_{2l+1}\le(2l+1)\theta^{2l},
 \quad\theta=M/(2c).
 \tag{5}
$$
Every internal variable occurs twice, giving $1/(2c)$ upon
integration. For the difference telescope one factor at a time.
Choose $\theta\le1/4$. For $\|r\|_*\le M/2$ iterate from zero
$$
 v\longmapsto r-\sum_{l\ge1}B_{2l+1}(v).
 \tag{6}
$$
The sum has norm at most $M\theta^2/(1-\theta^2)$ and Lipschitz
constant at most
$L=(1+\theta^2)/(1-\theta^2)^2-1<1$.
Thus (6) preserves the ball and converges, with error at most
$M L^j$ after $j$ iterations. Two such inverse tails differ by
at most $\|r_1-r_2\|_* /(1-L)$. The original profile belongs to the
ball and its $r_f$ to the smaller ball for sufficiently large $S$
by (1) and (5). For comparing different rates choose any common
smaller positive rate. For unknown rates one can take $c\downarrow0$
and $S$ sufficiently large at each such rate. The identity theorem
continues the tail to the entire profile.

**⟨1⟩6.** The range and sparse variants have separate tests.

**Proof.** For a proposed divisor require a calibrated finite-order
$D$, a meromorphic square root in ⟨1⟩4 and a tail obeying the
bounds of ⟨1⟩5 for some constants. Require the fixed point to
continue to an entire function obeying (1) with decay at least that
used in the iteration. Then its $r_f$ agrees on a farther tail by
(6), so its determinant and the proposed one have equal second log
derivatives. A ratio $e^{a s+b}$ there is fixed to one by the
normalizations. This gives sufficiency. Necessity follows from
⟨1⟩1–5. The example below
shows why square orders alone are insufficient. For sparse data,
$D-1=O(e^{-2cs})$ on bounded-width right strips by ⟨1⟩1 and the
square in (2). Two profiles of common rate $c$ with distinct-site
discrepancy $\limsup N(R)/R<c/\pi$ therefore give the same scalar
by P5-SPARSE, and the same profile up to sign.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the identities and order constraints,
⟨1⟩4–5 give the inverse with tail bound, and ⟨1⟩6 gives the image
and sparse criteria. The Lipschitz statement requires a coherent
choice of square root and does not bound continuation from noisy
zeros.

## A square-order divisor outside the image

Take $D=(1+e^{-s})(1+2e^{-s})$. It has simple zeros and right
limit one. With $x=e^{-s}$,
$$
 -(\log D)''=-x\frac{3+8x+6x^2}{(1+x)^2(1+2x)^2}.
$$
The quadratic has distinct nonzero roots different from $-1,-1/2$,
so there are simple zeros of this meromorphic function. It has no
meromorphic square root. P5-DIV precludes a different normalized
finite-order representative with that divisor.
