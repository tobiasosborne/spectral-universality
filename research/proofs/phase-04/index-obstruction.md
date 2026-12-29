# P4-INDEX · Which vacuum of an inclusion can have a scalar torus?

**Inputs.** The full circle of [P4-CIRCLE](circle.md) and
[P4-MOBIUS](mobius.md), with simple vacuum. Its trace is the ordinary
one with no seam, projection or sector weighting,
$$ Z(iy)=\operatorname{Tr}\exp[-2\pi y(D-c/12)],\qquad y>0. $$
The oriented smooth torus law gives $Z(iy)=Z(i/y)$. Two additional
comparisons below have **different** hypotheses. Neither follows from
heat finiteness alone.

* **Rational comparison.** Suppose a proposed identification of this
  Hilbert space, Hamiltonian and net has the form of a finite local
  extension of a product of two chiral theories. Supply finite label
  sets, positive dimensions $d_i^L,d_j^R$, unit dimensions $d_0^a=1$,
  $\mu_a=\sum_i(d_i^a)^2$ for $a=L,R$, and finite nonnegative integer
  multiplicities $m_{ij}$ with $m_{00}=1$. Require
  $$
  Z(iy)=\sum_{ij}m_{ij}\chi_i^L(iy)\overline{\chi_j^R(iy)},\qquad
  d_\Theta=\sum_{ij}m_{ij}d_i^L d_j^R,\qquad
  \mu_{\rm full}=\frac{\mu_L\mu_R}{d_\Theta^2}.                  \tag{42}
  $$
  The last equation is the assumed two-interval index formula. For a
  context giving this form see [P4-L75](../../glossary.md#p4-l75) (1),
  Proposition 2.2 (2), under that result's full hypotheses. Also
  require the high-temperature coefficients
  $$
    \lim_{y\to\infty}
      e^{-\pi c_a y/12}\chi_i^a(i/y)=d_i^a/\sqrt{\mu_a},
                          \qquad c_L+c_R=2c.                   \tag{43}
  $$
  One sufficient condition is an analytic character turn by a finite
  matrix with that vacuum column, and
  $e^{-\pi c_a y/12}\chi_i^a(iy)\to\mathbf1_{i=0}$. These are
  **character** hypotheses. A categorical modular matrix alone is
  insufficient to assume them.
* **Subspace comparison.** Alternatively, suppose the full vacuum
  Hilbert space of an enlarged net decomposes as
  $\mathcal H_B=\mathcal H_A\oplus\mathcal H_\perp$ for a vacuum
  subnet, with the subspace projection commuting with $D$, the same
  time scale and the same Casimir subtraction on both. Both heat
  traces are finite at positive times. Here test whether **both**
  unweighted vacuum traces could be scalar modular invariant, each
  with a simple vacuum. No rationality assumption on this comparison.

**Output.** Under (42)–(43) the measured full net must have
$\mu_{\rm full}=1$. Thus it cannot be identified, in those
circumstances, with the nontrivial word vacuum net of
[P6-PR1](../../glossary.md#p6-pr1) §2.
For the subspace comparison, simultaneous scalar modularity forces the
high-temperature relative heat contribution of the complement to vanish
exponentially. A proper complement of sufficiently high lowest dimension,
or one with nonvanishing relative thermal weight, obstructs this.
Neither conclusion rules out measuring a *different* marked restriction
on a scalar-modular enlarged theory.

**⟨1⟩1.** At the scalar turn the leading vacuum coefficient is one.

**Proof.** By (15), simple vacuum and finite heat,
$e^{-\pi c y/6} Z(iy)\to1$ as $y\to\infty$ by dominated convergence.
The same is true with $Z(i/y)$ in place of $Z(iy)$, since the two
flat unit-area metrics are isometric.

**⟨1⟩2.** Under the rational comparison $d_\Theta=\sqrt{\mu_L\mu_R}$.

**Proof.** Insert (43) termwise into the finite sum (42) at $i/y$,
multiplying by $e^{-\pi c y/6}$. The limit is
$d_\Theta/\sqrt{\mu_L\mu_R}$. Equate it to ⟨1⟩1. This uses only the
leading coefficient and requires neither independence of characters
nor equality of formal coupling matrices under a modular action.
The stated sufficient condition for (43) follows by applying the
finite character turn to the individual leading terms.

**⟨1⟩3.** This forces index one. In particular it obstructs a
specific identification with the smaller PR1 net.

**Proof.** Substitute ⟨1⟩2 into (42). For comparison, assume the
conditional conclusions in [PR1 §2, lines 61–71](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/reconstruction/principle.md#L61-L71)
in their stated orientation. With
$\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$ the neutral
word net has two-interval index $\mathcal D^2$, which exceeds one if
$\mathcal C$ is nontrivial, whereas the enlarged height net has index
one. The labelled algebra equality of a spatial net equivalence
preserves the two-interval inclusion and its index. Hence the smaller
vacuum cannot be the scalar circle satisfying (42)–(43). Index one is
only a necessary condition in this argument. It does not identify
the enlarged net either. If one also has the index sum and exhaustion
theorems in the domain of [P4-KLM](../../glossary.md#p4-klm), the
index-one line net has only the vacuum irreducible sector since the
vacuum alone contributes one to the sum. No transport to a different
spacetime category is implicit.

**⟨1⟩4.** In the second comparison, if $\mathcal H_\perp\ne0$, its
lowest dimension $\delta_*>0$ and multiplicity $r$ obey
$$
 \frac{\operatorname{Tr}_{\perp}e^{-2\pi D/y}}
      {\operatorname{Tr}_{A}e^{-2\pi D/y}}
       \sim r e^{-2\pi y\delta_*}\qquad (y\to\infty)              \tag{44}
$$
under simultaneous scalar modularity.

**Proof.** Subtract the two trace laws. The difference is the trace
on the invariant complement and is itself scalar modular invariant.
Divide by the smaller trace. The common shift drops out of both
quotients. The low-temperature quotient has the claimed asymptotic
by discreteness and finiteness of positive-time heat. In particular
a positive limsup of the left side contradicts simultaneous modularity.
Even a single complementary sector with a nonvanishing relative
thermal contribution suffices.

**⟨1⟩5.** Under the same assumptions, $\delta_*>c/12$ is impossible.
At equality the complement must be finite-dimensional with no higher
level.

**Proof.** Without division, the trace difference at $i/y$ has
asymptotic $r e^{-2\pi y(\delta_*-c/12)}$ by the scalar turn.
By monotone convergence of the unshifted heat sum its limit is the
dimension of the complement, possibly infinite. This rules out a
limit of zero, and a limit of $r$ leaves no other levels.

**⟨1⟩QED.** The two obstructions follow from ⟨1⟩1–3 and ⟨1⟩4–5.
The term *unmarked theory* in this research refers to the source
without extra operations. It does not mean that the circle of the
experiment is necessarily the smaller word vacuum of a height
inclusion. One compatible question is to reconstruct the larger
vacuum theory, then its chosen represented subnet by
[P4-PROJECTION](projection.md). Its smaller vacuum trace is then a
projected trace, for which a scalar modular turn was never required.
