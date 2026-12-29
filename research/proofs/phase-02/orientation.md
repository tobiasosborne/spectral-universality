# P2-O · Which orientation and phase data are indispensable?

**Inputs.** Take [P2-sample](../../glossary.md#p2-sample) values $R_j$
on any sequence satisfying [P2-S](sparse.md) (1). Use the full
[P2-trace](../../glossary.md#p2-trace) class unless specialized.
Let $F$ denote the counting measure of $(\Delta,s)$, $F^\vee$ its
reflection $(\Delta,s)\mapsto(\Delta,-s)$, and $*$ addition convolution
in the two coordinates. Reflection replaces $\lambda$ by $-\lambda$
and preserves $\kappa$. For the examples use the Narain trace (1) of
[P2-F](finite.md), with [P2-Nar](../../glossary.md#p2-nar) as the
continuum input. Imports are P2-S and P2-F. All statements are about
exact data after any fixed-word limits.

**Output.** Equality of each kind of data in the left column is
equivalent to equality of the information on the right, with no
further identifications in the specified trace class.

| Readout at every selected torus | Information |
|---|---|
| Unordered pair $\{R_j,\overline{R_j}\}$ | $(\kappa,\lambda,F)$ up to **one global** reflection |
| $\operatorname{Re}R_j$ alone, with $\lambda=0$ | $\kappa$ and $F+F^\vee$ |
| $|R_j|$ alone | $\kappa$ and $F*F^\vee$, with $\lambda$ lost |

A single orientation bit at a nonreal sample suffices in the first
row. Magnitude and real part together supply that row. Rectangular
and magnitude data together need not determine even the absolute
spins. These ambiguities occur already among compact free bosons and
their products for the relevant weaker data.

**⟨1⟩1.** Reflection complex-conjugates the trace. The first row
remains true if each sample has an independent unknown conjugation.

**Proof.** Conjugate the absolutely convergent trace term by term.
The positive base $Z_\square$ is unchanged. For two candidates
with the same unordered pairs, either their actual samples agree
on an infinite subsequence or the samples of one agree with the
conjugates of the other on one. Restrict to that subsequence.
P2-S applies there, giving equality or global reflection respectively.
The converse is immediate from the definition. In the finite tensor
experiment conjugation itself is meaningful. Simultaneously invert
the three permutations in [replica](../../glossary.md#replica) and
rename each block's summation indices by its permutation. This
exchanges ket and conjugate factors. Real data from a real state
in a product basis cannot display a nonreal twist response under a
real calibration.

**⟨1⟩2.** One can select a recovering sequence from the unordered
pairs without searching over all orientation assignments.

**Proof.** For each $j$ choose
$\operatorname{Re}R_j+i\operatorname{sgn}(x_j)|\operatorname{Im}R_j|$.
At a fixed level the imaginary spin sum
$\sum_s g_{\alpha,s}\sin(2\pi x(s-\lambda))$ is odd and analytic.
If every such sum vanishes identically all samples are real. Otherwise
take the lowest level with a nonzero sum and its first nonzero Taylor
coefficient, of odd order $k$. By P2-S ⟨1⟩1 the higher tail after
removing that level's energy factor is $o(|x_j|^k)$. The sign of
$\operatorname{Im}R_j$ eventually equals the sign of that coefficient
times $\operatorname{sgn}(x_j)$. Thus the chosen tail agrees with one
global orientation. The limits in P2-S use only tails. One may use
eventual vanishing instead of identical vanishing for the residual
test. If the two alternatives differ, some measured sample is nonreal
by ⟨1⟩1. Its imaginary sign selects the true one and is necessary
when both alternatives are allowed. The identity
$|\operatorname{Im}R_j|^2=|R_j|^2-(\operatorname{Re}R_j)^2$
gives the claimed combination of readouts.

**⟨1⟩3.** Real parts at zero momentum shift give exactly the folded
spin counts and the energy shift.

**Proof.** Here $F+F^\vee$ gives trace $2\operatorname{Re}Z$ with
base $2Z_\square$ and the same $\kappa$. It is a valid P2-trace
with possibly multiple vacua. Its real normalized samples are
$2^{1-m_j}\operatorname{Re}R_j$. P2-S applied with $\eta=1$ recovers
the indicated data because these samples are real. Conversely the
folded measure gives those samples directly, including the base from
its heat sum.

**⟨1⟩4.** Squared magnitudes give exactly the reflected convolution
and twice the energy shift.

**Proof.** The product trace $Z\overline Z$ has measure $F*F^\vee$,
energy shift $2\kappa$, momentum shift zero and base $Z_\square^2$.
All multiplicities are finite by local finiteness, and the unshifted
heat is the squared original heat. The real samples are $|R_j|^2$,
so P2-S recovers its data. Conversely these determine all magnitudes
by nonnegative square root. In particular $|\lambda|$ is not in this
invariant when the shifts are free. The first row, in contrast, retains
the sign correlation of the spins with the momentum shift.

**⟨1⟩5.** There is an ordinary equal-charge compact free-boson
example $U$ with an asymmetric signed spectrum.

**Proof.** In dimension $D=2$ use (1) of P2-F and the zero-mode
label $(p,w)=(e_1,e_1)$. It has spin $+1$. If another zero-mode
energy agrees identically as a function of $G,B$, set $B=0$ and
scale $G$ by an arbitrary positive scalar. Comparing the coefficients
of that scalar and its inverse forces
$p'p'^T=e_1e_1^T=w'w'^T$, by varying the positive symmetric matrix.
Thus $p',w'$ are separately $\pm e_1$. The cross term
$e_1^TG^{-1}B e_1$ is nonzero for some positive $G$ with off-diagonal
entry and nonzero skew $B$, so only the simultaneous signs survive.
All such labels have spin $+1$. Choose parameters outside the
countable union of proper polynomial equality sets after clearing
$\det G$. Existence follows by Baire, or take algebraically independent
matrix entries in the open parameter domain. At this energy the
zero-mode sum is therefore asymmetric. Its imaginary part at, for
example, $x=1/4$ has a nonzero coefficient at that energy. A first
nonzero coefficient cannot be cancelled for all large heights by
the exponentially smaller tail. The oscillator factor is positive
real and identical for both orientations. Hence $U(x+iy)$ is nonreal
there for sufficiently large $y$ and its real part is positive by
vacuum dominance. Reflection is realized in the same family by
$B\mapsto-B$ and $w\mapsto-w$.

**⟨1⟩6.** The remaining losses are strict even on these ordinary
continuum theories.

**Proof.** The example $U$ and its reflection have identical real
parts and rectangles but different signed spectra. The product
theories with traces $U^2$ and $U\overline U$ have identical rectangles
and identical magnitudes at **every** torus, including the same positive
base. At the point in ⟨1⟩5 their real parts differ by
$-2(\operatorname{Im}U)^2$. Therefore their folded spin counts
differ by ⟨1⟩3, even after allowing global reflection.

**⟨1⟩QED.** Steps ⟨1⟩1–4 establish both directions of all three
invariants. Steps ⟨1⟩5–6 give strict examples. To upgrade magnitudes
alone one possible extra observation is $|1+R_j|$ in a calibrated
common frame at each selected sample. Its square minus
$1+|R_j|^2$ gives $2\operatorname{Re}R_j$. A sign as in ⟨1⟩2 then
suffices. Coherent addition to a reference is an extra operation.

## Scope

Unordered orientations of a complex scalar retain more information
than averaging over orientations. At fixed vacuum offsets the
reflected convolution is a complete invariant for these magnitudes,
without an assertion that it has unique positive factorization.
Matching sums over sublattices with the same index would be a different
observation. No claim concerns all genera or the realizability of
these CFT vacua by a specified spin-chain regulator.
