# P2-B · How sparse can the torus recognition menu be?

**Inputs.** Start from the arbitrary pure spin sequence of
[P2-T](rows.md). At each width $d\ge1$ choose any unbounded set
$\mathcal A_d\subset\{2,3,\ldots\}$, and at each $a\in\mathcal A_d$
choose just one twist $b(a)\bmod d$. Take as data only the
fixed-word limits of
$$
 L\big(R_N(d,a,b(a))\big),\qquad
 L(w)=w\quad\text{or}\quad L(w)=\operatorname{Re}w+\operatorname{Im}w .
 \tag{1}
$$
Use one fixed readout type per width. The order of $b$ means the
order of $e^{2\pi i b/d}$. A residue **recurs** if it is chosen at
unbounded heights. Import [P2-A](angles.md) ⟨1⟩1 for cyclotomic
irreducibility, [P2-P](tower.md) and [P2-U](circle.md) for the later
recognition tests. No assumption on a continuum theory is needed.

**Output.** The following rule suffices to determine, and force
convergence of, the **full complex** table for every $d\ge1$,
$a\ge2$ and $b\bmod d$.

* For each divisor $e\mid d$, at least one residue of order $e$
  must recur.
* In the mixed real case, for each such $e$ divisible by four,
  require recurrent residues $b=(d/e)t$ of **both** unit classes
  $t\equiv1,3\bmod 4$, $\gcd(t,e)=1$.

Thus one mixed real number per chosen height suffices. For example
cycle through $0$ and the residues $\pm d/e$ for $e>1$ dividing
$d$, dropping the minus sign when $4\nmid e$. On **all** heights
one can simply take $b(a)=a\bmod d$. If the scale and dilation tests
of P2-P pass on the recovered table, all height-one limits are forced
as well. P2-U can then be applied. These are exact infinite-data
statements. The rule is also necessary at a single width in the
larger model of arbitrary positive rows commuting with a cyclic shift
and of trace at most one.

**⟨1⟩1.** At fixed $d$ the problem is governed by the kernel on
$\mathbb Z^d$ of
$$
 n\longmapsto
 \left(L\left(\sum_{r=0}^{d-1}n_r e^{2\pi i br/d}\right)\right)
       _{b\ \mathrm{recurrent}} .
 \tag{2}
$$

**Proof.** By P2-T (1),(6) there are $d$ nonnegative sector lists
of total sum at most one. On an arbitrary size subsequence take a
further subsequence with decreasing padded lists converging
coordinatewise, simultaneously for these $d$ sectors. The $j$-th
entry of each is at most $1/j$, so every power sum of order $a\ge2$
converges by domination. The limiting lists represent (1). If two
such families of lists differ at positive entries, there is a largest
positive base $t$ with different sector multiplicities, since
summability gives finitely many entries above each positive threshold.
Subtract the two representations, cancel all larger bases, divide by
$t^a$, and let $a$ increase along the occurrences of a recurrent $b$.
Smaller bases $u$ contribute zero in the limit by domination by $u/t$.
The integer difference at $t$ is in the kernel of (2). Trivial
kernel therefore fixes every positive entry and hence forces all
the claimed limits by subsequence uniqueness.

**⟨1⟩2.** The entries can actually be extracted when the kernel is
zero.

**Proof.** Start with (1) after the size limits. After subtracting
the contributions of previously found larger bases, take the upper
limit of the $a$-th roots of absolute residuals over $\mathcal A_d$.
If a largest remaining $t>0$ exists, domination as in ⟨1⟩1 gives
an upper bound $t$ and equality along a recurrent $b$ with nonzero
projection of its multiplicity vector. Such a $b$ exists by
injectivity of (2). The residuals divided by $t^a$ along each
recurrent residue now give (2) for the unknown counts. The finite
integer search is bounded by $1/t$ for the sum of those counts.
Subtract this block and continue. A zero upper limit means there
is no positive base left. The label $0$ for an eigenvalue contributes
nothing at the observed orders. The test makes no finite stopping
claim from noisy inputs.

