# P4-PROJECTION · Can one mark identify a whole oriented subnet?

**Inputs.** Let $B(I)\subset\mathcal B(\mathcal H_B)$ be a given
enlarged vacuum net on a separable Hilbert space, with unit vector
$\Omega_B$ separating for each indicated proper local algebra. Use
an oriented family of regions $I$ and a specified action by unitaries
for all desired spacetime transformations preserving the vacuum.
The region family and all comparison maps are fixed. Define a class
of represented subnets $N(I)\subset B(I)$ as follows.

* They are unital, isotonic and covariant for the prescribed action.
  The closed spaces $\overline{N(I)\Omega_B}$ are one common subspace
  $\mathcal H_A$ for every such $I$.
* For every $I$ there is a normal conditional expectation
  $E_I:B(I)\to N(I)$ preserving the vector state. That is, it is
  unital, completely positive, fixes the range and is bimodular over it.

These are explicit hypotheses on the target class. They hold, for
example, whenever the indicated shared cyclicity and expectations are
part of a supplied extension. No automatic extension or modular
invariance premise. This lemma needs no imported result ID. For the
connection to the vacuum and collar convention see
[P4-radial](../../glossary.md#p4-radial).

**Extra measurement.** Choose any known norm-total family of vectors
$\xi_j$ in the enlarged Hilbert space, for example $b_j\Omega_B$
with $b_j$ from a known vacuum-cyclic local algebra. Norm-total means
their complex linear span is dense. Measure the nonnegative number
$$
     q(\xi)=\|\operatorname{proj}_{\mathcal H_A}\xi\|^2          \tag{35}
$$
on the individual vectors and the pairs $\xi_i+\xi_j,\xi_i+i\xi_j$.
Use known normalization if these preparations are rescaled to unit norm.
Equivalently supply their complex projected Gram entries. These are
additional coherent measurements of membership in the neutral vacuum
space. Nothing here assumes that the unmarked cuts implement this
operation or even supply $B$.

**Output.** One projection $e$ reconstructed from (35) determines
every represented local algebra and expectation by
$$
 \boxed{N(I)=B(I)\cap\{e\}'=
       \{b\in B(I): b\Omega_B\in e\mathcal H_B\}},\qquad
                   E_I(b)\Omega_B=e b\Omega_B .                \tag{36}
$$
There is an exact test below for which projections arise. Thus, for
fixed enlarged theory, classification of these inclusions is exactly
classification of their projections, up to the **same** symmetries
of $B$. This is a sufficient and separating statistic, not a claim
of a minimum number of scalar readings.

**⟨1⟩1.** The measurements determine $e$ uniquely.

**Proof.** With conjugate linearity in the first slot, the real part
of $\langle\xi_i,e\xi_j\rangle$ is
$(q(\xi_i+\xi_j)-q(\xi_i)-q(\xi_j))/2$. Its imaginary part is
$(q(\xi_i)+q(\xi_j)-q(\xi_i+i\xi_j))/2$. The form on the span
extends uniquely by the norm bound of a projection. For abstract
candidate numbers require that this form respect all linear relations,
be positive and dominated by the known Gram form, then check idempotence
of its representing positive contraction and $e\Omega_B=\Omega_B$.
These are tests on the identified Hilbert space. If $e$ preserves
each joint energy and spin space it suffices to do this on spanning
vectors projected separately onto those finite spaces. Covariance
under time and space translations gives this commutation when both
leave the common cyclic subspace invariant.

**⟨1⟩2.** An inclusion in the stated class satisfies (36).

**Proof.** $N(I)$ and its adjoint preserve the closure of
$N(I)\Omega_B$, so they commute with its projection $e$.
For $a\in N(I)$ and $b\in B(I)$ use bimodularity and state preservation
to obtain
$$
 \langle a\Omega_B,b\Omega_B\rangle
   =\langle \Omega_B,E_I(a^*b)\Omega_B\rangle
   =\langle a\Omega_B,E_I(b)\Omega_B\rangle .
$$
Density in $e\mathcal H_B$ gives the projection formula. If
$b\Omega_B\in e\mathcal H_B$, the equality of $b\Omega_B$ and
$E_I(b)\Omega_B$ implies $b=E_I(b)$ by separation. Commutation
with $e$ implies the vector condition, proving both equalities.
Separation also makes the expectation unique.

**⟨1⟩3.** For a projection $e$ with $e\Omega_B=\Omega_B$ commuting
with the prescribed symmetries, the exact remaining tests are, for
every $I$, with $N_e(I)=B(I)\cap\{e\}'$,
$$
 \overline{N_e(I)\Omega_B}=e\mathcal H_B,\qquad
 eB(I)e\big|_{e\mathcal H_B}=N_e(I)\big|_{e\mathcal H_B}.        \tag{37}
$$
On the left of the second test take the actual compressed operator
space, with no closure.

**Proof.** Necessity of the first follows by ⟨1⟩2. In an actual
inclusion, for $a\in N(I)$ the projection formula applied to $ba$
gives $e b a\Omega_B=E_I(b)a\Omega_B$. Thus compression equals
restriction of $E_I(b)$ by density, proving the second test.
Conversely the intersection net is unital, isotonic and covariant.
Its restriction to $e\mathcal H_B$ is a faithful normal representation,
since a vanishing restriction kills the separating vector. Its inverse
on its image is a normal star isomorphism. Indeed the restriction
preserves increasing bounded suprema, and order with its inverse
preserves the least upper bound in the image. Compose this inverse
with compression, which lands in the image by (37). This gives a
normal unital completely positive map, bimodular because $e$ commutes
with $N_e(I)$, fixing $N_e(I)$ and preserving the vacuum state.
Thus the required expectation exists. The first test gives the
common cyclicity. This also realizes the smaller vacuum net on
$e\mathcal H_B$ with a faithful inclusion into the enlarged one.

**⟨1⟩4.** The correspondence is exact on equivalence classes.

**Proof.** A unitary preserving all enlarged data and the subnets
takes the closures of their vacuum orbits onto each other. Conversely
one intertwining the enlarged nets, vacua, action and the projections
takes the two commutant intersections onto each other by (36).
The smaller identifications are its restrictions to the projected
spaces. The direction of inclusion and spatial orientation have been
fixed. Neither taking the dual inclusion nor reversing the exchange
order is factored out.

**⟨1⟩5.** With a common enlarged space, the exact distance between two
candidate projections is
$$
 \|e-e'\|=\sup_{\|\xi\|=1}|q_e(\xi)-q_{e'}(\xi)|.
$$
Under grade preservation this is the supremum of the same quantities
over individual grades.

**Proof.** The difference is bounded self-adjoint, and the spectral
theorem gives the first identity. A block-diagonal bounded operator
has norm the supremum of the block norms. Dense tested unit vectors
suffice by continuity. Agreement on only a finite energy window gives
no bound on the complementary blocks from this identity.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the reconstruction and exact image test,
and ⟨1⟩4–5 identify the ambiguity and the measurement norm.
If a neutral observable theory is given only on its own vacuum space,
the projection there is already identity. Recovering a proper extension
requires a common enlarged representation or equivalent charged data.
A projection relative to an unspecified ambient algebra does not solve
that problem.
