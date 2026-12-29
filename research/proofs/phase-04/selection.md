# P4-SELECT · Which inputs must be chosen before the local spin tests?

**Inputs.** A sequence of finite spin unit vectors at the same three
cuts as in [P4-SPIN](spin-sewing.md), including exact raw square,
rectangle and rotated-square overlaps. Fix the numerical target metric,
coordinates, orientation, smooth caps and the *form* of the scalar Weyl
law in [P4-frame](../../glossary.md#p4-frame). For a real number $d$
let $\mathrm{Planar}(d,t)$ denote precisely the hypotheses of
[P1-REFINE](../phase-01/refine.md) and [P1-PLANE](../phase-01/planar.md)
at that coefficient, positive common local divisors $t_{p,k,N}$ and
relative cycle lengths $1,2,4$. In particular this retains the
microscopic maps, residual comparisons, one norm test, tightness and
the matched gauges in (2)–(3) of P1-PLANE. Use [P1-RP](../phase-01/positivity.md),
[P1-CAL](../phase-01/calibrate.md) and [P4-CHARGE](coefficient.md).
No continuum charge, convergence or local estimates are silently
included in the raw input.

**Output.** Two consistent orders of use are possible.

* Fix $d,t$ independently, then prove $\mathrm{Planar}(d,t)$.
  This suffices for P4-SPIN at $d$ and forces $d$ to equal the raw
  expression (20). This is a theorem of uniqueness *conditional on
  passing*, not a procedure for finding a successful microscopic model.
* Alternatively compute the limits $M_m,b,p$ in (20) from raw numbers
  before any geometric normalization. If any required finite, strictly
  positive limits fail, no such planar witness exists. Otherwise the
  only candidate is $d_*=(6/\pi)\log(p/b)$. One still has to verify
  the open tensor hypotheses at this candidate, or directly the
  scalar requirements of (10). For the latter the six inverse-pair
  divisors are sufficient to compare with any passing positive
  normalization. This prescription requires exact sequential limits
  or independent estimates supplying them. It is not a finite test.

**⟨1⟩1.** At each fixed $d,t$ the implication
$\mathrm{Planar}(d,t)\Rightarrow$ the scalar tests of (10) uses no
reconstruction or charge inference.

**Proof.** P1-REFINE uses the smooth integrals numerically at $d$.
P1-PLANE gives existence, isometric consistency, sphere normalization
and the smooth Cauchy property of precisely these limits. Use their
order of quantifiers. Comparisons at fixed finite meshes take the
size limit first. Tails and convergent compressed matrix elements
are then required along shrinking meshes in common gauges. Neither
choosing the matching gauges nor testing tightness follows from
unmeasured closed Hilbert data.

**⟨1⟩2.** At any fixed trial satisfying ⟨1⟩1, replacing $t$ in
the **closed** quotients by the six measured inverse-pair divisors of
P4-SPIN changes no limit.

**Proof.** For $k=2,4$ the two-junction sphere condition says
$Y_{pq,k,N}/(t_{p,k,N}t_{q,k,N})\to1$, in the notation of P4-SPIN.
These numbers are positive by P1-CAL ⟨1⟩1. Substitute in the three
positive square roots to get $\widehat t_{p,k,N}/t_{p,k,N}\to1$.
At each fixed word the product contains finitely many factors and
the original closed quotient has a finite limit, including zero.
This argument gives no new choice of open tensor gauges and does
not assert that any prescribed factorization algorithm on open bands
is stable under replacement of the divisors.

**⟨1⟩3.** A successful trial implies the raw calibration (20),
independently of the chosen positive divisors.

**Proof.** Apply P1-RP and P4-SPIN to ⟨1⟩1–2. The double and matching
positivity thus obtained permits the independent geometric construction.
P4-CHARGE now applies, including its proof that at any trial **all**
divisors on the unramified square ratios cancel. This yields exactly
the raw expression for $d$ and the vacuum multiplicity. For two
successful trials the right side is the same, proving uniqueness.

**⟨1⟩4.** Computing (20) first is a logically independent screening
step.

**Proof.** The expressions in its raw quotients require neither $d$
nor $t$ nor the existence of the higher-genus normalized limits.
Take size first for each specified word, then send the rectangle
order to infinity. The contrapositive of ⟨1⟩3 excludes witnesses
when the required limits fail. When they exist, the candidate is
just a real number at which the upstream estimates can be attempted.
Its calculation cannot certify those estimates or even a consistent
torus trace by itself.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give both routes. This module is downstream
of P1-PLANE and P4-CHARGE. Neither upstream module imports it. No
self-consistency equation in place of a microscopic estimate, and
no simultaneous mesh, size and replica limit, is used.
