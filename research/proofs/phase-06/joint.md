# P6-JOINTGAP · Can all central punctures stay uniformly gapped?

**Inputs.** Any **nontrivial** unitary fusion category $\mathcal C$.
Use [P6-SECT](sectors.md) with one fixed generating site containing
the unit and a fixed range-$k$ word interaction $h=h^*$ on an unbounded
size schedule. Assume a simple joint lowest line in the unit puncture
at every size in this schedule, and write $\gamma_n$ for its gap to
the rest of the full direct sum. All energies in this proof are in
**unscaled** bond units. No heat hypothesis, smooth limiting theory,
reflection, or assumption of charged survival.

For the stronger quantitative assertion assume also that the neutral
height vectors (17) satisfy the **state** hypotheses of
[P6-GAP](gap.md) on five consecutive blocks $A,B,U,V,W$, with
$\liminf\operatorname{dist}(A,U)/n\ge a>0$ in site units. Import
[P6-NORMAL](normal.md) on their four-block grouping, including its
[P6-ALIGN](align.md) hypothesis. Use [P6-GAPPED](pair-model.md)
for the special site and [P6-SPIN](spin.md) for the legal-to-spin
comparison. The state hypotheses are optional for the first output.

**Output.** The joint gap necessarily tends to zero. Under the extra
state hypotheses,
$$
  \limsup_n n\gamma_n
     \ \le\ \frac{4v}{a}\log\frac{2}{p(1-p)},\qquad
       p=\frac1{\mathcal D},                                    \tag{35a}
$$
where $v=2(R+1)e^R J$, $R=\max(k-1,1)$, $J=k\|h\|+1$ in the
chosen units. In particular if the regular closed height reading alone
has a uniform positive unscaled gap, there is a **nonunit** central
puncture at energy at most $O(1/n)$ above the unit ground at every
sufficiently large size. The label need not be the same at different
sizes. These bounds supply no positive lower bound at scale $1/n$.

**⟨1⟩1.** In the special fiber site of P6-GAPPED put
$B=F(Y_*)$, $\delta=F(\Delta)$, $e=F(u)$ as a unit vector, and let
$\tau:B\to\mathbb C$ be its defining functional. Then
$$
 \delta\delta^*=(1\otimes\delta^*)(\delta\otimes1)
               =(\delta^*\otimes1)(1\otimes\delta),\quad
 (\varepsilon\otimes1)\delta=(1\otimes\varepsilon)\delta=1,
 \qquad \varepsilon=\sqrt{\mathcal D}\, e^* .                    \tag{36a}
$$

**Proof.** These identities hold before applying $F$. For the first
use the faithful path representation of P6-GAPPED ⟨1⟩3. On two
edges $\Delta\Delta^*$ projects their common join onto (29).
Splitting the first edge inserts that same vector before the old
join. Collapsing the second and third edges then contracts the old
join against (29), giving exactly the same projection. Interchanging
the roles gives the other formula. Faithfulness follows from the
unit row on every word. For the counit, $m(u\otimes1)=m(1\otimes u)=1$
since applying $\tau F(-)$ gives $\tau$, using $\tau(e)=1$ and the
injectivity in P6-GAPPED ⟨1⟩3. Take adjoints and use the normalization
of $\Delta$.

**⟨1⟩2.** Set $r=\tau^*/\sqrt{\mathcal D}$, reading a functional
adjoint as its value on one. Then $r$ is a unit vector and
$$
      \delta r=r\otimes r,\qquad
      \delta(r^\perp)\subset r^\perp\otimes r^\perp .
$$

**Proof.** Each of the $d_i$ copies in $\tau$ has squared functional
norm $d_i$, giving $\|\tau\|^2=\mathcal D$. The first identity follows
by taking the adjoint of $\tau F(m)=\tau\otimes\tau$. For $z\perp r$
write $w=\delta^*(r\otimes z)$. Then (36a) gives
$\delta w=r\otimes w$. Applying the counit on the second factor
shows $w=\varepsilon(w) r$. Yet $\langle r,w\rangle=0$ by the first
identity. Hence $w=0$. The other mixed combination vanishes by the
opposite identity in (36a). This proves the claimed support property.

