# P2-L · Do torus inversion and smooth sewing give the same circle?

**Inputs.** Use the same ordered positive arcs, finite states, size
sequence, bra-to-ket permutations and [P3-periods](../../glossary.md#p3-periods).
The ket is above the real axis. Distinguish the following grants.

* **Torus only.** [P2-P](tower.md) and [P2-U](circle.md) use the
  [P2-width](../../glossary.md#p2-width) tests on square lifts and
  the sector bounds P2-U (2). Scalar modularity and the graded
  Virasoro existence test are separate there.
* **Smooth sewing.** A trial $c$ passes [P4-SPIN](../phase-04/spin-sewing.md)
  (10). This requires calibrated limits for the connected words with
  relative cycle lengths $1,2,4$ at arbitrary fixed degree, including
  the sphere, equal-source and smooth Cauchy tests in the
  [P4-frame](../../glossary.md#p4-frame) convention. Use
  [P4-CHARGE](../phase-04/coefficient.md),
  [P4-CIRCLE](../phase-04/circle.md),
  [P4-MOBIUS](../phase-04/mobius.md) and
  [P4-VIR](../phase-04/virasoro.md) on their stated geometric inputs,
  supplied by that construction. No simple vacuum is required here.
* **Microscopic alternative.** [P1-THERM](../phase-01/thermal.md)
  (2) also supplies the square-lift trace law directly when its local
  tests and ordinary flat trace sewing hold. Its ordinary
  [circle](../../glossary.md#circle) hypothesis includes simplicity.

Further imports are [P2-T](rows.md) and [P3-TORUS](../phase-03/torus.md)
for sign, [P2-V](virasoro.md) for graded uniqueness, and
[P2-C](indices.md) for the restricted measurement corollary.

**Output.** Smooth sewing implies the torus tests including scalar
modularity and the Virasoro tests. Both routes give exactly the same
joint spectrum and the same graded representation up to unitary
equivalence. In the notation of P4-CHARGE (20) and P2-U (1)–(3),
$$
 \boxed{B=Z(i)=b^{-1}=R(2,2,0)^{-1/3},\quad
 E_*=-c/12,\quad p=b\,e^{\pi c/6},\quad
 c=-12E_*=(6/\pi)\log(p/b).}
 \tag{1}
$$
Here $b$ in (1) is the rotated-square limit, not the twist index.
The formula for $g_0$ agrees even for multiple vacua. The microscopic
alternative gives the same scalar conclusions. This comparison is
downstream of both arguments.

**⟨1⟩1.** At every fixed $d,a,\ell$ the supplied square-lift law is
$$
 R(d,a,\ell)
 = Z((\ell+ia)/d)/Z(i)^{ad}
 = Z(i)^{-ad}\operatorname{Tr}
       \big(e^{-2\pi(a/d)H}e^{+2\pi i(\ell/d)S}\big).
 \tag{2}
$$

**Proof.** In smooth sewing use P4-CHARGE ⟨1⟩1. The lift repeats the
base junction factors and its full smooth conversion $ad$ times.
They cancel in the **raw** ratio before taking the limit. Apply
P4-CIRCLE (7) with $t=2\pi a/d$ and $\theta=2\pi\ell/d$. The output
angle $x-\theta$ at time $t$ gives periods $2\pi i,-t+i\theta$ in
logarithmic coordinates. Their quotient is $(\theta+it)/(2\pi)$.
This agrees with P3-TORUS (1), ⟨1⟩6 and the right shift in P2-T
⟨1⟩4, where the final top label $x$ reads bottom label $x-\ell$.
In the microscopic alternative use P1-THERM (2) with the same
positive spin phase. The trace is absolutely convergent at each
positive height. No interchange of size with degree is needed.

**⟨1⟩2.** All calibrations and sector lists agree.

**Proof.** Put $B=Z(i)>0$. The indices $(2,2,0)$ and $(2,1,1)$
in (2) give $B^{-3}$ and $b=B^{-1}$, the latter by the scalar
rotated square. The factor $B^{ad}$ removes every base power, so
integer dilation preserves the result. By P2-P and Fourier inversion,
the limiting scaled row $B^d T_{N,d}$ in character $r$ has exactly
the list
$$
 \{ e^{-2\pi E/d} : H=E,\ S\equiv r\bmod d\}
$$
with repetitions. Indeed (2) supplies all its powers and P2-P gives
$\ell^1$ convergence of the sorted lists at each fixed $d,r$.
The residue sign is fixed by the Fourier factor $e^{-2\pi i r\ell/d}$.
Full modular invariance holds for these ordinary scalar flat tori.

**⟨1⟩3.** The light bound and both vacuum formulas agree.

**Proof.** P4-CIRCLE gives $H=D-c/12$ and a cap at $D=S=0$.
P4-MOBIUS gives $D\ge|S|$, hence $E_*=-c/12$ and every lowest
state has $S=0$. These are also the ordinary clock and weights in
the microscopic alternative. By ⟨1⟩2 the largest entry in each
sector obeys P2-U (2). At width one the top normalized entry is
$p=e^{-2\pi E_*}/B$, giving (1). The P2-U limit
$Q(1,a,0)e^{2\pi a E_*}$ equals $R(1,a,0)/p^a$ exactly. The latter
is P4-CHARGE (20) since P2-T (2) equates the two rectangular
directions. Both count the full dimension-zero multiplicity.
Neither selects a vector inside a degenerate block.

**⟨1⟩4.** Signed chiral weights and their Virasoro multiplicities agree.

**Proof.** For each finite $D=E-E_*$ take $d>2D$ in ⟨1⟩2.
The residue has only one representative in $[-D,D]$. P2-U thus
recovers precisely $S$ and $(h,\bar h)=((D+S)/2,(D-S)/2)$.
On the smooth route P4-VIR (27) gives the unitary mode pair with
both central terms equal to the trial Weyl coefficient. Apply
P2-V to these realized counts. Its tests pass and its quotient
towers are unitarily equivalent to those of P4-VIR. On the
microscopic alternative the same conclusion about towers requires
the unitary mode action or the P2-V tests separately.

**⟨1⟩5.** Under either scalar supply one may restrict the readouts
for **identification** to the four-copy reference and one mixed
quadrature at each of any unbounded set of selected indices.

**Proof.** Equation (2), its scalar change of basis and ⟨1⟩3 supply
the inputs of P2-C, including when $g_0>1$. Apply that result to the
explicit cyclic words there. The reduced list does not itself verify
the discarded compatibility or sewing hypotheses.

**⟨1⟩QED.** Steps ⟨1⟩1–4 prove the agreement including (1).
Step ⟨1⟩5 distinguishes conditional identification from recognition.

## Scope of the converse

The torus tests alone reconstruct a spectral interpretation. They
do not construct the smooth sewing tensors, choose a cap, identify
primary vectors in the product basis, or control a lattice
Hamiltonian. Even when the graded representation test passes, those
additional tasks require further inputs. The smooth route supplies
extra structure and the microscopic route has its own local hypotheses.
No earlier theorem in any of these routes uses this comparison.

The closure in (2) is the full ordinary circle trace. A selected
neutral vacuum representation, an invariant projection, and a
spatially twisted sector require their own identification of the
closing trace and its transformation under the turn. No equality
between such a sector and the full trace enters this result.
