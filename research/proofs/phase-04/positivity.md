# P4-RP · How much reflection positivity must be checked?

**Inputs.** Use a finite closed scalar with the output properties of
[P4-CLOSED](closed.md), in the [P4-frame](../../glossary.md#p4-frame)
scheme. Equivalently take these properties as hypotheses here. Use the
source consisting of orientations and smooth Riemannian metrics, with the
static boundary germs of [MW](../../glossary.md#mw) §3.2.1, equation (3.21).
On each parametrized circle these have the form
$$
     N(\theta)^2\,dt^2+a(\theta)^2\,d\theta^2,
     \qquad N,a>0,\quad\theta\in\mathbb R/2\pi\mathbb Z .
$$
Here $N$ denotes the lapse, not the site count. A *standard* collar
has $N=a=1$. A filling is any possibly disconnected compact oriented
surface with all of its boundary identified with the given union $B$
of circles, with outward time direction. Write $M^\dagger$ for the
orientation conjugate with time direction reversed. Isomorphic boundary
germs are identified in making the double. Complex inner products are
conjugate linear in the first variable.

**Output.** The following tests are equivalent.

1. For every $B$, including disconnected and empty ones, and every finite
   list of fillings, the matrix
   $$G_{ij}=\mathcal Z(M_i^\dagger\circ M_j)$$
   is positive semidefinite.
2. The same test holds just for standard parametrized collars.
3. For each number of standard circles it holds on a countable dense
   collection described below, with rational real and imaginary parts
   of all coefficients in the quadratic form.

Any of them implies positivity of the closed trace pairing
$\mathcal Z(\operatorname{cl}(F_i^\dagger F_j))$ on arbitrary parallel
bordisms. All entries use **unpointed closed** metrics. There is also
a sufficient criterion in terms of limits of finite Gram matrices.

**⟨1⟩1.** The second test implies the first.

**Proof.** Independently on each connected boundary circle put
$\ell=\int_0^{2\pi}a/N$, $s=(2\pi/\ell)t$ and
$x=(2\pi/\ell)\int_0^\theta a/N$. The collar metric becomes
$e^{2u}(ds^2+dx^2)$ with $e^u=N(\theta)\ell/(2\pi)$.
Use **the same** reparametrization and exponent for every occurrence
of the circle. Extend $u$ independently over each filling by cutting it
off smoothly away from the boundary. Denote the extensions by $u_i$ and
the metrics after division by $e^{2u_i}$ by $h_i$. The two exponents
glue smoothly since they are independent of normal time near the seam.
The closed Weyl integral splits into its two local integrals. Thus
$G=D^*G^{\rm standard}D$ where
$$
 D_{ii}=\exp\left[\frac{c}{24\pi}
     \int_{M_i}(|du_i|_{h_i}^2+R_{h_i}u_i)\,dA_{h_i}\right]>0.
$$
This is a computation on the glued metric. It requires no postulated
boundary Weyl law. Test 1 implies test 2 by restriction.

**⟨1⟩2.** A countable dense family of test 2 suffices.

**Proof.** Choose one model per diffeomorphism type with ordered boundary
circles. The classification of compact oriented surfaces, including finite
disjoint unions and assignments of labels, gives countably many types.
The parametrizations may be fixed. Any orientation-preserving circle
reparametrization is isotopic to the identity by interpolating its
increasing lift with the identity, and extends in a collar. Use collar
coordinates as part of the model, by the collar neighbourhood theorem
and uniqueness of collars up to isotopy. Include all positive rational
lower bounds on the widths on which the metric is exactly standard.
For each such model take a countable dense set of metrics in this
subspace of the smooth topology. It is second countable by embedding
the space of smooth tensors in a countable product of separable spaces
of continuous components and derivatives on compact charts.
Gluing along a common fixed-width collar preserves smooth convergence.
The entries of each finite matrix therefore converge by continuity.
Rational complex coefficient vectors are dense in every finite dimension.
Taking these two limits proves 3 implies 2. Restriction gives the converse.

**⟨1⟩3.** Test 1 controls the trace pairing with arbitrary numbers
of inputs and outputs.

**Proof.** Regard each incoming circle as an outgoing circle with reversed
boundary orientation, retaining its metric and parameter identification
on both halves. Pairing these fillings glues every like-labelled leg to
its reflected counterpart, precisely the trace closure of the composite.
There is no fermion twist. This argument also applies to sums of open
diagrams made by earlier gluings, since each summand is a bordism.

**⟨1⟩4.** For any one of the finite lists in 3 it suffices to realize
its entries as limits of
$$
\overline{d_{i,k}}d_{j,k}
\langle v_{i,k},v_{j,k}\rangle+o_{ij}(1)
$$
in some Hilbert space common to the list at each $k$. The vectors and
scalars may depend on the entire list.

**Proof.** Sum against a fixed vector of coefficients. The main term
is a squared norm and the finitely many errors vanish. One can also
multiply a Gram matrix entrywise by a positive semidefinite matrix,
using tensor products of the two vector families. These arguments
apply to iterated limits, first in the lattice size at each fixed
finite word, then in approximation of the closed metrics. A separate
scalar renormalization for each pair need not preserve positivity.
For example multiplying the all-ones matrix of size two entrywise by
$\left(\begin{smallmatrix}1&2\\2&1\end{smallmatrix}\right)$ creates
a negative eigenvalue.

**⟨1⟩QED.** The equivalences follow from ⟨1⟩1–2. Steps ⟨1⟩3–4 give the
two stated applications. The countable criterion is an exact test on
the limiting data, with no truncation guarantee. Positivity on a single
permutation group does not itself specify the common vectors and seam
renormalizations in ⟨1⟩4 for arbitrary lists of fillings.
