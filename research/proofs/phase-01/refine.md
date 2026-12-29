# P1-REFINE · Can a single open substitution control every closed refinement?

[Register](../../dag.md#p1-refine) · Proposed microscopic test

**Inputs.** Let $f:X\to Q$ be any word cover of degree $n$, with
$Q$ the ordered real sphere and square double-triangle marking of
[P3-TORUS](../phase-03/torus.md). Use
[P3-TRIPLE](../phase-03/triples.md) and
[P3-NET](../phase-03/net.md) step 2 for the division map $D=D_3$
induced by multiplication by **three** on the square torus. Here
$D$ denotes that map, not the energy operator. Use a set of allowed
local degrees $\mathcal L$ containing $\{1,2,4\}$, for instance
this set itself or all positive integers. Require every cycle of
each of the three relative permutations to have length in
$\mathcal L$. Repetitions and arbitrary finite degree are allowed.

Fix a trial real $c$, a reflection-symmetric target metric with
cylindrical ends, coordinates and radial caps. Use precisely
[P4-frame](../../glossary.md#p4-frame) and the **numerical definition**
of the positive geometric factor in [P1-RP](positivity.md) (1),

$$
 G(f;h)=\exp\left(L_h\left(\tfrac12\log(h'_f/h)\right)
                -\tfrac12\sum_i k_{\ell_i}-n C_1\right),\qquad
 C_1=a_1-\tfrac32 k_1 .
$$

Here $h$ is any fixed smooth conformal metric on $X$. The log
ratio is that of conformal metric coefficients. $h'_f$ is the
lifted exterior filled in identical radial power charts, $a_1$
the exponent of the one-sheet capped sphere over the unit round
one, and $k_\ell$ the analogous exponent of a cap double. No
theorem about continuum amplitudes is used. Take positive factors
$t_{p,\ell,N}$ with $t_{p,1,N}=1$ at the same three cuts of the
same finite spin vector $\psi_N$ and set
$$
 Q_N(f;h)=\frac{W_{\psi_N}(f)}
               {G(f;h)\prod_i t_{p(i),\ell_i,N}} .
$$
For example use the six inverse-pair calibrations of
[P1-CAL](calibrate.md) in the restricted case. At this point
there is no scalar limit hypothesis, even at spheres.

**One open tensor.** Subdivide the ket hemisphere of $Q$ by the
preimage under $D$ of the target equator. Contract $\psi_N$ on the
small ket faces and its conjugate on the small bra faces along all
interior edges. Keep the unpaired labels of each old arc together
as one new leg, in fixed order with the corresponding conjugate
spaces for bra labels. Denote the resulting three-leg vector by
$\Xi_N$. Require $\Xi_N\ne0$ eventually, and use the normalized
$\phi_N=\Xi_N/\|\Xi_N\|$.

**Local tests.** Let $h_0$ be unit round on $Q$. For $D$ call a
vertex *new* if it is not one of the three original marks. In the
following expressions $p(i)$ labels the target value of that
vertex, and $\ell_i$ its local index.

1. Test the one norm
   $$
   u_N=\frac{\|\Xi_N\|^2}
       {G(D;h_0)\prod_{i\,{\rm new\ in}\,D}t_{p(i),\ell_i,N}}
       \longrightarrow1 .                                      \tag{1}
   $$
2. Compare the original and new **individual vectors** by
   [P1-LOCAL](local.md), allowing independent arc isometries
   and using common middle and auxiliary Hilbert spaces as in
   step 5 there. The scale ratios
   $\lambda_{p,\ell,N}/\lambda_{p,1,N}^{\ell}$ are respectively
   $t_{p,\ell,N}$ and $t_{p,\ell,N}\,r_{p,\ell}$, with the
   positive geometric constants $r_{p,\ell}$ computed in step 3
   below. Require the following, writing tildes for $\phi_N$.
   * The $B_N,\widetilde B_N$ are bounded, their difference
     tends to zero in norm, and their auxiliary legs are tight.
     The last means that for every $\varepsilon>0$ some fixed
     finite-rank projections $Q_p$ make
     $\|(I-I_M\otimes\bigotimes Q_p)B_N\|<\varepsilon$
     eventually. Both one-sheet $s$'s of P1-LOCAL are bounded
     below by a common positive number.
   * For each fixed $(p,\ell)$ needed, both scaled cycle operators
     are uniformly bounded and $J_{p,\ell,N}-\widetilde J_{p,\ell,N}$
     tends weakly to zero in matrix elements. No common limit of
     either operator is required.
   * Use exact single-copy factorizations or require the residual
     distances of both to be $o(\prod_i t_{p(i),\ell_i,N})$
     at every fixed word. When $\mathcal L$ is finite, decay
     faster than every power of the minimum of one and all the
     $t$'s suffices, with convergence to zero also when that
     minimum stays bounded below.

**Output.** For every such fixed word, $Q_N(f;h)$ stays bounded
as $N\to\infty$ and for every **fixed** $j\ge0$,
$$
 Q_N(D^j f;h)-Q_N(f;h)\longrightarrow0 .                          \tag{2}
$$
This is invariance of limiting values under arbitrarily fine
subdivision in the indicated order of limits. Existence of the
limits and compatibility between unrelated maps are separate
questions. No Hilbert theory of continuum surfaces is assumed.

**⟨1⟩1.** $D$ has degree nine. It fixes the three marked points
with local index one, has real equator mapped into the real equator,
and has no other local indices outside $\{1,2,4\}$.

**Proof.** Multiplication by three fixes every two-torsion point,
including the quarter- and half-turn centres modulo translations.
It commutes with the square rotations and complex conjugation.
The local degree on the quotient is the ratio of the two stabilizer
orders by the power charts in P3-NET step 2, valid also for odd
multipliers. Their orders are $1,2,4$ and are unchanged at the
original three points. The torus multiplication has degree nine,
hence so does the quotient. Thus **each** original vertex of $f$
retains its ordered type under $D f$, and each new one in $D$
has $n$ distinct lifts of that type. No length larger than an
already allowed one is required.

**⟨1⟩2.** The raw substitution is exact:
$$
 W_{\psi_N}(D f)=\|\Xi_N\|^{2n} W_{\phi_N}(f).                    \tag{3}
$$

**Proof.** Real edges of every original face map under $D$ into
the real graph. A small face interior cannot cross an original
edge. Grouping by original face therefore gives the same open
tensor on each of its $n$ ket occurrences. Reflection gives the
conjugate on each bra occurrence. Original glued edges match all
their new labels pointwise, yielding (3). At one sheet the
right side is $\|\Xi_N\|^2$. No scalar limit was taken.

**⟨1⟩3.** The geometric substitution is exactly
$$
 G(D f;h)=G(f;h)\,G(D;h_0)^n\prod_i r_{p(i),\ell_i}.              \tag{4}
$$
In the product $i$ ranges over the original vertices of $f$.

> **⟨2⟩1.** Put
> $J(f)=L_{h'_f}(\tfrac12\log(h'_{Df}/h'_f))$ solely for this
> step. Its difference from $nJ(1)$ is a sum of local real
> numbers indexed by the original vertices.
>
> **Proof.** Outside three small fixed discs on $Q$ centred at the
> original marks, $h'_f=f^*h'_1$ and $h'_{Df}=f^*h'_D$. Indeed
> $f$ is locally unramified there, so smoothing at preimages of
> the **new** vertices of $D$ is exactly pullback of their
> smoothing. Choose the numerical cap radii in the input small
> enough that the power-chart smoothing neighbourhoods of the
> three old vertices for the identity and $D$ are contained
> in these discs and the new ones are disjoint from them.
> This is possible for the single map $D$ independent of $f$.
> On the exterior the log Weyl density is the pullback of that
> for $J(1)$. On a disc at $p$ use the power chart of index
> $\ell$ and compute the integral of the same density with
> both filled metrics in that chart. Call this $I_{p,\ell}$,
> including the coefficient $c/(24\pi)$. Both metrics depend
> there only on $p,\ell$ and the fixed target data, with root
> rotations preserving the integral. The original source
> reference $h$ is absent. Thus
> $$
> J(f)-nJ(1)=\sum_i
>    (I_{p(i),\ell_i}-\ell_i I_{p(i),1}).
> $$
> If larger radii were specified initially, the same computation
> applies after changing them simultaneously. The change of $G$
> by $\prod_i(R'_{p(i)}/R_{p(i)})^{x_{\ell_i}}$ follows directly
> by the cap integral of P1-RP step 3.3. In (4) these factors
> cancel by step 1, so $r$ is unchanged.
>
> **⟨2⟩2.** Set
> $r_{p,\ell}=\exp(I_{p,\ell}-\ell I_{p,1})$.
>
> **Proof.** The Weyl cocycle makes the exponent difference before
> the double and one-sheet terms exactly $J(f)$. The changes in
> those remaining terms are $n$ copies of the changes at one
> sheet, since only new vertices enter. The numerical factor of
> the identity over $h_0$ is one. Subtract the one-sheet equality
> $n$ times and use step 1 of this subproof. In particular
> $r_{p,1}=1$.
>
> **⟨2⟩QED.** Exponentiate to obtain (4), with all local numbers
> computable before any higher-genus test.

**⟨1⟩4.** For a fixed $f$, the following two normalized spin
contractions are bounded and their difference tends to zero:
$$
 \frac{W_{\psi_N}(f)}{\prod_i t_{p(i),\ell_i,N}},
 \qquad
 \frac{W_{\phi_N}(f)}
      {\prod_i (t_{p(i),\ell_i,N} r_{p(i),\ell_i})}.
$$

**Proof.** P1-LOCAL (1) expresses each, up to $o(1)$, as a
matrix element divided by $s^n$. The unitaries reordering the
legs are the same in both descriptions. Boundedness follows
from the product bound and the lower bounds on $s$. For the
difference use P1-LOCAL (2) with the **second** comparison
depending on $N$. Tightness controls the projection error. On
the fixed finite auxiliary compressions weak convergence of the
differences implies norm convergence. The same proof at one
sheet controls the change of $s$, and division by the powers
is continuous under the stated bounds.

**⟨1⟩5.** Equation (2) holds.

**Proof.** Substitute (3) and (4) in $Q_N(D f;h)$. The result
is the second expression in step 4 multiplied by
$u_N^n/G(f;h)$. The first expression divided by $G(f;h)$ is
$Q_N(f;h)$. Apply (1) and boundedness. The same local tests
apply to $D^a f$ at any fixed $a$ by step 1. Telescope finitely
many times for the requested $j$.

**⟨1⟩QED.** Steps 1–3 prove the two substitution laws and steps
4–5 establish the microscopic criterion. The input compares just
one state with a patch of nine faces and its local end operators.
It does not compare any two closed surfaces of positive genus.
For unrestricted $\mathcal L$ one needs each length separately.
The conclusion is pointwise in refinement depth, with the size
limit first.
