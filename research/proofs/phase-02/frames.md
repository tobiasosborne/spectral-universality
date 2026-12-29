# P2-E · What if the vacuum origin or the twist frame is unknown?

**Inputs.** Start more generally than [P2-trace](../../glossary.md#p2-trace).
Let $\mathcal S$ be a nonempty multiset of pairs $(E,J)$ of real
cylinder energies and momenta, with $\sum e^{-2\pi y E}<\infty$ at
every $y>0$. No integer or growth bound on $J$ is needed for the
first two statements. Define
$$
 Z(x+iy)=\sum_{(E,J)\in\mathcal S}e^{-2\pi yE+2\pi i xJ},
 \qquad B=Z(i).
$$
Take any triples satisfying [P2-S](sparse.md) (1). For specified real
$\eta\ne0$ the data are the real projections $L_\eta=\operatorname{Re}
+\eta\operatorname{Im}$ of
$$
 V_j=e^{A y_j+C m_j+2\pi i D x_j}\,
          \frac{Z(x_j+i y_j)}{B^{m_j}}
 \tag{1}
$$
where $A,C,D$ are fixed real numbers, either known zero or unknown
nuisance parameters. The real twists, including signs, are specified.
Additional statements have separate hypotheses. P2-S supplies the
extraction argument. Use [P3-TORUS](../phase-03/torus.md) ⟨1⟩6 for
the finite ambiguity in a full turn. Background for constant anomalous
phases is [P2-CL](../../glossary.md#p2-cl), (2.30)–(2.36).

**Output.** With $A=C=D=0$ the data determine the complete absolute
multiset $\mathcal S$ including degeneracies. Without fixing those
constants, they determine exactly
$$
 \mathcal S'=\{(E-A/(2\pi),J+D):(E,J)\in\mathcal S\},\qquad
 A+C .
 \tag{2}
$$
Steps ⟨1⟩3–5 give the finite-dimensional ambiguity of conformal
weights and charges, its removal with calibrated vacuum or modular
data, and the difference between a full-turn phase and a marked
small twist. This is a scalar trace statement. It does not construct
an anomalous replica procedure.

**⟨1⟩1.** One can recover $\mathcal S'$ and $B'=B e^{-C}$.

**Proof.** Write (1) as the trace of the shifted list in (2) divided
by $(B')^{m_j}$. The shifted list has a minimum $E'_*$ and finite
multiplicities in every bounded energy window, by heat summability.
Let $u_j=L_\eta(V_j)$. In the lowest block, the projected finite
trigonometric sum tends to its positive multiplicity as $x_j\to0$.
Here the ground momenta may differ. The other energies cost
$O(e^{-2\pi y_j\epsilon})$ relative to this block for some
$\epsilon>0$, or are absent, by splitting at a fixed earlier time.
Consequently
$$
 \log B'=-\lim_j\frac{\log u_j}{m_j},\qquad
 E'_*=-\lim_j\frac{\log u_j+m_j\log B'}{2\pi y_j}.
$$
The logarithms are real in the eventual positive tail. Multiply by
$(B')^{m_j}$, remove higher suppression at the least remaining
energy by multiplying by its $e^{2\pi y_j E'}$, and use
P2-S ⟨1⟩3–5 with $D$ there replaced by $E'$ and shifted spins there
replaced by the actual $J'$. Those steps use only finite multiplicity
per energy and the uniform real-twist tail estimate. They give each
actual block and its exact term to subtract. No zero-momentum
vacuum convention is needed. This also proves the first assertion
when the constants vanish.

**⟨1⟩2.** Formula (2) describes the exact ambiguity.

**Proof.** From $\mathcal S'$ compute $B''=\sum e^{-2\pi E'}=e^A B$.
Thus $\log(B''/B')=A+C$. Conversely (2) determines $B'$ and the
whole expression (1). The indistinguishable changes are precisely
$$
 (A,C,D,E,J)\mapsto
 (A+t,C-t,D+u,E+t/(2\pi),J-u)
$$
for real $t,u$, with the last two changes applied jointly to every
state. All claims are intersected with any independent restrictions
on the constants or the allowed theories. In particular a pure
per-index error $C$ alone is identifiable.

**⟨1⟩3.** For calibrated $\mathcal S$ the possible chiral weight
assignments have an explicit description.

**Proof.** For proposed offsets $\kappa,\lambda$ the only possible
assignment with the chosen sign is
$$
 h=(E+J+\kappa+\lambda)/2,\qquad
 \bar h=(E-J+\kappa-\lambda)/2 .
$$
Without a vacuum, nonnegative weights are equivalent to
$\kappa\pm\lambda\ge-\inf_{\mathcal S}(E\pm J)$ for the respective
signs. Integral spins additionally require $J+\lambda\in\mathbb Z$
throughout. Without these origins, shifts of all weights accompanied
by the corresponding shift of the charges preserve the trace at
the level of these inequalities. With at least one $(0,0)$ vacuum,
necessarily $\kappa=-\min E$ and at minimum energy all momenta are
identical, equal to $-\lambda$. These values and the inequalities
are also sufficient at the trace level. Thus repeated vacua cause
no loss of either offset. The cylinder identification gives
$c_L=12(\kappa+\lambda)$ and $c_R=12(\kappa-\lambda)$.
Sector data with no known vacuum need an absolute origin or matching
to a calibrated sector. These inequalities are not unitarity tests
for a Virasoro module.

**⟨1⟩4.** A constant-phase modular turn can fix both unknown
translations in (2), even without a vacuum at the origin.

**Proof.** Require the true trace to satisfy
$Z(-1/\tau)=\xi Z(\tau)$ near $i$ for a constant phase $\xi$,
and assume $\sum |J|e^{-2\pi E}<\infty$. Positivity of $B$ gives
$\xi=1$. The derivative of the turn at $i$ is minus the identity.
Differentiating in $y$ gives zero mean energy at the square. For
the $x$ direction one may differentiate at fixed $y=1$ by the
momentum bound. The turn of $i+x$ has height $1+O(x^2)$ and real
part $-x+O(x^3)$. The height replacement costs $O(x^2)$ uniformly
in real twist by the earlier heat time and the first energy moment
there. Thus the mean momentum also vanishes without requiring
mixed differentiability. The square probabilities computed with
$\mathcal S'$ are the true ones because a common energy shift
cancels in normalization. Hence
$$
 A=-2\pi\,\mathbb E_\square E',\qquad
 D=\mathbb E_\square J',\qquad
 C=\log(B''/B')-A.
$$
Now apply ⟨1⟩3 when a vacuum is intended. In the nonnegative
chiral-weight case the needed momentum bound follows from
$|J|\le E+\kappa+|\lambda|$.

**⟨1⟩5.** The integral-spin full-turn phase alone gives only
$\lambda\bmod 1$, and the scalar and constant-multiplier conditions
are different.

**Proof.** For $s=J+\lambda\in\mathbb Z$,
$Z(\tau+1)=e^{-2\pi i\lambda}Z(\tau)$ term by term. Hence scalar
periodicity holds exactly when $\lambda\in\mathbb Z$, since $B>0$.
This tests $c_L-c_R$ modulo $24$ in cylinder units. If instead both
modular generators act by constant phases globally, the turn phase
is one by evaluation at $i$. The relation $(ST)^3=1$ on the
upper half-plane forces $3\lambda\in\mathbb Z$, or
$c_L-c_R\in8\mathbb Z$. These are compatibility conditions in this
model, with no assertion of anomaly cancellation on general surfaces.
If the full-turn phase is nontrivial, the identical finite word for
$b$ and $b+d$ in P3-TORUS cannot implement both uncorrected scalars
at any nonzero value. One must specify a representative and its
frame, or a compensating multiplier. By contrast P2-S uses actual
twists tending to zero and recovers the lifted $\lambda$ from a
calibrated vacuum block. For example changing $\lambda$ to
$\lambda+1$ at fixed unshifted counts leaves the full-turn phase
unchanged but multiplies the small-twist trace by $e^{-2\pi i x}$.

**⟨1⟩QED.** Steps ⟨1⟩1–2 prove the exact invariant. Steps ⟨1⟩3–5
specify which energy and momentum origins and modular data upgrade
it, and which full-turn information is lost.

## Scope

All expressions use the dimensionless time $2\pi y$. No dimensional
velocity, additive microscopic energy density, spin structure,
anomaly line or frame is derived from these formal changes of origin.
A single sector with a non-vacuum lowest state measures its effective
lowest energy. Interpreting that energy as $-(c_L+c_R)/24$ without
the vacuum condition would change the inverse problem.
