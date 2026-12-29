# P2-P · Do the torus ratios themselves force a common discrete heat trace?

**Inputs.** An arbitrary sequence of normalized finite spin states at
one fixed positive arc triple. Use [P2-row](../../glossary.md#p2-row)
and the [P2-width](../../glossary.md#p2-width) tests below. Import
[P2-T](rows.md) and [P2-R](rectangles.md). No continuum trace,
Hilbert space identification, regularity in a modulus or higher-genus
input is assumed.

* **Fixed-word limits.** At each width $d\ge1$ fix *any* unbounded
  set $\mathcal A_d\subset\{2,3,\ldots\}$. For every fixed height
  $a\in\mathcal A_d$ and $0\le b<d$ assume
  $R(d,a,b)=\lim_{N\to\infty}R_N(d,a,b)$ exists. Step ⟨1⟩1 defines
  its forced extension at every $a\ge2$ by a positive inverse.
* **Scale.** Require $R(2,2,0)>0$ on this extension and set
  $B=R(2,2,0)^{-1/3}$. For $a\ge2$ put
  $Q(d,a,b)=B^{ad}R(d,a,b)$, extending $b$ periodically.
* **Dilation.** For positive integers $d,l$, all residues $b\bmod d$
  and every $a\ge2$ require
  $$
     Q(ld,la,lb)=Q(d,a,b).
     \tag{1}
  $$
  It suffices for each $d,l$ to check a common unbounded set of $a$
  for all these $b$. The test concerns numbers determined by the
  fixed-word limits. It compares copies of the *same* shape, without
  a factorization hypothesis on open tensors.

**Output.** All fixed-word limits $R(d,a,b)$ exist, **including**
$a=1$. The tests are equivalent, on spin data with the stated sparse
limits, to a unique common representation
$$
 Q(d,a,b)=\sum_{E,\nu}g_{E,\nu}e^{-2\pi(a/d)E}
                                 e^{2\pi i b\nu_d/d},
 \qquad B=\sum_{E,\nu}g_{E,\nu}e^{-2\pi E}.
 \tag{2}
$$
The real energies are bounded below, with finite integer multiplicities
and finite heat at all positive times. Here $\nu=(\nu_d)_{d\ge1}$
is a **compatible system of residues**, meaning
$\nu_d\in\mathbb Z/d$ and $\nu_{ld}\equiv\nu_d\bmod d$. This is an
element of the profinite completion $\widehat{\mathbb Z}$. Each energy
has a finite multiset of such labels. They need not be assumed to
arise from ordinary integers in this argument.

For each fixed $d$ and each shift sector, the sorted eigenvalues
of $B^d T_{N,d}$ converge in $\ell^1$ to the corresponding list
$e^{-2\pi E/d}$ in (2). The unshifted angular value
$q(y)=\sum_{E,\nu}g_{E,\nu}e^{-2\pi yE}$ satisfies $q(y)=q(1/y)$
for every $y>0$. No continuity of the twist was assumed.

**⟨1⟩1.** At each $d$ and each character $r\bmod d$ there is a
unique limit list of **positive** row eigenvalues, with all its
power sums of order $a\ge2$ determined by the sparse limits.

**Proof.** By P2-T (6), the discrete Fourier transform of the
measured values at each $a\in\mathcal A_d$ is a power sum of a
sublist with trace at most one. Apply P2-R ⟨1⟩1–3 to each such
sublist. The proof of coordinate convergence and uniqueness there
uses only the upper bound on the trace. Equivalently, append $N$
equal entries sharing the missing mass. They contribute at most
$N^{1-a}$ for $a\ge2$, and their vanishing maximum cannot change
any strictly positive limiting entry. All higher power sums
converge along the whole sequence by that proof. Fourier inversion
at this fixed $d$ gives all $R(d,a,b)$ for $a\ge2$. Since
$R(2,2,0)\le1$, the scale test gives $1\le B<\infty$.

**⟨1⟩2.** Write $L_{d,r}$ for the list of ⟨1⟩1 multiplied by
$B^d$. Dilation is equivalent to the following equality of
multisets with repetitions
$$
 L_{d,r}
 =\bigsqcup_{r'\equiv r\bmod d}\{t^l:t\in L_{ld,r'}\},
 \qquad r'\in\mathbb Z/(ld).
 \tag{3}
$$

**Proof.** Fourier transformation of (1) in $b\bmod d$ gives the
equality of the $a$-th power sums in (3). Indeed restricting the
twist to $lb$ at width $ld$ tests exactly $r'$ modulo $d$.
Both lists are summable at each fixed $d,l$, the powered list
because the original list is summable and bounded. Divide by a
common finite scalar so each sum is at most one. P2-R ⟨1⟩2 gives
equality from any unbounded common set of powers. Conversely (3)
gives (1) for every $a\ge2$ by raising to powers and undoing the
Fourier transform.

**⟨1⟩3.** A single spectrum of energies and finite multisets of
compatible residues give (2) at every $a\ge2$.

**Proof.** Assign $E=-(2\pi)^{-1}\log t$ to each positive entry
of $L_{1,0}$. By (3) the entire width-$d$ list before sectors is
exactly its multiset of positive $d$-th roots, so it consists of
$e^{-2\pi E/d}$. Each list has finite sum. At width one this
bounds the energies below and gives finite counts below each finite
threshold. At arbitrarily large widths it gives finite heat at every
positive time, since $1/d$ can be chosen below that time and only
finitely many energies are negative. The lists are nonempty because
$Q(2,2,0)>0$ and (3). For each fixed energy distribute its finitely
many copies by residues at widths $1!,2!,3!,\ldots$. By (3) each
partition can be refined at the next factorial, with arbitrary
choices among identical copies. Each copy defines a compatible
system at every width by reduction from a divisible factorial.
This multiset is unique. If two proposed finite multisets differed,
a single large factorial would distinguish all distinct systems in
their union, contradicting their equal multiplicities there.
Summing the positive powers in the sectors gives (2) at $a\ge2$.

**⟨1⟩4.** The scale and the imaginary-axis turn follow before using
any height-one limits beyond the exact base.

**Proof.** By ⟨1⟩3 and the scale definition,
$q(1)=Q(2,2,0)=B^4R(2,2,0)=B$.
For all $a,d\ge2$, P2-T (2) gives $Q(d,a,0)=Q(a,d,0)$.
Every positive rational height occurs with both indices at least
two by common dilation. Thus $q(y)=q(1/y)$ on positive rationals.
Heat summability at earlier positive times gives continuity and
extends the equality to all positive reals.

**⟨1⟩5.** No spectral mass is lost at height one, separately in
each shift sector.

**Proof.** The trace of the full scaled finite row is
$B^d R_N(d,1,0)=B^d R_N(1,d,0)$ by P2-T (2). For $d\ge2$ it
converges by ⟨1⟩1 to $q(d)$, and for $d=1$ it equals $B=q(1)$.
By ⟨1⟩4 this is $q(1/d)$, exactly the sum of all the limiting
sector lists at width $d$. In each sector the lower limit of
the trace is at least the sum of its limit list by finite partial
sums. There are finitely many sectors and the total matches, so
each trace converges to its own list sum. Together with coordinate
convergence this gives $\ell^1$ convergence by splitting at a
large finite rank. Fourier inversion now supplies the full limit
and (2) at $a=1$, including nonzero twists. In particular (1)
extends to that height.

**⟨1⟩6.** The tests are necessary for (2) with the stated scale.

**Proof.** If the full normalized limits have representation (2)
with $Q=B^{ad}R$, then $R(2,2,0)=B^{-3}$ and the displayed
$B$ is forced. Reducing the residues gives (1) directly. Steps
⟨1⟩1–3 give uniqueness of the lists and their compatible labels.

**⟨1⟩QED.** The two directions are ⟨1⟩1–5 and ⟨1⟩6. The proof
removes the possible mass at zero in the moment problem by comparing
the two rectangular directions. Tightness follows from that comparison.

## Scope

All inputs are equalities, inequalities and limits on fixed spin
experiments over square lifts. Passing them gives a common heat
spectrum and an action of rational rotations. Extending those
rotations to the circle and interpreting the energy origin require
further tests. The proof uses no scalar turn away from the imaginary
axis and no continuity in angle.
