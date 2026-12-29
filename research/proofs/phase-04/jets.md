# P4-JET · What do local changes of coordinates generate?

**Inputs.** Take [P4-MOBIUS](mobius.md), including its maps $B(f)$,
[P4-OPE](products.md) and [P4-FIELD](fields.md). A *centred germ* is a
holomorphic embedding near zero, fixing zero. For $n\ge1$ put
$$
 F_{n,b}(x)=x(1-nb x^n)^{-1/n}
$$
using the root equal to one at zero. Use the algebraic core of finite
joint energy and spin support. Index the two sets of modes as in
[P2-modes](../../glossary.md#p2-modes).

**Output.** Truncations of $B(f)$ for centred germs to $\delta\le M$
are finite-dimensional representations depending only on the $N$-jet
of $f$ for any positive integer $N>M$. They are real analytic in the
jet variables near the identity. There exist operators on the core
with
$$
 B(F_{n,b})=\exp(b L_n+\bar b\bar L_n),\quad n\ge1,\qquad
 L_{-n}=L_n^*,\quad\bar L_{-n}=\bar L_n^*.                        \tag{21}
$$
These are the positive modes for $B$ and their lowering or raising
actions on states, respectively. All nonnegative-mode brackets of
P2-modes hold, also all nonpositive ones and the brackets against
$L_{\pm1},\bar L_{\pm1}$. Opposite large indices require a second
argument. No differentiability or finite-jet hypothesis on the scalar
data is imposed.

**⟨1⟩1.** A centred germ maps each bounded energy subspace to itself.
On the diagonal energy blocks it acts by $R(f'(0))$ of (16).

**Proof.** For $r>0$ put $f_r(x)=f(rx)/r$. This converges smoothly
on a fixed small disc to $x\mapsto f'(0)x$ as $r\downarrow0$.
P4-FIELD ⟨1⟩6 and P4-OPE (14) give convergence of each matrix
element. By P4-MOBIUS (16) the block from dimension $\delta$ to
$\delta'$ is multiplied by $r^{\delta-\delta'}$. This proves both
claims. Composition of centred germs is exact on each truncated space
because the inner germ fixes zero and the disc in (16) may be arbitrarily
small. The inverse germ gives the inverse map.

**⟨1⟩2.** On $\delta\le M$, a germ $f(x)=x+O(x^{N+1})$ acts trivially
for $N>M$.

**Proof.** On this finite space $U=B(f)$ is unipotent. Its finite
logarithm strictly lowers dimension and
$\log B(f_r)=R(1/r)(\log U)R(r)$. If an entry lowering dimension by
$d>0$ were nonzero, then $d\le M<N$. Take $k_r=\lfloor r^{-d}\rfloor$.
The iterates $f_r^{\circ k_r}$ tend to the identity on a fixed disc
in all smooth norms on a smaller disc. Indeed, on a disc of radius two
for small enough $r$ the displacement of one iterate is $O(r^N)$.
Starting in the unit disc, all intermediate images stay in that larger
disc by $k_r r^N\to0$, and Cauchy estimates give derivative convergence.
Thus $B(f_r^{\circ k_r})\to1$ entrywise by the same continuity as in
⟨1⟩1. But its finite logarithm has the indicated entry multiplied
by $k_r r^d\to1$, a contradiction. Germs agreeing through degree $N$
differ by composition with just such an $f$.

**⟨1⟩3.** Formula (21) defines compatible operators on all truncations.
$L_n$ lowers $(D,S)$ by $(n,n)$ and $\bar L_n$ by $(n,-n)$.

**Proof.** The germs $F_{n,b}$ compose by addition of $b$, as seen by
taking the inverse $n$th power. Their matrices are unipotent on
truncations. Taking the finite logarithm and using continuity gives a
real-linear function $bL_n+\bar b\bar L_n$ with commuting coefficients.
Conjugation by the dilation $\lambda$ replaces $b$ by $\lambda^{-n} b$,
giving the two grade shifts as in P4-MOBIUS ⟨1⟩2. They preserve the
finite-energy core, with adjoints there because each target block has
only one possible source grade. The case $n=1$ agrees with (18).

**⟨1⟩4.** On any fixed truncation the representation is real analytic
near the identity. Its differential for the holomorphic direction
$x^{n+1}$ is $L_n$ with the corresponding conjugate direction $\bar L_n$.

**Proof.** Factor off the derivative at zero by a dilation. For the
remaining jet eliminate successively the coefficients of $x^2,\ldots,x^N$
by composition with $F_{n,b}$, since this germ starts with
$x+b x^{n+1}$ and leaves all lower coefficients unchanged. These
operations are analytic in the jet variables, as are the finite
exponentials in (21) and the dilation in (16) in real coordinates
near the identity. Step ⟨1⟩2 discards the residual germ. For $n=0$
the differential is $(L_0,\bar L_0)$ from the dilation formula.

**⟨1⟩5.** The nonnegative-mode brackets and their adjoints hold.

**Proof.** For $m,n>0$, the coefficient of $ab$ in the difference
between $F_{m,a}\circ F_{n,b}$ and $F_{n,b}\circ F_{m,a}$ is
$(m-n)x^{m+n+1}$ by substitution. The constant and first-order terms
agree. Thus by ⟨1⟩4 the difference of the matrix coefficients of
$ab$ is $(m-n)L_{m+n}$, and by multiplication it is $[L_m,L_n]$.
Here and below expand in real variables, equivalently in parameters
and their conjugates as formal independent variables. The barred
coefficient gives the barred bracket and the mixed difference vanishes.
The grade changes give the zero-mode brackets. Pairing on the core and
taking adjoints gives the nonpositive-mode relations.

**⟨1⟩6.** The brackets with translations and their adjoints hold.

**Proof.** Write $f=F_{n,b}$ and $g(x)=f(x+a)-f(a)$ for small $a,b$.
Then (16) gives $B(f)T(a)=T(f(a))B(g)$. For the left side in fixed
matrix elements there is an honest Taylor expansion near zero.
Indeed the intermediate entries from (17) are monomials. By (21),
those in the other factor are also monomials in $b,\bar b$, since
the grade changes fix both exponents. Absolute convergence at small
positive $|a|,|b|$ from (16) therefore majorizes the series on smaller
polydiscs. The right side in each matrix entry is finite because
$g$ fixes zero and the translation is triangular. Now
$$
 g(x)=x+b\big((x+a)^{n+1}-a^{n+1}\big)+O(b^2),\qquad
 f(a)=a+O(b a^{n+1}).
$$
The mixed holomorphic term in $B(g)$ is $(n+1)ab L_{n-1}$ by
⟨1⟩4, including $n=1$. Compare coefficients to obtain
$[L_n,L_{-1}]=(n+1)L_{n-1}$. Barred and mixed comparisons give the
remaining relations with translations. Take adjoints for the brackets
with the positive index one.

**⟨1⟩QED.** The jet claim follows from ⟨1⟩1–4, the indicated brackets
from ⟨1⟩5–6. Only a fixed energy cutoff preceded each differentiation.
The results are compatible on the common algebraic core. In particular
the positive modes here come from the **same chart action** as the
products of P4-OPE. A simultaneous primary transforms under a centred
germ solely by its derivative since the factors in ⟨1⟩4 kill no
component of the primary except through their positive-mode terms,
which vanish on it.
