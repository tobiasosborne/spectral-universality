# P4-HEIGHT · A finite projection experiment for the height inclusion

**Inputs.** Use a fixed oriented cut and the **enlarged** closed
regular height space of [P6-PATH](../phase-06/paths.md) and
[P6-PR1](../../glossary.md#p6-pr1) §1. With $X=Y^n$ put
$$
 K_{1,n}=\operatorname{Hom}(1,X),\quad
 K^{\rm cl}_n=\bigoplus_a \operatorname{Hom}(a,aX),\qquad
 (j_n f)_a=\frac{d_a}{\sqrt{\mathcal D}}\,(1_a\otimes f),
 \qquad e_n=j_nj_n^*.                                          \tag{51}
$$
Here $a$ runs over simple heights, $\mathcal D=\sum_a d_a^2$ and
the inner products use ordinary orthonormal path bases. In this
lemma $e_n$ denotes a projection, unrelated to the scalar ground
energy notation of PR1. The unit seam and its orientation are
physical marks. Require that the unit label of any puncture comparison
uses this embedding, or supply the unitary change to it.

Let $B$ be the enlarged local net reconstructed or given on
$\mathcal H_B$, with $\Omega_B$ separating on the indicated local
algebras. Use a countable total family $\xi_i=b_i\Omega_B$, including
the vacuum. Require a common sequence of finite preparations
$\xi_{i,n}=b_{i,n}\Omega_n^{\rm cl}$, with $\Omega_n^{\rm cl}$ in the
range of (51), whose **unprojected** mixed Gram entries converge to
those of $\xi_i$. For this mark measure, in addition,
$$
 p_{ij}=\lim_n\langle j_n^*\xi_{i,n},j_n^*\xi_{j,n}\rangle         \tag{52}
$$
along the same sequence, keeping the labels fixed. The polarization
of [P4-PROJECTION](projection.md) (35) suffices. Existence of all
the indicated comparisons and access to the coherent neutral
projection are extra hypotheses.

**Output.** The data give a positive contraction $p$ on the enlarged
space. There is a scalar no-loss test for when it is a projection.
Together with the image tests (37) and the covariance of the mark,
this identifies one oriented expected subnet. For an actual common
sector-preserving scaling comparison, the no-loss test holds. If the
smaller vacuum net is Haag dual on the indicated intervals the
expectation and (37) follow from locality and the stated cyclicity.
In particular a single marked sector projection, sampled on total
preparations, can replace measurements of the whole smaller operator
list in this setting.

**⟨1⟩1.** The finite probe is a coherent ordinary projection.

**Proof.** By P6-PATH (17) or by summing $d_a^2/\mathcal D$, $j_n$
is isometric. For an orthonormal basis $f_l$ of $K_{1,n}$ the projected
norm at a vector $v=(v_a)$ is
$$
   \sum_l\left|\sum_a\frac{d_a}{\sqrt{\mathcal D}}\,
                      \langle1_a\otimes f_l,v_a\rangle\right|^2 .
$$
The sum over heights is **inside** the modulus. Classical knowledge
of the distribution of one incoming height does not implement these
cross terms. For two heights with nonzero weights, changing the sign
of one corresponding component of $j_nf$ preserves all height
probabilities but reduces the projected norm of this unit vector.
The ordinary spin implementation in P6-PATH has shared endpoint
constraints. One may embed the projection in the spin Hilbert space
by making it zero off the legal subspace. This does not turn it into
an independent permutation of three arcs.

**⟨1⟩2.** There is a unique $0\le p\le1$ with
$\langle\xi_i,p\xi_j\rangle=p_{ij}$ and $p\Omega_B=\Omega_B$.

**Proof.** Each finite compressed Gram form is between zero and the
unprojected form. Pass to the limits for any finite vector of complex
coefficients. The inequalities respect null relations and give the
bounded form on a dense linear span. The vacuum equality follows
since $e_n\Omega_n^{\rm cl}=\Omega_n^{\rm cl}$, taking the vacuum
preparation to be exactly this vector.

**⟨1⟩3.** Idempotence is equivalent to the following test for each $i$:
$$
 \inf_{r\ge1}\ \inf_{c\in\mathbb C^r}
       \lim_n\left\|e_n\xi_{i,n}-\sum_{j=1}^r c_j\xi_{j,n}\right\|^2
       =0 .                                                     \tag{53}
$$

**Proof.** For fixed $r,c$ expand the norm using measured quantities.
The limit equals
$\langle\xi_i,(p-p^2)\xi_i\rangle+
\|p\xi_i-\sum_{j\le r}c_j\xi_j\|^2$.
Take the infima **after** the limit. Totality and positivity of $p-p^2$
prove the equivalence. There is no minimization along nearly null
finite-size directions. This test is substantive. For example take
the constant ambient space with orthonormal vectors $u_0,u_1,u_2$,
projection onto the span of $u_0,(u_1+u_2)/\sqrt2$ and comparisons
retaining only $u_0,u_1$, with $u_0$ the vacuum. The observed
contraction is $\operatorname{diag}(1,1/2)$.

**⟨1⟩4.** In a common comparison respecting the unit-summand
projection, $p$ is the orthogonal projection onto that summand.

**Proof.** More precisely take isometries of the comparing finite and
limiting spaces into a common Hilbert space, with the finite
preparations converging in norm to their images and the embedded
unit projections converging strongly there on the limiting space
to its orthogonal unit-summand projection. It suffices that the latter
convergence hold on the tested vectors. Uniform contractivity gives
the claim on (52), and ⟨1⟩3 follows. A blockwise comparison respecting
the summands with increasing exhaustive finite-energy windows has this
property by truncation. Equality of spectra without that identification
does not suffice.

**⟨1⟩5.** In a local extension $\pi A\subset B$ with vacuum embedding
$j:\mathcal H_A\to\mathcal H_B$, $p=jj^*$, and
$A(I')'=A(I)$, compression gives
$$
                 j^*B(I)j=A(I).
$$
Here $I'$ is the complementary interval and $j$ intertwines the
neutral actions. Require $A(I)\Omega_A$ dense in $\mathcal H_A$ and
$j\Omega_A=\Omega_B$.

**Proof.** For $b\in B(I)$, locality with $\pi A(I')$ shows
$j^*b j\in A(I')'=A(I)$. Conversely $j^*\pi(a)j=a$ for
$a\in A(I)$. The map $b\mapsto\pi(j^*b j)$ is a normal unital
completely positive bimodule projection if the local representation
$\pi$ is normal, as assumed here. It preserves the vacuum. The common
cyclic space is $j\mathcal H_A$ by the density assumption. Hence
P4-PROJECTION ⟨1⟩2–3 applies. This uses precisely the type of duality
and irreducible vacuum comparison to be checked in
[P4-PR8](../../glossary.md#p4-pr8) §1, without presupposing its
microscopic hypotheses.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the measurement and projection test.
For a candidate projection use P4-PROJECTION (37) and its symmetry
requirements to recognize the subnet. Steps ⟨1⟩4–5 identify it with
an actual unit-summand inclusion under the stated extra comparisons.
The closed height net itself has to be identified on the **same**
vacuum representation as the tested preparations. Agreement of one
thermal spectrum or of neutral unmarked scalar limits alone does
not supply that identification.
