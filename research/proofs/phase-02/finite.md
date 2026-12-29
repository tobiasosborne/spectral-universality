# P2-F · Can boundedly many exact replica probes ever suffice universally?

**Inputs.** Use the compact free bosons on a $D$-torus, $D\ge1$ an
integer, with $c_L=c_R=D$. Work in marked parameters
$G=G^T>0$, $B=-B^T$ of size $D$. Take $\alpha'=1$ and the continuum
formulas of [P2-Nar](../../glossary.md#p2-nar), equations (2.19),
(A.5)–(A.7), writing $\eta_{\rm D}$ for the Dedekind eta function.
For $p,w\in\mathbb Z^D$ the zero-mode contribution is
$$
 E_{p,w}=\tfrac12\big[(p+Bw)^T G^{-1}(p+Bw)+w^T G w\big],
 \qquad s_{p,w}=p^Tw .
$$
Thus the oriented trace is
$$
 Z(x+iy)=|\eta_{\rm D}(x+iy)|^{-2D}
 \sum_{p,w} e^{-2\pi y E_{p,w}+2\pi i x s_{p,w}} .
 \tag{1}
$$
Use the exponent $2D$ in (2.19) for the oscillator factor. Only its
independence of $(G,B)$ is needed for ranks. The optional closed-surface
consequence uses (3.1), (A.22)–(A.24) in the scheme with moduli-independent
oscillator factors and fixed metric conventions. These are continuum
inputs. Imported results are [P2-J](jacobian.md) and
[P2-C](indices.md) for the concluding comparison.

**Output.** On an open dense set of marked parameters any $D^2$
sufficiently high distinct rectangular orders determine the entire joint
spectrum locally. The threshold is pointwise and the inverse neighbourhood
can depend on the orders. In any such neighbourhood **fewer than $D^2$
real smooth probes fail** on some pair with different total spectra,
even adaptively and even allowing smooth closed-surface probes of arbitrary
genera. Here smooth means $C^1$ in the parameters at each fixed query.

Consequently no uniform finite collection of calibrated closed replica
words at fixed arcs, even all words up to an a priori copy bound
independent of $D$, identifies the spectrum on this class. For the
ordinary scalar trace law with selectable square-lift words, unbounded
available orders are necessary and sufficient on the union of these
families. The lower bound is for ideal continuum data, excluding any
extra microscopic information in finite-size corrections.

**⟨1⟩1.** The family has $D^2$ real local parameters before discrete
identifications and satisfies the heat and regularity hypotheses.

**Proof.** The two matrix spaces have dimensions $D(D+1)/2$ and
$D(D-1)/2$. The quadratic form in (1) is strictly positive off the
origin, with a uniform lower bound by a positive multiple of
$\|p\|^2+\|w\|^2$ on compact parameter sets. Its first derivatives
are bounded by a constant times the same norm square there.
Gaussian summability yields [P2-J](jacobian.md) with $u=(G,B)$ and
$C_m=|\eta_{\rm D}(i)|^{2Dm}/|\eta_{\rm D}(im)|^{2D}$.
Also $|p^Tw|=|(p+Bw)^Tw|\le E_{p,w}$. Expanding the oscillator
product adds nonnegative integral left and right grades, gives a unique
vacuum, and preserves positive-time summability and integral spin.
The torus samples are real analytic in the parameters by locally
complexifying $G,B$ with the real part of the quadratic form still
uniformly positive. At each fixed higher genus the positive imaginary
part of the period matrix gives the same Gaussian bound on the arrays
of momenta and windings in (A.22)–(A.24). With the stipulated oscillator
factor, fixed closed amplitudes, their products and ratios with nonzero
denominators are smooth.

**⟨1⟩2.** A fixed finite list of labelled energies has independent
differentials on an open dense set.

**Proof.** Write $e_i$ for the standard basis vectors. Use
$$
 (e_i,0),\qquad (e_i+e_j,0)\ (i<j),\qquad (e_i,e_j)\ (i<j).
$$
At $(G,B)=(I,0)$, a perturbation $(A,C)$ with $A$ symmetric, $C$
skew, gives
$$
 dE_{p,w}[A,C]=(-p^T A p+w^T A w)/2+p^TCw .
$$
The first two groups recover every entry of $A$ by polarization. The
last supplies every independent entry of $C$. The Jacobian determinant
is a rational function with nonzero numerator polynomial. It cannot
vanish on an open set. This proves the claim without requiring that
the highly degenerate point $(I,0)$ itself have full **unlabelled** rank.

**⟨1⟩3.** The mean differentials of the unlabelled blocks have full
rank on an open dense set.

**Proof.** Restrict to any relatively compact open patch with compact
closure inside the parameter domain. The selected energies of ⟨1⟩2 are
bounded on the closure. By ⟨1⟩1 only finitely many labels can ever
coincide there with a selected energy. For each comparison, equality
either holds identically as rational functions, so the differentials
agree, or lies in a proper polynomial zero set. Avoid the finitely many
proper zero sets and the determinant zero set of ⟨1⟩2. Then each selected
energy belongs to a block whose **mean** has exactly the selected
differential. This gives an open dense subset of the patch. Taking the
union of such subsets gives the assertion.

**⟨1⟩4.** There is local recovery from $D^2$ high rectangles and
failure below that many real smooth readouts.

**Proof.** Apply P2-J to ⟨1⟩1–3. Within the inverse neighbourhood,
distinct marked parameters have different rectangular lists and hence
different total spectra by (1). Discrete changes of marking, or other
global coincidences, therefore cannot identify two of these nearby
points. The positive-dimensional fibre constructed in P2-J ⟨1⟩5 gives
a pair of distinct total spectra with any permitted shorter transcript.
The argument applies also when absolute calibration, higher-genus
values, or phase information are requested as some of the counted
smooth real numbers. Central charges can be given for free since they
are fixed throughout the patch.

**⟨1⟩5.** With a countable menu of everywhere real-analytic real
queries, even pointwise stopping before $D^2$ queries fails generically.

**Proof.** In a connected inverse neighbourhood fix a tuple of fewer
than $D^2$ queries. Its maximal-rank locus is open dense by real
analyticity of a nonzero maximal minor, or is the whole domain if
rank zero. Through each point there the constant rank theorem gives
a positive-dimensional local fibre. Intersect these open dense loci
over every such finite tuple. The intersection is dense by the Baire
theorem. At such a point any deterministic short transcript is shared
by a different spectrum, since all its successive choices are fixed
by the preceding answers. This statement includes the countable
replica menu for analytic amplitudes. Restrict quotients to menus
defined on the entire neighbourhood for this version.

**⟨1⟩6.** A fixed copy cap cannot work on the union over $D$.

**Proof.** With at most $n_*$ copies at a single fixed arc partition,
even before identifying equivalent permutations there are at most
$\sum_{n=1}^{n_*}(n!)^3$ complex words. For the calibrated closed data
in the inputs, choose $D$ with $D^2$ greater than twice this number.
Step ⟨1⟩4 gives a pair agreeing on all such words. If a separate fixed
finite number of smooth calibration values is included, add its real
count before choosing $D$. Conversely P2-C yields spectral recovery
for any unbounded available counts under its scalar measurement and
turn hypotheses.

**⟨1⟩QED.** The local sharp count follows from ⟨1⟩1–4, with the
generic strengthening in ⟨1⟩5. Step ⟨1⟩6 and P2-C separate bounded
from unbounded replica budgets in the stated observation model.

## Scope

Local coordinates require a parameter neighbourhood. They do not give
global injectivity of any fixed set of $D^2$ rectangles. The lower bound
does not exclude a finite protocol depending on a bounded class, on
prior information, or on an independently known Hamiltonian. For actual
lattice families, a smooth identification of the limiting observables
with these closed data would be needed. No count is asserted for an
entire function of cut positions or of lattice size supplied as one
query.
