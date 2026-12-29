# P2-UNIFORM · Which uniform torus words first distinguish orientation?

**Inputs.** Use the three connected uniform genus-one families of
[P3-TORUS](../phase-03/torus.md) and unmarked scalar hypotheses of
[P2-I](first-orientation.md). The finite question concerns existence
over all normalized pure spin tensors with unrestricted finite arc
dimensions. Use [P3-TRIPLE](../phase-03/triples.md) ⟨1⟩6–8 and
[P3-BOSON](../phase-03/boson.md) at genus one. The separate arithmetic
check at the end uses [P2-T](rows.md) and is not required for the
thresholds.

**Output.** The entries below are the first possible **number of
copies** for a nonreal signal. Source scalars use no seam marking
and obey the oriented modular law.

| Uniform junction orders | Finite contraction | Calibrated source scalar |
|---|---:|---:|
| $(3,3,3)$ | 18 | 18 |
| $(4,4,2)$ | 20 | 24 |
| $(6,3,2)$ | 36 | 36 |

Over all uniform torus words the minimum is eighteen in both columns.
In the square family the two distinct twenty-copy words exchanged
by reflection can have different raw values even though they are
both squares. A measured phase at a single suitable point can fix
an existing global orientation ambiguity. There is no guarantee of
a nonreal response of a specific theory at that point.

**⟨1⟩1.** The finite and scalar tests reduce to two different
lattice comparisons.

**Proof.** By P3-TORUS the finite ordered word class is a rotation
orbit of the sublattice $L=\langle d,b+a\tau_0\rangle$ of index
$m=da$, with $0\le b<d$. Conjugate it to get the reflected lattice
in the square case and multiply that conjugate by $\tau_0$ in the
triangular case. Multiplication by $-1$ always preserves a sublattice.
Thus in both triangular cases $\tau_0=\zeta=e^{\pi i/3}$ and it
suffices to compare $\bar L$ with $L$ up to any unit, including
the extra $\zeta$ in the reflection. The square uses $\tau_0=i$.
Equality of the ordered classes forces a real contraction, and
inequality permits a nonreal contraction by P3-TRIPLE ⟨1⟩8.
The scalar test instead permits **all** complex homotheties
between the lattices. Equality again forces a real response.
Inequality permits a nonreal response by P3-BOSON, since the two
conjugate values cannot be identical as functions of the target
parameters. This also applies after division by the base scalar
to power $m$ on an open set where that real base is nonzero.
Such a neighbourhood exists around zero target two-form by
Poisson summation in P3-BOSON (2).

**⟨1⟩2.** In the square family the first ordered discrepancy is at
index five and the first scalar discrepancy at index six.

**Proof.** If $2b=0\bmod d$ reflection fixes $L$. For $da\le5$
the other possibilities all have $a=1$, $d=3,4,5$. Multiplication
by $i$ takes $\bar L$ onto $L$ if $b^2=1\bmod d$, by testing the
two generators. This handles $b=\pm1$. The two remaining lattices
at $d=5$ are $(2+i)\mathbb Z[i]$ and $(2-i)\mathbb Z[i]$.
Each is stable under every square unit and they are distinct, yet
homothetic. At index six take $(d,a,b)=(3,2,1)$. The modulus
$(1+2i)/3$ turns and translates to $2/5+6i/5$. It is not equivalent
to its mirror. In fact for height $y>1$ any modular transformation
preserving the height must have lower-left entry zero, by the
factor $|c\tau+d|^{-2}$ in the transformed height. Only integral
translations remain, which cannot reflect real part $2/5$.
Multiply both indices by four for the copy counts.

**⟨1⟩3.** In either triangular family both discrepancies first occur
at index six.

**Proof.** In the basis $1,\zeta$ the reflected generators are
$(d,0),(b+a,-a)$ and multiplication by $\zeta$ is
$(u,v)\mapsto(-v,u+v)$. Membership of $(u,v)$ in $L$ means
$a\mid v$ and $d\mid u-b(v/a)$. The table gives an exponent
$k\in\{0,1,2\}$ of $\zeta$ taking both reflected generators into
$L$, one digit for each $b=0,\ldots,d-1$. Equality follows from
equal index.

| $(d,a)$ | $k$ in increasing $b$ |
|---|---|
| $(1,a)$ for $1\le a\le5$ | 0 |
| $(2,1)$ | 21 |
| $(3,1)$ | 201 |
| $(4,1)$ | 2121 |
| $(2,2)$ | 00 |
| $(5,1)$ | 21021 |

At index six take $(d,a,b)=(2,3,0)$. Translating $3\zeta/2$
gives $-1/4+3\sqrt3\,i/4$, with height greater than one. The same
height argument as in ⟨1⟩2 rules out mirror equivalence. Multiply
the index by three or six according to the base.

**⟨1⟩QED.** The two equivalence tests in ⟨1⟩1 and the explicit
minimal indices in ⟨1⟩2–3 give the table.

## Independent finite arithmetic

[verify_rows.py](verify_rows.py) checks (5) of P2-T against the
literal spin contraction using only Gaussian integers. Use the tensor
with lexicographic entries $(1,i,1+i,2,2i,-i,-1+i,-1)/4$.
For $(d,a,b)=(5,1,2)$ and $(3,2,1)$ the respective imaginary
numerators with denominators $16^{4ad}$ are
$1413369680286720$ and $-7663143258889297920$. The test reverses
the shift independently and checks conjugation. This provides a
small-dimension diagnostic in addition to the general existence
argument. It does not test any continuum limit.
