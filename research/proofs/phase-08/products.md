# P8-PRODUCT · What finite replica experiment recovers all products below a cutoff?

[Register](../../dag.md#p8-product) · [Interface](INTERFACE.md)

**Inputs.** Fix the ordinary geometric theory of
[P8-CHART](charts.md) with simple vacuum, the oriented circle,
modular turn, cutoff $E$, distinct-dimension and cutoff gaps,
and positive pilot bounds of [P8-CIRCLE](circle.md).
The product means [P4-expansion](../../glossary.md#p4-expansion)
in the $1,0,\infty$ coordinates. Use the same angular sign,
three positive arc fractions and Euler convention throughout.
Fix $a=1$ and one even integer $D>2\lfloor E\rfloor$ with $D\ge2$.
Other fixed $a\ge1$ work as well.

For the physical observation map assume, on each requested finite
list, the torus identification with errors in P8-CIRCLE and the
common local and metric factor model with errors of
[P8-RATIO](quotient.md). Require a size selector giving the
indicated bounds to each requested precision, including a positive
lower bound on each raw divisor or on its scale there. One
sufficient **special construction** is [P8-BLOCK](regulator.md)
from a supplied boundary theory. The general finite statement
is independent of that construction. Use fresh
[P8-readout](../../glossary.md#p8-readout) signs or deterministic
raw boxes, with joint failure budget $0<\alpha\le1/4$. For a hard
uniform budget the fixed geometric and microscopic constants,
positive lower bounds and quantitative size rule must be supplied.
Without them step 3 also describes a pilot procedure.

**Output.** For every $0<\epsilon<1$ there is a finite list of
three-arc permutation measurements giving, with joint confidence
at least $1-\alpha$:

* the charge $c$, all included joint grades, exact integral spins
  and multiplicities as in P8-CIRCLE, with continuous errors
  $\le\epsilon$,
* the unit cap vector, antiunitary pairing, canonical product tensor
  $C_{wuv}$ for **all three grades** through $E$ and every compressed
  Virasoro generator of both chiralities, up to **one** common
  graded unitary. Each finite tensor error, including the total
  product error, can be made $\le\epsilon$ in Hilbert–Schmidt norm.

Equations (1)–(3) give a cost construction. For the regulator of
P8-BLOCK, (4)–(6) give asymptotic upper bounds on replicas, sites,
precision, preparations and classical processing. For fixed
theory, fixed cutoff and supplied constants the largest number
of simultaneous copies suffices at order
$\log(1/\epsilon)/(\log\log(1/\epsilon))^2$. There is **no**
claim that this order is necessary for arbitrary physical CFTs or
that the chart tensors alone select a microscopic local algebra.

**⟨1⟩1.** A fixed pilot determines the finite tensor signature.

**Proof.** Use P8-CIRCLE steps 1–5 initially at fixed accuracy,
decreasing the weight errors to obtain the windows of P8-SEW.
For example use its weight floor $b$ and gap $g$ of (2), and
take $\rho=\min(g/8,b/16)$ with centre errors $\le\rho/4$.
Every other distinct weight is then at distance $\ge3\rho$.
Set the P8-SEW floor to any positive rational
$\le\min_e(c_e-2\rho)$. The angular grids of P8-SPIN or just
the fixed full mesh $D$ resolve all spin multiplicities.
Group $V_E$ as the ordered direct sum of these exact joint blocks.
Choose a formal labelled vertex for every quadruple of joint
blocks of the compressed two-input two-output tensor
$X=T_F/\|T_F\|_{\rm HS}$. The family norm is at most one by
orthogonal decomposition. Include all formal reflections.
This is one [P8-orbitBall](../../glossary.md#p8-orbitball).
A priori the number of included states is at most $1/b$.
Consequently even before the pilot one can bound the number of
possible signatures and take the largest of the resources below.

**⟨1⟩2.** A finite set of invariant contractions of these blocks
gives a stable inverse to error $\epsilon$.

**Proof.** For a fully explicit first choice select entry and
dimension tolerance $e_0$ by the propagation in P8-CHART step 6,
using norm one and a positive lower bound on
$t=\langle\Omega\otimes\Omega,X(\Omega\otimes\Omega)\rangle$.
Take $e_0<1/4$ and respect the previously fixed ordering and spin
decisions. Use degree $J$ and contraction tolerance $\sigma/4$
of [P8-ORBIT](orbit.md) (1) with orbit error $e_0$.
Alternatively use [P8-DEG](degree.md) steps 2–5 to precompute
a fixed separating degree $J$ with exponent $p=\nu_J\ge1$
and constants at this signature. In the latter design there is
a sufficiently small effective $c_1>0$ for which
$$
     e_0=c_1\epsilon,\qquad
     \xi=c_1' e_0^p                                          \tag{1}
$$
suffice for orbit and contraction errors respectively, with
$c_1'>0$ chosen by P8-DEG step 5. Use P8-CIRCLE again for
the dimension and charge errors required in that propagation,
refining the pilot as needed. The first, explicit design may
have a much larger degree. The asymptotic claims use the fixed
second design. Real algebraic preprocessing there concerns only
the finite signature and polynomial contraction maps.

**⟨1⟩3.** All needed numbers are closed replica values. In
particular no state at an identified energy needs to be prepared.

**Proof.** A complete contraction with $j$ labelled vertices is
a matching with $2j$ edges, each labelled by a joint block, of
$j$ copies of $F$ or its reflected piece. Evaluate this number
to error $\xi$ by [P8-SEW](sew.md) with $B=1$, twists on mesh
$D$ and total order $M\ge2j$, choosing (2)–(3) there with slack.
[P8-TILE](tile.md) gives the exact geometry of each inserted
diagram. [P8-WORD](compiler.md) gives its three permutations.
The same applies to the double $B$ of P8-RATIO with $K=0$.
Use P8-RATIO (1),(3) for the normalized moments and the
rectangular reads in P8-CIRCLE for the common determinant.
Errors after Fourier projection include all the terms of
P8-RATIO (3). Raw estimates need only the real square and
complex quadratures of the other words, with known real values
projected if desired. The sign counts can be chosen by
[P8-RAW](raw.md) step 1 once raw radii are assigned.

The scalar $t$ in step 2 is itself a one-vertex contraction with
both edges restricted to the vacuum. P8-CHART step 1 gives
$t>0$, so successive fixed positive accuracies suffice to
establish a lower bound if one is unavailable. The positive
unnormalized vacuum entry is bounded below using the capped
sphere as in P8-RATIO step 3. Thus there is no need to know
$t$ before querying its invariant. With pilots at unknown
stopping stages use summable conditional failure allocations,
or the deterministic simultaneous-box version. For a fixed
theory within all success boxes each strict pilot terminates.

**⟨1⟩4.** A simultaneous-copy bound for the product part is
$$
 4 D^2\max\{8a,\,4aJ+M\}.                                   \tag{2}
$$
Take the maximum with P8-CIRCLE (4). With $V_0$ original vertex
labels a bound on the number of graph settings is
$$
 1+\sum_{j=1}^J(2V_0)^j(4j)!\,D^{2j}\binom{M}{2j}.            \tag{3}
$$
Add the pilot settings, the torus list and one vacuum test
list if separate. For $n_i$ copies, size $N_i$ and $k_i$ shots
of quadrature $i$ the preparation and site totals are
$\sum_i n_i k_i$ and $\sum_i n_i k_i N_i$.

**Proof.** Use the enumeration of P8-ORBIT step 6, the total-degree
composition count of P8-SEW, and P8-TILE (1). The extra setting
in (3) is the common reflected double. P8-RAW steps 1–3 apply
with union bounds, including any adaptively chosen later lists.
The orbit estimate supplies one family of tensors near a
simultaneously aligned true family. Upon compression the same
central phase acts trivially on every balanced vertex block.
P8-CHART step 1 therefore fixes the vacuum, and its remaining
steps transfer the error to the joint products, pairing and
modes. This proves the finite conclusions. If primary spaces
are also requested, exact null ranks still need the separate
hypotheses of P2-N as in P8-CIRCLE.

**⟨1⟩5.** Let $L=\log(1/\epsilon)$ and hold the class constants
and chosen signature fixed. With $A_0>0$ an upper bound on
$\pi c/6$ in P8-CIRCLE, it suffices to take
$$
 \begin{aligned}
 M &=(4 A_0 p+o(1))L/(\log L)^2,\\
 n_{\max}&\le(16 A_0 p D^2+o(1))L/(\log L)^2 .                \tag{4}
 \end{aligned}
$$
For the P8-BLOCK regulator, write $\nu=\Delta_*/4$ separately
from the invariant exponent $p$. One can use
$$
 t_{\rm reg}=(p L+O(M))/\nu,\qquad
 N_{\rm active}=O(1+L),\qquad
 \log(1/\chi)\le
 \left(\frac{7 c A_0 D^2 p^2}{2\nu}+o(1)\right)
                              \frac{L^2}{(\log L)^2},         \tag{5}
$$
where $\chi$ is a sufficient common raw absolute error. At fixed
confidence the number of preparations $T$ obeys
$$
 \log T\le
 \left(\frac{7c A_0 D^2 p^2}{\nu}+o(1)\right)
                              \frac{L^2}{(\log L)^2}.         \tag{6}
$$
For the padded choice at hole radius $1/N$ use
$\log N=(pL+O(M))/\nu$ instead. Total prepared sites multiply
$T$ by the corresponding ring size.

**Proof.** Formula (1) gives $\log(1/\xi)=pL+O(1)$.
Apply P8-SEW step 6 for the fixed edge bound $2J$, with strict
margins in its tail estimates, and P8-CIRCLE step 6 for the
fine spectral pass. The latter requires at most the same leading
order since $p\ge1$. The spin pilot has fixed cost. This gives
(4). The needed normalized tolerances can all be taken at least
$\exp(-pL-C M)$ for a fixed sufficiently large $C$, including
the polynomial loss from sharing the denominators. In detail the
coefficients of the logs in P8-RATIO (3) and P8-RAW (1) are
$O(1+M)$ and $V\le J$. The double and square are fixed positive
normalizers, $R_*\le1$ and $|Y_\Gamma|\le1$. Taking the relative
input errors below a fixed small multiple of the requested
normalized error divided by $1+M$ thus suffices, as do the
corresponding additive numerator budgets after scaling in (2)
of P8-RATIO. For the torus words use (1) of P1-LIFT as in
P8-CIRCLE, or the same division with no extra defects.
Since $Z\ge1$, the normalized bias there incurs at most
a polynomial order loss when the base error is small enough.

P8-BLOCK (1) is uniform with exponent $C'n-\nu t_{\rm reg}$.
Choose the $O(M)$ additive term in (5) sufficiently positive
to put this bias strictly within all budgets at (4).
The raw multipliers in (2) of P8-RATIO are bounded below by
$\exp(-X_f t_{\rm reg}-C''n)$ with
$X_f=(7c/8)m+(c/8)V$ from P8-BLOCK. The largest $m$ in the
list is at most $D^2(M+4aJ)$ for small enough $\epsilon$,
including all fixed pilots. Thus a common
$\chi=\exp[-(\max X_f)t_{\rm reg}-pL-O(M)]$ suffices.
Substitute (4) to obtain (5). The setting count (3) grows only
polynomially in $M$ at fixed signature. P8-RAW step 1 costs
a constant times $\chi^{-2}$ times a logarithm of the list at
fixed confidence. This gives (6) including the replicas per shot.
If $c=0$ the displayed leading coefficient vanishes, and the
unexpanded sufficient precision still applies. These are upper
bounds with a fixed set of widths, not a simultaneous limit in
cutoff and accuracy.

**⟨1⟩6.** Under the fixed-signature design, the postprocessing
after accumulating the counts is polynomial in $1+L$ bit
operations provided the fixed scalar priors are given effectively
to the needed precision with that cost. For signs there is
additional streaming work linear in the number of shots with
dyadic blocks.

**Proof.** Use dyadic counts as in P8-DEG step 5 and round
outward to polynomial bit lengths using the slack in (5).
P8-WORD uses linear word operations per permutation list.
The numbers of settings, total-degree coefficients and the
quadrature sizes of P8-SEW remain polynomial. The common
denominators through degree $M$ grow by at most powers of
order $O(M)$ of the product of the input denominators and
factorials, by the recurrences of P8-WIND step 5 and fixed
edge count. Each cyclic system of P8-SEW step 5 has polynomial
bit lengths by the same bordered-minor argument as in
P8-SEP step 5. Use rational enclosures for fixed roots of
unity, and split any elementary log or exponential evaluation
into a bounded argument and an integer scaling or power.
For example the series for $\log x$ in $(x-1)/(x+1)$ after
binary range reduction and the exponential factorial series
give polynomial bit work here. All needed exponent magnitudes
are polynomial in $1+L$. The rational feasibility search of
P8-DEG step 5 and the multiplications in P8-CHART then have
the stated cost. This excludes the one-time elimination over
the signature, preparing the physical states, proving prior
bounds and producing unknown microscopic data.

**⟨1⟩QED.** The finite experiment is given by steps 1–4 and its
regulator specialization by steps 5–6. The proof uses the circular
and geometric hypotheses only in their indicated directions.
It does not recover an arbitrary theory exactly from one finite
observation vector. The matching lower bounds in the spectral,
linear seam and direct invariant models have different access
restrictions and do not by themselves prove optimality of
(4)–(6) over genuine CFTs.
