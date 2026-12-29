# P4-SPIN · From scalar limits of spin overlaps to unitary sewing

**Inputs.** This is a downstream application of [P1-RP](../phase-01/positivity.md),
[P3-COLLAR](../phase-03/collar.md), [P4-SEW](sewing.md),
[P4-CIRCLE](circle.md) and [P4-FIELD](fields.md). Use these precise
hypotheses on numbers.

1. Fix three ordered positive arc fractions, one common sequence of
   finite spin unit vectors and the [P3-relative](../../glossary.md#p3-relative)
   orientation. Measure complex [replica](../../glossary.md#replica)
   overlaps at each fixed degree for connected words whose *relative*
   permutations have only cycle lengths $1,2,4$. No degree bound.
2. Fix a trial real $c$, the [P4-frame](../../glossary.md#p4-frame)
   scheme and the positive geometric conversion $G(w;h)$ in P1-RP (1)
   using one reflection-symmetric target and its fixed radial profiles.
   Choose positive common divisors $t_{p,k,N}$ at junction $p$, length
   $k$, with $t_{p,1,N}=1$. A prescription using only the measurements
   takes the six inverse-pair words of [P1-CAL](../phase-01/calibrate.md).
   Write $Y_{pq,k,N}=W_N(D_{pq,k})/G(D_{pq,k};h_0)$ and take
   $t_{p,k,N}=(Y_{pq,k,N}Y_{pr,k,N}/Y_{qr,k,N})^{1/2}$ for distinct
   $p,q,r$ and $k=2,4$. These are positive for finite spin states by
   P1-CAL ⟨1⟩1. Their definition needs no factorization ansatz.
3. At each fixed word in 1 take the limit
   $$
   z_f=\lim_{N\to\infty}
      \frac{W_N(w)}
       {G(w;h_X)\prod_{p}\prod_{\gamma\ {\rm at}\ p}t_{p,|\gamma|,N}} .
                                                                    \tag{10}
   $$
   Require existence as a finite complex number, one on spheres, and
   the compatibility tests of [P4-CLOSED](closed.md). This includes
   equal-source agreement in the stated frames and the smooth Cauchy
   test after Weyl transport. Reflection is automatic with the given
   symmetric choices and reflected words. These are assumptions on
   the scalar limits. No preassigned continuum Hilbert spaces, heat
   spectrum, open piece limits, trace Gram tests or MW theorem.

**Output.** The data have a unique continuous oriented closed extension
in this scheme. There exists exactly one unitary equivalence class of
[P4-representations](../../glossary.md#p4-representation) on the
oriented metric pieces with standard parametrized collars realizing it.
This gives a signed circle action, a unit cap state, nondegenerate
geometric insertions and all their separated amplitudes. Equivalence
is simultaneous over the whole family of pieces. In particular two
families satisfying 1–3 with equal $c$ and equal (10) reconstruct the
same representation and the same amplitudes up to that equivalence.
Conversely equality of the resulting representations in this scheme
forces equality of (10). This assertion concerns the ideal limiting
experiment. It does not identify a microscopic regulator or require
that the full tables agree before renormalization.

**⟨1⟩1.** The input gives a single finite continuous closed scalar.

**Proof.** Connected data suffice since a disconnected word is a
product of connected words, including the geometric conversions and
all the cycle divisors. Use P1-RP ⟨1⟩1, which uses the small-cycle
density of P3-NET and the extension proof of P4-CLOSED. Continuity
here is the conclusion of the **assumed Cauchy test**, independent
of finite-spin positivity. In particular a candidate extension's
continuity in smooth metrics and agreement with (10) could instead
supply this hypothesis.

**⟨1⟩2.** All trace Gram matrices and all the required closed matching
values are supplied, even though no approximating family per open
state has a prescribed limit.

**Proof.** For a finite list of parallel pieces and any finite matchings,
P3-COLLAR approximates all simultaneously, with the same seam
subdivision, adjacent face data and matched metric near corresponding
ports. Permutations and self-gluings are included. A finite list can
already incorporate independent lengths or twists of its cylinders.
P1-RP ⟨1⟩2–5 factors the positive divisors by pieces and realizes the
approximating matchings as ordinary finite contractions at each size.
The mixed matrices are Gram matrices. Take the spin limit on each
fixed approximating word first, then the smooth metric limit of ⟨1⟩1.
This gives positivity on every finite list. P1-RP ⟨1⟩6 uses only
the implication from standard to arbitrary static cuts and trace
pairings in P4-RP, whose standard positivity premise has now been
proved. No implication from abstract positivity to a spin realization
is used. The order of these quantifiers permits separate approximations
for different finite lists, since all target values are given by the
single scalar in ⟨1⟩1.

**⟨1⟩3.** This supplies every remaining hypothesis of P4-SEW.

**Proof.** Take the geometric collection of **all** smooth standard
pieces, including arbitrarily short but positive cylinders. Every
piece can expose shorter collars on its finitely many legs. Matching
and relabelling are geometric operations. Their order does not change
the isometry class of the result. Unitality, multiplication, reflection
and finiteness are scalar properties from ⟨1⟩1. Closing a cylinder
of any fixed length $t>0$ is an ordinary smooth torus. This family
is smooth for positive $t$, so its heat loop is continuous by ⟨1⟩1.
There is no test at $t=0$. Applying ⟨1⟩2 to permutations of arbitrary
finite unions of such cylinders supplies P4-HEAT's tests. The resulting
trace statement, integrality and actual heat spaces are consequences
of the construction. None is added as a spectral premise.

**⟨1⟩4.** The equivalence and insertion claims follow.

**Proof.** Apply P4-SEW ⟨1⟩1–8 to ⟨1⟩2–3, then P4-CIRCLE and
P4-FIELD in this geometric representation. Closed numbers uniquely
determine the representation and are unchanged by its isomorphisms.
In evaluating contraction filters, first use the preceding limits for
each fixed cylinder length or diagram. Only afterwards take filter,
spectral or insertion limits. Equal scalars on the dense data give
equal scalars everywhere by ⟨1⟩1.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the assertion. This result is downstream
of P1-RP and never a premise of the geometric extension, approximation,
or abstract reflection lemmas.

## Remaining distinctions

* P1-SEW is one possible **stronger** physical supply of scalar limits,
  with its own continuum pieces and local tests. It is not required by
  this implication. A trial $c$ and a closed normalization law were
  specified here. An arbitrary spin state need not pass the tests.
* (10) determines the chosen Euler representative only. The ambiguity
  and absolute-scale repair in [P4-EULER](euler.md) apply when the
  observed quantities have the corresponding local factor model.
* The statement by itself gives neither a simple ground eigenspace
  nor a family of bounded insertions tagged by proper subintervals.
  A reconstruction with those outputs must prove or test the additional
  properties. This result does not assume a simultaneous limit in
  degree, genus, cutoff or collar width.
