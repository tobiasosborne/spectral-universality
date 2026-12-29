# P4-SMEAR · What survives removal of a collar on a field?

**Inputs.** Use [P4-OPE](products.md), [P4-WARD](ward.md),
[P4-JET](jets.md), [P4-MOBIUS](mobius.md) and [P4-CIRCLE](circle.md).
All fields and external vectors start in the algebraic core of finite
joint energy and spin support. Let $P_{\le M}$ denote the spectral
projection of $D$ onto $[0,M]$. Use the cylinder chart
$x=\exp(\tau+i\theta+\xi)$ near an insertion, where $\tau$ is real
Euclidean time and $\theta$ has period $2\pi$. Put
$$
      B_{\exp}=B(\xi\mapsto e^\xi-1),\qquad v^\star=e^{i\pi S}Jv .
$$
Use $dt\,d\theta/(2\pi)$ on the real-time cylinder. No polynomial
energy-bound hypothesis in the *input state* or common invariant
domain is assumed.

**Output.** Every core state $v$ gives a canonical family of densely
defined closable cylinder fields $\Phi(v,f)$ for
$f\in C_c^\infty(\mathbb R\times S^1)$. Their common initial domain
is the finite-energy core. They take each vector of that domain to
$\bigcap_{k\ge0}\operatorname{Dom}(D^k)$, have an explicit adjoint
on the core and transform under $e^{itD+i\theta S}$ by translation.
The family is covariant under the simultaneous unitary in P4-SEW.
The key bound for a homogeneous $v$ of dimension $\delta_v$ and a
fixed core input $u$ is
$$
       \|P_{\le M}Y(v,1)u\|\le C_{v,u}(1+M)^{\delta_v},
                                  \qquad M\ge0 .                \tag{35a}
$$
This is a fixed-vector estimate, with no bound here on the dependence
of $C_{v,u}$ on the input grade.

**⟨1⟩1.** On finite grade pairs the adjoint of $Y(v,1)$ is
$Y(B(j_1)Jv,1)$, where $j_1(\xi)=1/(1+\xi)-1$.
Consequently
$$
   Y(B_{\exp}v,1)^*=Y(B_{\exp}v^\star,1)                       \tag{35b}
$$
as matrix elements.

**Proof.** For the pairing $(x,y)=\langle Jx,y\rangle$, the Hilbert
adjoint is $J(\cdot)^\top J$. Apply P4-WARD (31) and
$JY(v,1)J=Y(Jv,1)$ by chart conjugation. Both $j_1$ and the centred
exponential germ have real coefficients, so their $B$ actions commute
with $J$. Their composition is $j_1(e^\xi-1)=e^{-\xi}-1$.
Thus (16) gives (35b). The involution squares to one since $J$ is
antiunitary preserving spin. Centred changes never raise dimension
by P4-JET ⟨1⟩1.

**⟨1⟩2.** For homogeneous $u,v$ and $0<q<1$,
$$
 \sum_j q^{\delta_j}|\langle e_j,Y(v,1)u\rangle|^2
  =q^{\delta_v+\delta_u}
       \langle u,Y(B(j_1)Jv,1)Y(v,q)u\rangle .                  \tag{36a}
$$
The right side is a separated sphere correlator divided by the empty
sphere value, with its product taken in radial order.

**Proof.** Equation (12) gives
$q^D Y(v,1)u=q^{\delta_v+\delta_u}Y(v,q)u$ on each grade.
Use ⟨1⟩1 and the expansion about zero at an intermediate radius between
$q$ and one. Absolute convergence follows from P4-OPE (11), or from
its norm bound with the factor $q^{D/2}$ on the left. The other
external fields are $u$ at zero and $Ju$ in the inverse chart at
infinity.

**⟨1⟩3.** Equation (35a) holds.

**Proof.** Split $B(j_1)Jv$ into finitely many homogeneous components
$w$ of dimension at most $\delta_v$. For $1/2\le q<1$ use the other
channel in (36a), a disc centred at one with the two fields at $q,1$.
The other points are outside any such disc of radius strictly between
$1/2$ and one. The new coefficient at state $e_j$ has modulus
proportional to $(1-q)^{\delta_j-\delta_v-\delta_w}$ by (12).
The position phase is constant on this ray. Multiply by
$(1-q)^{\delta_v+\delta_w}$. The resulting absolute series is bounded
by its finite absolute sum at $q=1/2$ because $\delta_j\ge0$ by (15).
The exterior amplitudes are independent of $q$. Thus (36a) is at
most a constant times $(1-q)^{-2\delta_v}$. Put $q=e^{-1/(M+2)}$.
Each term with $\delta_j\le M$ has weight at least $e^{-1}$ and
$1-q$ is bounded below by a positive constant times $1/(M+2)$.
Take square roots. The triangle inequality extends the input to
any finite sum. Apply the result also to the finite components of
$B_{\exp}v$ and of its adjoint state.

**⟨1⟩4.** For homogeneous $a,b$ define the matrix entries of the
cylinder field at real time by
$$
  e^{it(\delta_a-\delta_b)+i\theta(s_a-s_b)}
       \langle a,Y(B_{\exp}v,1)b\rangle .                       \tag{37a}
$$
They are the continuation $\tau=it$ of the Euclidean entries.

**Proof.** In the plane the embedding is the translation chart at
$x=e^{\tau+i\theta}$ after the centred change
$\xi\mapsto x(e^\xi-1)$. Its state is $R(x)B_{\exp}v$ in that
translation chart by (16) and the centred rule in P4-VIR ⟨1⟩1.
Using (12) on its finite components leaves exactly the factors
in (37a), with $it$ replaced by $\tau$. The Casimir shifts cancel in
the difference. An entry at fixed external grades is entire in time.

**⟨1⟩5.** Smearing (37a) gives the claimed Hilbert vectors and adjoints.

**Proof.** Integrate the entries against $f(t,\theta)$, linearly in
$f$. Repeated integration by parts in $t$ bounds the multiplier at
energy difference $\omega$ by $C_{f,l}(1+|\omega|)^{-l}$ uniformly
in the spin difference, for every integer $l\ge0$. At fixed input
grade, the outgoing squared norm in the shell $j\le D<j+1$ before
this multiplier is bounded by (35a) squared with $M=j+1$ and a
fixed maximal field dimension. Choosing $l$ larger than that dimension
plus $k+1$ makes the sum finite after weighting by $(1+D)^{2k}$.
The constants use finitely many test-function seminorms on a fixed
compact support. Extend linearly over input grades. By (35b) and the
phases in (37a),
$$
              \Phi(v,f)^* \supset \Phi(v^\star,\bar f)
$$
on the dense core. Hence each operator is closable. Multiplying the
entries by the translation characters amounts to translating the
test function with its support. The core is invariant under the
translations, so the covariance holds for the closures as well.
All operations commute with a common grade and sewing intertwiner.

**⟨1⟩QED.** The adjoint and polynomial column estimates of ⟨1⟩1–3
give the dense-domain construction in ⟨1⟩4–5. It is determined by
the unpointed scalar sewing data. Spatial smearing at sharp time,
invariance of a common domain under arbitrary products, and strong
commutation of closures are distinct analytic issues. A bound for an
individual prepared vector cannot be substituted for an operator norm
estimate over an entire energy band.