**⟨1⟩3.** In the complex case the kernel is zero exactly under
the first rule.

**Proof.** Identify $n$ with an integer polynomial of degree $<d$.
Rationally the evaluations at one primitive root for each divisor
$e\mid d$ are an isomorphism
$$
 \mathbb Q[z]/(z^d-1)\ \longrightarrow\
 \prod_{e\mid d}\mathbb Q(\zeta_e),\qquad \zeta_e=e^{2\pi i/e}.
$$
Indeed use P2-A ⟨1⟩1 and the polynomial Chinese remainder theorem.
Choosing another primitive root changes a component by an automorphism.
If a component is missing, put one there and zero elsewhere, take the
inverse image and clear denominators.

**⟨1⟩4.** In the mixed real case the second rule is exactly the
extra requirement.

**Proof.** A nonzero $w$ has $L(w)=0$ exactly when $w/\bar w=-i$.
For $4\nmid e$, the field $\mathbb Q(\zeta_e)$ does not contain $i$.
For odd $e$ use the degree doubling of adjoining $i$ as in
P2-A ⟨1⟩2. For $e$ twice odd the field equals that of the odd part,
by inclusion and equality of degrees. Thus one such projection
suffices. For $4\mid e$ write $\sigma_t(\zeta_e)=\zeta_e^t$.
The equation $L(\sigma_t w)=0$ for nonzero $w$ becomes
$w/\bar w=-i^{t^{-1}}$, where the exponent is inverted modulo $e$.
This uses commutation with complex conjugation and
$i=\zeta_e^{e/4}$. Units satisfy $t^{-1}\equiv t\bmod4$, and the
two unit classes give opposite required ratios. Both force $w=0$.
With one class alone $1-i$ or $1+i$ gives a nonzero solution.
As in ⟨1⟩3, isolate the failed component and clear denominators.

**⟨1⟩5.** Finitely many extra readouts cannot cure a nonzero kernel
in the positive-row model.

**Proof.** Take $n\ne0$ in (2). All chosen nonrecurrent residues
occur below a common finite height bound $K$, since the set of
residues is finite. Put $c_j=(-1)^j\binom{K+1}{j}$ and
$t_j=\epsilon(j+1)$ for $0\le j\le K+1$. Then
$\sum_j c_j t_j^a=0$ for $0\le a\le K$ by the $(K+1)$-st finite
difference of a polynomial. At base $t_j$ use the positive part
of $c_j n$ as the counts of one row, and its negative part as the
counts of the other. Choose $\epsilon>0$ small enough for both
traces to be at most one. At height $\le K$ the complex sums agree
for every twist, and above $K$ every selected difference vanishes
under (2). Yet the positive lists differ, so some full-table value
at height $\ge2$ differs by Fourier inversion and largest-base
extraction. The finite sector lists fit actual permutation shifts
if desired. On a sufficiently large alphabet there are arbitrarily
many distinct orbits of length $d$ under cyclic shift, each with
every character once. Use enough such orbits and pad by zero
eigenvalues. This is a row-level obstruction. It does not construct
a common spin state producing arbitrary prescribed rows across widths.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the inverse from the stated
recurrent measurements. They supply the fixed-word part of P2-P,
whose remaining tests imply convergence even at height one.
Step ⟨1⟩5 gives the precise lower-bound scope.

## Measurement count

One can schedule just one new readout at each member of an unbounded
sequence of **distinct indices** $m=da$. Enumerate the required
width-residue pairs repeatedly, and choose each new $a$ large enough
to exceed the preceding index after multiplication by $d$. This
design is independent of the states. With a prescribed unbounded
set of available copy counts one can pad to the next sufficient
count by idle sheets. Here widths must also be covered. Under an
independent continuum trace law, [the single-word inversion](indices.md)
can instead use any given unbounded set of indices without padding.
