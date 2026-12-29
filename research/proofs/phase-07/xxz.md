# P7-X1 · Transfer from free inhomogeneous counting to interacting replicas

**Standing.** Proposed answer to the physical challenge
[X1](../../dag.md#x1). There is a lift in this scaling, with a
non-Gaussian correction at the first subleading order. The proof uses
spin dynamics on both sides. [P7-X](sector-lift.md) explains why a
statement about arbitrary states with the same counts would fail.

## Two preparations

**Inputs.** In both cases use the Pauli bond, right tail, order of
thermodynamic limit, $x=\lfloor4t+s\ell\rfloor$ and carrier and cell
embedding of [P7-REM](removal.md), [P7-front](../../glossary.md#p7-front)
and [P7-EDGE](edge.md), with $\ell=(2t)^{1/3}$,
$\Delta=\kappa/\sqrt\ell$, $\gamma=4\kappa^2$. The positive half-line
starts down. Fix $0\le\nu\le1$. The two experiments are

* $I$, the XXZ bond at anisotropy $\Delta$ and constant left up-spin
  probability $\nu$ independently at every site.
* $F$, the XX bond at anisotropy zero, with independent up-spin
  probabilities $\nu(1-\nu)+\nu^2 e^{-4\Delta^2 j}$ at sites
  $-1-j$, $j\ge0$. Here $\Delta$ controls preparation only.

First take the infinite reservoir at each time. Then $t\to\infty$,
uniformly for real $s$ and positive $\kappa$ in arbitrary fixed compact
sets. Use [charge](../../glossary.md#charge). Imported modules are
[P7-STAT](static.md), [P7-REM](removal.md), [P7-SAD](saddle.md),
[P7-TRUNC](triangular.md), [P7-EDGE](edge.md), [P7-X](sector-lift.md)
and [P7-PAR](parity.md). The static determinant underlying P7-STAT
is due to [Krajnik](../../glossary.md#p7-krs). The
[free formula](../../glossary.md#bc) (2.19) motivates the comparison.

**Output.** Let $f(s,a)$ be the limit of ordinary counting
$Z^F_1(1+a)$, normalized by $f(s,0)=1$. It is
$\det(I+aK)$ with $K=L_{\mu,s}$ of P7-front. Thus $a$ here is
**minus** the coupling of [P5-weight](../../glossary.md#p5-weight).
For every integer $n\ge1$ and $|\zeta|\le1$,
$$
 Z_n^I(\zeta)
 =\prod_{\xi^n=(-1)^{n-1}\zeta} f(s,\xi-1)
   +O_n(\ell^{-1})
 =\det\big[(I-K)^n+\zeta K^n\big]+O_n(\ell^{-1}).
 \tag{1}
$$
Count roots with multiplicity. The estimates hold simultaneously
in $n$ at $\nu$ bounded below by a positive constant. The same
formula holds with $Z_n^F$ on the left. Both embedded states converge
in trace norm to $R(K)$, with errors $O(\ell^{-1/2})$ for $I$ and
$O(\ell^{-1})$ for $F$. For the pure wall $\nu=1$ the leading
**difference** of parity probes in $I$ is predicted by ordinary counts
in $F$ alone. Put $\mu_1(s)=f_a(s,0)$. Then
$$
 Z_2^I(-1)-Z_1^I(-1)=\ell^{-1}
 \left[-\gamma f_{aa}
 +\tfrac12\big((\mu_1-1)f_s-\mu_1' f-f_{as}\big)\right]_{a=-2}
 +O(\ell^{-3/2}).
 \tag{2}
$$
In $F$ the same difference is **exactly zero** at every time. In $I$
the coefficient is strictly negative when $\|K\|<1/2$, for example
when $0<\mu_1<1/2$. Only the limiting counting function and its
specified derivatives enter (2). Derivatives are taken **after**
the scaling limit. No differentiation of a lattice floor is required.

## Proof

**⟨1⟩1.** The static identity needed for the interacting calculation
holds for the given preparation.

**Proof.** The generating functions in P7-REM (5) are precisely those
of P7-STAT. Its (1) is (S) of P7-SAD, for all finite $k$ and each
$\Delta$ including the moving value here. It is an exact germ, so
no interchange between $k$ and a reservoir limit is needed in applying
the growing-order estimates. P7-EDGE now proves the stated error
bounds for the state and charged determinants in $I$, and P7-PAR
gives the parity expansion there. This uses the finite spin model
and the static calculation, without the counting limit as a premise.

**⟨1⟩2.** Experiment $F$ is an independent occupation state on
the spin tail in the ordered basis at every time. Its carrier-rotated
one-particle kernel is the one-pair integral of P7-REM (2) with
$$
 \mathcal W^F_1(w,z)
 =\frac{\nu(1-\nu)}{1-wz}
  +\frac{\nu^2}{1-e^{-\gamma/\ell}wz}.
 \tag{3}
$$

**Proof.** At zero anisotropy the triplet column $-$ of P7-REM
reduces to $z(1-2n)$ on that same row and $S|-\rangle=\sigma^-$.
Thus $a_p=\sigma^-_p\prod_{j>p}(1-2n_j)$, the right-oriented
Jordan–Wigner annihilator. On a finite reservoir these operators
anticommute by the spin relations and evolve linearly by P7-REM (4).
An occupied set gives a wedge of orthonormal one-site orbitals.
For independent occupations the expectation of the product with
$k$ bra and ket removals is a determinant of one-pair expectations.
Indeed expand the linear forms on the site basis. Distinct indices
must match as sets, with the permutation sign, and their occupation
probabilities multiply. This is the determinant expansion by minors.
Summing the initial one-pair contributions $(wz)^j$ with the
preparation weights gives (3) as the reservoir recedes.

The norm-limit argument of P7-REM ⟨1⟩1,5 applies unchanged, since
it uses convergence of initial local expectations and vacuum to the
right. The one-pair operator is a compression of a unitary conjugate
of a diagonal contraction by the one-particle hopping, hence a positive
contraction. The small-circle bound in P7-REM proves finite trace.
Now $C=C^{B_t}$ after carrier rotation at every order, so
P7-TRUNC (2) with $L\to\infty$ gives the **spin** state $R(B_t)$
in these coordinates. This step avoids any identification of a
spin permutation with a fermionic swap.

**⟨1⟩3.** After embedding, the free one-pair operator differs from
$K$ by $O(\ell^{-1})$ in trace norm.

**Proof.** Use the one-pair argument of P7-SAD ⟨1⟩1–2,4–6.
Here the full circle $|z|=e^{-d/\ell}$ is admissible by (3).
At $w=i e^{-u/\ell}$, $z=-i e^{-v/\ell}$ the two scaled
denominators are $\ell(1-e^{-c/\ell})$ with
$c=u+v$ or $c=u+v+\gamma$. Their inverses equal $1/c+O(\ell^{-1})$
on the windows, by the Taylor series of $1/(1-e^{-y})-1/y$
at zero. The remaining cell, floor and phase errors are
$O(\ell^{-1})$ under the same Gaussian bound. The Laplace weight is
exactly that of P7-front. The claimed free-state and moment bounds
now follow from P7-EDGE ⟨1⟩4,6–7 or the telescoping trace estimate.
P7-X ⟨1⟩1 gives the exact free parity equality, including at a zero.

**⟨1⟩4.** The map in (1) is a composable operation on analytic functions
of fugacity.

**Proof.** For an entire function $g$ set
$(N_n g)(\zeta)=\prod_{\xi^n=(-1)^{n-1}\zeta}g(\xi)$.
This is single-valued and holomorphic off zero by local roots and
symmetry. Local boundedness gives the removable value $g(0)^n$.
One has $N_1=1_{\rm op}$, $N_m N_n=N_{mn}$ by composing the
root multisets, and $N_n(g_1g_2)=N_ng_1\,N_ng_2$. On one mode
$N_n(1-\lambda+\lambda\zeta)=(1-\lambda)^n+\lambda^n\zeta$.
Apply this to $g(\zeta)=f(s,\zeta-1)$ by compact convergence of
the product. The output value at one is the purity of order $n$,
so there is no additional division by it. The input values inside
the physical disc suffice there, and the extension of the **limit**
is fixed by the determinant. This completes (1).

**⟨1⟩5.** The scalar differential expression in (2) equals
$\mathcal P$ of P7-PAR (1).

**Proof.** Write $F_i(a)=\prod_{l\ne i}(1+a\lambda_l)$ and use
$F_{ij}$ for the product excluding $i,j$. As in P7-PAR ⟨1⟩1,3,
the first derivative of the determinant in the cut direction uses
only the diagonal entries $-d_i$ of the kernel derivative in the
current eigenbasis. This follows by diagonal sign invariance and
finite compression, including at zeros. Thus
$f_s=-a\sum_i d_iF_i$, $\mu_1'=-\sum_i d_i$,
$f_{as}=-\sum_i d_i(F_i+a\sum_{j\ne i}\lambda_j F_{ij})$ and
$f_{aa}=2\sum_{i<j}\lambda_i\lambda_j F_{ij}$.
All sums converge absolutely on compact $a$ sets by the trace bounds.
At $a=-2$ the coefficient of $d_i$ in the second term of (2) is
$$
 (\mu_1-\lambda_i)F_i-\sum_{j\ne i}\lambda_j F_{ij}
 =-2\sum_{j\ne i}\lambda_j^2 F_{ij}.
$$
Together with $-\gamma f_{aa}$ this is precisely P7-PAR (1).

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the charged lift and the independently
prepared free measurement. Step ⟨1⟩5 and P7-PAR give the next-order
prediction and sign. This is a fixed physical scaling with an
explicit dictionary of initial states. It gives no charged lift for
an arbitrary state sharing the one-copy point process, no uniformity
as $\kappa$ approaches zero or infinity, and no entropy estimate.
