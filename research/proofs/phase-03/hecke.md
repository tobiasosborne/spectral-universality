# P3-HECKE · Which Hecke transform does the experiment measure?

**Inputs.** Let $U$ be any complex function of oriented complex tori up
to biholomorphism, so $U(\tau)$ has weight zero under the full modular
group. No growth or eigenfunction condition. Take $m,k\ge1$ integral.
For the physical assertion let $U=Z$ be the scalar flat amplitude of
[P4-frame](../../glossary.md#p4-frame) and assume (1) of
[P3-LIFT](lifts.md) for a fixed base torus word $f$ and the specified
unramified lifts. At the square use [P3-TORUS](torus.md) and
[P3-periods](../../glossary.md#p3-periods). Require $Z$ nonzero at the
chosen base. For the trace statement also assume the ordinary bosonic
[P2-trace](../../glossary.md#p2-trace) with
[circle](../../glossary.md#circle). Modular invariance is an additional
hypothesis there. Use [HK, (20)–(22)](../../glossary.md#hk) at zero
deformation for the normalization.

**Output.** For $O=\mathbb Z+\tau\mathbb Z$ with $\operatorname{Im}\tau>0$
and $E_L=\mathbb C/L$ define
$$
(T_m U)(\tau)=\frac{1}{m}\sum_{[O:L]=m} U(E_L)
=\frac{1}{m}\sum_{\substack{ad=m\\a,d>0}}\sum_{b=0}^{d-1}
            U\!\left(\frac{a\tau+b}{d}\right).
\tag{1}
$$
This is independent of basis and satisfies
$$
T_mT_k=\sum_{r\mid\gcd(m,k)}\frac1r T_{mk/r^2}.                        \tag{2}
$$
Where the chosen word supplies the base of modulus $\tau$,
$$
R_L=\lim_{N\to\infty}\frac{W_N(f p_L)}{W_N(f)^m}
   =\frac{Z(E_L)}{Z(\tau)^m},\qquad
\frac1m\sum_{[O:L]=m} R_L=\frac{(T_m Z)(\tau)}{Z(\tau)^m}.               \tag{3}
$$
Here $p_L$ is the marked projection to the base torus. This gives
[H1](../../dag.md#h1) conditionally at $i$, with the scale and further
predictions in ⟨1⟩5–6. For an arbitrary modulus without a supplied
word (1)–(2) remain mathematical identities.

**⟨1⟩1.** There are $\sum_{d\mid m}d$ summands before division and every
connected degree-$m$ unramified projection occurs once.

**Proof.** The plane covering and basis arguments of P3-TORUS ⟨1⟩5–6
use only that $O$ is a rank-two lattice. Any oriented change of periods
and scaling transports all sublattices bijectively and preserves the
unmarked source. In the square family, when indexing by ordered sphere
classes instead, each carries weight $4/|D_f^{\rm top}|$ where the deck
group is that of the composite. Thus a repeated source can occur several
times, even after rotation orbits are accounted for. The sum (1) sends
the constant one to $\sum_{d\mid m} d/m$.

**⟨1⟩2.** Fix a final sublattice $M\le O$ of index $mk$. The number of
chains $M\le L\le O$ with $[O:L]=m$ is
$$
\sum_{\substack{r\mid\gcd(m,k)\\ M\subseteq rO}}r .                      \tag{4}
$$

> **⟨2⟩1.** The count decomposes prime by prime into subgroups of order
> $p^b$ in $\mathbb Z/p^\beta\oplus\mathbb Z/p^\alpha$, where
> $b=v_p(k)$, $0\le\alpha\le\beta$, $\alpha+\beta=v_p(mk)$. Here
> $\alpha$ is the largest exponent with $M\subseteq p^\alpha O$.
>
> **Proof.** Apply integer row and column reduction (Smith form) to a
> basis matrix of $M$ in $O$. Its first invariant factor is the gcd of
> all entries and its determinant has modulus $mk$. An intermediate
> $L$ corresponds exactly to $L/M$ of order $k$ in $O/M$. The primary
> parts split by integer projections from the Chinese remainder theorem.
>
> **⟨2⟩2.** The local number is
> $\sum_{t=0}^{\min(\alpha,b,\alpha+\beta-b)}p^t$.
>
> **Proof.** If the first projection has order $p^j$, the intersection
> with the second summand has order $p^{b-j}$. Both cyclic subgroups are
> determined. In the quotient by that intersection the subgroup is the
> graph of a homomorphism from the first projection to the residual
> second summand. There are $p^{\min(j,\alpha-b+j)}$ choices and
> $\max(0,b-\alpha)\le j\le\min(b,\beta)$. Subtract the lower bound
> from $j$ to obtain the stated range and exponent.
>
> **⟨2⟩QED.** The product of these sums is (4), since
> $\alpha+\beta-b=v_p(m)$.

**⟨1⟩3.** Equations (1)–(2) hold including imprimitive lattices.

**Proof.** The first equality with the period sum follows from ⟨1⟩1.
In the composition, sum over final $M$ with coefficient (4) divided by
$mk$. For each contributing $r$, put $M=rM'$ with $[O:M']=mk/r^2$.
The source does not change up to homothety. Thus the coefficient
$r/(mk)$ gives $1/r$ times the operator at that smaller index.
In particular the operators commute. If only cyclic quotients are desired,
write $T_m^{\rm cyc}$ for (1) restricted to those quotients with the
same divisor $m$ in front. The first invariant factor $r$ gives uniquely
$M=rM'$ with $O/M'$ cyclic, so
$$
T_m=\sum_{r^2\mid m}r^{-2}T_{m/r^2}^{\rm cyc},\qquad
T_m^{\rm cyc}=\sum_{r^2\mid m}\mu(r)r^{-2}T_{m/r^2}
$$
by divisor inversion, with $\mu$ the Möbius function.

**⟨1⟩4.** Equation (3) and its tower version use the physical
normalization only at the chosen base.

**Proof.** P3-LIFT (2) gives each summand. A lifted flat metric needs
only a constant area adjustment, with zero Weyl exponent. For any fixed
$m,k$ there are finitely many relevant words, so the common size limit
passes through the sums. Explicitly put $H_j=(T_j Z)(\tau)/Z(\tau)^j$.
For the direct degree-$mk$ ratios the chain sum is
$$
\frac1{mk}\sum_{[O:L]=m}\sum_{[L:M]=k} R_M
=\sum_{r\mid\gcd(m,k)}
 \frac{H_{mk/r^2}}{r\,Z(\tau)^{mk-mk/r^2}} .                           \tag{5}
$$
This follows from (2) by restoring powers of the base. If $Z(E_L)\ne0$
one can instead form $R_M$ by multiplying the ratio above $L$ by $R_L^k$.
Equation (5) remains defined for zero intermediate values. The unmodified
linear relation (2) applies to $Z$ before the base divisions.

**⟨1⟩5.** The square index-two word calibrates all the powers in (3)
and (5). For every nonzero $\alpha\in\mathbb Z[i]$ and $L\le\mathbb Z[i]$
of index $m$, one obtains an out-of-sample identity
$$
R_*:=R_{(1+i)\mathbb Z[i]}=1/Z(i),\qquad
R_{\alpha L}=R_L\, R_*^{m(|\alpha|^2-1)}.                              \tag{6}
$$

**Proof.** Multiplication by $\alpha$ scales covolume by $|\alpha|^2$
and preserves the conformal class. Apply (3), first to the rotated
square of index two and then to $L,\alpha L$. The calibrator is
$d=2,a=b=1$ in the period notation. These predictions use compatible
sewing for the target words and can be tested without fitting those words.
Under the ordinary trace law the largest square thermal eigenvalue is
$p_0=e^{\pi c/6}/Z(i)$ by uniqueness of the dimension-zero vacuum.
Thus if $p_0$ is supplied, $c=(6/\pi)\log(p_0/R_*)$.

**⟨1⟩6.** Under the integral-spin trace law the unnormalized transform
separates divisibility of spin.

**Proof.** Write $\tau=x+iy$. The finite sum in $b$ gives
$d\,1_{d\mid s}$ for spin $s$. Absolute convergence follows from the
heat bounds at the finitely many heights $ay/d$. Thus
$$
(T_m Z)(x+iy)=\sum_{ad=m}\frac1a
\sum_{\Delta,s:\,d\mid s}g_{\Delta,s}
 e^{-2\pi (ay/d)(\Delta-c/12)} e^{2\pi i(ax/d)s},
$$
where $a,d>0$ and $g_{\Delta,s}$ counts the states of the indicated
dimension and spin. At $\tau=i$ each block is real nonnegative. Keeping
the individual $b$ values instead permits every spin residue by inserting
$e^{-2\pi i b t/d}$ in the sum. The sign follows from the ordered periods
of P3-TORUS, with the physical trace sign assumed as stated.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the geometric transform and convolution,
⟨1⟩4 its conditional measurement, and ⟨1⟩5–6 calibration and spin filters.

## Scope

Equations (3), (5) and (6) use only fixed words before taking the size
limit. They neither make $Z$ an eigenfunction nor implement a Hecke
action on microscopic states. An anomalous or framed amplitude without
a specified scalar descent does not satisfy the input type of (1).
