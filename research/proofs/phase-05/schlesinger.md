# P5-SCH · What scalar derivatives and marked data does a Schlesinger germ supply?

[Register](../../dag.md) · [Local flags](levelt.md) · Proposed

**Inputs.** Let $t=(t_1,\dots,t_N)$ be distinct ordered finite complex
points with all coordinates free in a polydisc about $t^*$. Fix
$R_1,\dots,R_N\in\mathfrak{gl}_r(\mathbb C)$ there. The residue at
infinity is $R_\infty=-\sum_i R_i$. Put
$\eta_{ij}=d\log(t_i-t_j)=\eta_{ji}$, and use
$$
 \begin{split}
 d A_i&=-\sum_{j\ne i}[A_i,A_j]\eta_{ij},\quad A_i(t^*)=R_i,\\
 \partial_\lambda Y&=\sum_i\frac{A_i}{\lambda-t_i}Y,\qquad
 d\log\mathcal T=\sum_{i<j}G_{ij}\eta_{ij},\qquad \mathcal T(t^*)=1,\\
 G_{ij}&=\operatorname{tr}(A_i A_j),\qquad
 C_{ijk}=\operatorname{tr}([A_i,A_j]A_k).
 \end{split}
 \tag{1}
$$
Trace is in the given representation. Fix a regular spectral basepoint,
ordered paths, positive loops generating the punctured sphere group
and local parameters $\lambda-t_i,1/\lambda$. Retain the data of
[P5-LEVELT](levelt.md) at every puncture including infinity, in
one common solution basis. See [P5-DM](../../glossary.md#p5-dm)
§2 for classical context and [P5-KS](../../glossary.md) §§1–3
for invariant Schlesinger and scalar equations. The convention
in (1) is fixed here, including its sign and scalar power.

**Output.** The germ exists uniquely. Its finite marked regular
singular data modulo common right change of solution basis recover
the initial tuple up to common conjugation on the trivial bundle
and conversely. Resonant flags are included. Off the divisor in
the chosen frame write $l=\log\mathcal T$, with $l(t^*)=0$. Then
for pairwise distinct indices in each mixed derivative,
$$
 G_{ij}=(t_i-t_j)^2 l_{ij},\qquad
 C_{ijk}=(t_i-t_j)(t_i-t_k)(t_j-t_k) l_{ijk}.
 \tag{2}
$$
The diagonal $G_{ii}$ is constant. These are local equations in
independent positions. Restricting to a cross-ratio before taking
derivatives requires separate frame information.

**⟨1⟩1.** The first line of (1) is a compatible analytic system.

**Proof.** Let $V_{ij}$ be the vector field giving the coefficient of
$\eta_{ij}$. It conjugates $A_i,A_j$ infinitesimally by their sum
and fixes all other residues. Disjoint fields commute. Also
$[V_{ij},V_{ik}+V_{jk}]=0$ for distinct indices. The second field
conjugates the first pair by $A_k$ and changes $A_k$ using the
sum of the first pair. The first field is equivariant for that
conjugation and fixes both the sum and $A_k$. These identities and
$$
 \eta_{ij}\wedge\eta_{jk}+\eta_{jk}\wedge\eta_{ki}
   +\eta_{ki}\wedge\eta_{ij}=0
$$
by direct substitution kill the curvature of the horizontal fields
in the first line of (1). Equivalently, for a triple all three cyclic
brackets agree and multiply the indicated sum. The fields are
holomorphic on the configuration space, so commuting local flows
give existence and uniqueness on a smaller polydisc. Each $A_i$
evolves by conjugation and their sum is constant.

**⟨1⟩2.** The joint system
$dY=\Omega Y$ with $\Omega=\sum_i A_i\,d\log(\lambda-t_i)$,
where $d$ now includes the spectral coordinate, is flat. The marked
data are constant in a transported basis.

**Proof.** Put $\theta_i=d\log(\lambda-t_i)$.
The identity $\eta_{ij}\wedge(\theta_i-\theta_j)
=-\theta_i\wedge\theta_j$ and (1) give
$d\Omega=\Omega\wedge\Omega$. Parallel transport along a path in
configuration space identifies the monodromies for dragged loops.
For the local coordinate $\lambda-t_i$ fixed in the transport the
term $A_i\theta_i$ vanishes along the path and the others are regular
through that puncture. At infinity keep $1/\lambda$ fixed, with
all time coefficients regular there. Transport thus multiplies
local frames on the left by holomorphic invertible germs, preserving
P5-LEVELT (2). The statement is local, and along longer paths uses
the specified lifts and any required regular charts.

**⟨1⟩3.** Equal marked data are equivalent to constant conjugacy of
the initial tuples on the trivial bundle.

**Proof.** Align the right solution bases. With equal right monodromies
the ratio $Y^{(2)}(Y^{(1)})^{-1}$ is single-valued. By P5-LEVELT
⟨1⟩2 it extends invertibly through each puncture, so on the sphere
it is a constant matrix. The spectral logarithmic derivative then
gives common conjugacy. Conversely a constant conjugation left
multiplies a fundamental matrix, preserving all the data.
For a candidate marked list one can form the flat bundle on the
complement by the representation, requiring the loop relations.
Glue in the local models of P5-LEVELT ⟨1⟩3 by their matching right
monodromies. The logarithmic connection extends in these charts.
Changing representatives gives isomorphic extensions by P5-LEVELT.
The exact image condition is holomorphic triviality of the resulting
bundle with these exponents and flags. Indeed a global holomorphic
frame gives a rational logarithmic one-form, necessarily the sum in
(1) because the sphere has no holomorphic one-forms. Conversely (1)
already has such a frame. This is a linear splitting problem and
requires no values of the unknown tau.

**⟨1⟩4.** For any rank,
$$
 dG_{ij}=\sum_{k\ne i,j} C_{ijk}(\eta_{ik}-\eta_{jk}),\quad i\ne j.
 \tag{3}
$$
The scalar form in (1) is closed.

**Proof.** Differentiate the two trace factors and use cyclicity.
$C$ is alternating. To check closedness group
$\sum dG_{ij}\wedge\eta_{ij}$ into triples by (3). Each triple is
a multiple of the vanishing wedge sum of ⟨1⟩1. The diagonal
constancy follows by conjugation. Integrate on the small polydisc
to obtain $l$ and exponentiate.

**⟨1⟩5.** The scalar jet identities (2) hold.

**Proof.** One has $l_i=\sum_{k\ne i}G_{ik}/(t_i-t_k)$.
Differentiation in $t_j$ gives $G_{ij}/(t_i-t_j)^2$ from the
denominator. For each third index $k$, the remaining contributions
from $G_{ij},G_{ik}$ cancel by (3), since
$$
 -\frac{1}{(t_j-t_k)(t_i-t_j)}
 +\frac{(t_i-t_j)^{-1}+(t_j-t_k)^{-1}}{t_i-t_k}=0 .
$$
For $k$ distinct, the $t_k$ component in (3) is
$C_{ijk}(t_i-t_j)/((t_i-t_k)(t_j-t_k))$. Differentiate the mixed
second derivative to obtain the third.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the two marked directions and
their image condition. Steps ⟨1⟩4–5 give the normalized scalar and
its invariant derivatives. Ordinary loop conjugacy alone would
forget the extension in a resonant case. Multiplying the scalar
by arbitrary holomorphic units would also invalidate (2). Products
of separate one-coordinate units disappear from the mixed derivatives
but still change the first derivatives and normalization.