**⟨1⟩3.** In the spin limit (34) the projections onto $r$ at words
one and three have covariance $p(1-p)>0$.

**Proof.** The special factor is $(\delta\otimes\delta)\delta e$.
Since $\langle r,e\rangle=1/\sqrt{\mathcal D}$, it has the orthogonal
decomposition
$$
       \sqrt{p}\,r^{\otimes4}+\xi,\qquad
       \xi\in(r^\perp)^{\otimes4},\quad \|\xi\|^2=1-p
$$
by ⟨1⟩2 and isometry. The projections act as identity on the ancillary
pairs. The two individual probabilities and the joint probability
are all $p$. Nontriviality gives $\mathcal D>1$.

**⟨1⟩4.** Under the state hypotheses every subsequence has a further
subsequence with an ordinary spin reading and contractions on $A,U$
whose covariance tends to $p(1-p)$.

**Proof.** Apply P6-ALIGN and P6-NORMAL to the four arcs $A,B,U,VW$.
They choose one $F$ for the further subsequence. Pull the projections
of ⟨1⟩3 back through the independent arc embeddings of (34), extending
their action by zero on unused spaces. The two resulting spin effects
are supported in separate physical blocks and their product pulls
back correctly. Norm convergence passes all three expectations.
Use P6-SECT to identify $F(f_n)$ as the actual ground vector of the
fixed spin interaction in this reading, with gap at least $\gamma_n$.

**⟨1⟩5.** Equation (35a) holds under the extra state hypotheses.

**Proof.** The map $F$ is contractive on endomorphisms, so the
interaction bound $J$ and hence $v$ work for every reading. At
$d=\operatorname{dist}(A,U)>0$ put $z_n=\gamma_n d/(4v)$. Before
taking the limit, P6-GAP ⟨1⟩2, nested ⟨2⟩1–2, bounds the absolute
covariance above by
$$
      \frac{4}{\pi(1-e^{-1})}e^{-d/2}
          +\left(1+\frac1{\pi z_n}\right)e^{-z_n}.               \tag{37a}
$$
The proof there works separately at each size with this positive
gap lower bound. If $z_n\ge \log(2/(p(1-p)))$ on any subsequence,
then $z_n>1$ there and the second term is at most
$(1+1/\pi)p(1-p)/2$, strictly below $p(1-p)$. The first term tends
to zero. This contradicts ⟨1⟩4 on a further subsequence. Divide by
$d/n$ to obtain (35a).

**⟨1⟩6.** A uniform unscaled gap on the full regular height reading
supplies the extra state hypotheses and forces the low excitation
outside the unit sector.

**Proof.** The height ground is unique and neutral by P6-SECT.
Use P6-SPIN with the fixed word action and P6-GAP on five blocks of
asymptotic fractions $1/5$. They supply (9), the entropy bound, and
$a=1/5$. By ⟨1⟩5 the joint gap tends to zero at least as fast as
$O(1/n)$. Every unit-puncture energy occurs in the height reading by
P6-SECT, so no excitation in that sector can attain this small gap
at all sufficiently large sizes.

**⟨1⟩QED.** If $\gamma_n$ did not tend to zero, pass to an unbounded
subsequence bounded below. P6-SECT passes that same lower bound to the
height reading, contradicting ⟨1⟩6. The quantitative assertions are
⟨1⟩5–6.

## Boundary of the result

This rules out a uniformly gapped **joint** ground for even a category
admitting a fiber functor. The gapped construction P6-GAPPED is a
different target because the regular heights can omit central labels.
The proof of (35a) uses the five-block compactness hypothesis. There
is no bound here on every individual puncture and no exclusion of
exponentially small splittings. In the normalization of the pinned
[PR1, §§1–2](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/reconstruction/principle.md#L13-L71),
the desired lower gap is on $n(S_n-e_n)$, compatible with the
obstruction. Neither a uniform bound on that rescaled heat nor the
other local and wave tests is an input to the first assertion.
