# P6-MARK · Which scalar marks realize exactly the center of a given fusion category?

**Inputs.** An arbitrary unitary fusion category $\mathcal C$ and its
unitary Drinfeld center $\mathcal B=Z(\mathcal C)$, presented by
its simple labels $p,q,r,\ldots$, Hilbert bases of arrows
$r\to p q$, unit and associator matrices, and braiding matrices.
Use [Müger, Theorems 1.2 and 6.4](https://arxiv.org/pdf/math/0111205#page=2):
the center is nondegenerate and $\dim\mathcal B=\mathcal D^2$
in the convention of [P6-paths](../../glossary.md#p6-paths).

Use the scalar tests of [P6-CHIRAL](chiral.md) with strong additivity
and [P6-INDEX](index.md) with $D_*=\mathcal D$, on a common branch
of [P6-SCALAR](scalar.md). No operators implementing charge actions
are given. Prescribed scalar observations on the entries or finite
products can be added. If no vacuum grading is prescribed one may
quantify over the grade list of P6-CHIRAL. No heat hypothesis is
needed for the sector test itself.

Delete one circle point, using a countable dense set of endpoints
on the resulting oriented line, including endpoints of a fixed
bounded reference interval $I_0$. Below “rational” refers to that
dense set. Use the DHR convention of
[Bischoff et al., §§5.1.2–5.1.3, (5.1.1)](https://arxiv.org/pdf/1407.4793#page=76):
move the **first** charge to the right for the positive braiding.
For line and circle sectors use
[Kawahigashi–Longo–Müger, Definition 8, Theorem 33, Corollaries 39–40 and Proposition 50](https://arxiv.org/pdf/math/9903104v2#page=38).
In particular use locally normal, transportable, localized endomorphisms
of the line net. This is the chiral center target in the pinned
[UR0 statement](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/realisation/conjecture.md#L5-L17).

## Additional tests on numbers

Write $A_0$ for the norm closure of the union of the bounded interval
algebras, in the vacuum coordinates. Use only scalar unknowns indexed
by the same countably many coordinates as P6-CHIRAL. Products, interval
membership and commutation below are the tests of P6-SCALAR.

1. For each label $p$ and each bounded rational open interval $J$ seek
   a unitary array $u_{p,J}$, with $u_{p,I_0}=1$, $u_{1,J}=1$. Require
   $u_{p,J}$ to lie in the algebra of every bounded rational interval
   containing both $I_0$ and $J$. For each bounded rational $I$ and
   any $J,K$ disjoint from $I$, require
   $$
       u_{p,J}^* a u_{p,J}=u_{p,K}^* a u_{p,K},
                        \qquad a\in\mathcal A(I).                \tag{41}
   $$
   Denote either side by $\rho_p(a)$. For testing products involving
   $\rho_p$ on an interval element, just use any disjoint $J$. Enlarge
   the containing interval by $I_0$ when iterating.
2. Seek isometries $t^{pq}_{r\alpha}\in\mathcal A(I_0)$, one per
   indicated basis arrow of $\mathcal B$, with
   $$
   (t^{pq}_{r\alpha})^* t^{pq}_{s\beta}
         =\delta_{rs}\delta_{\alpha\beta}1,\quad
   \sum_{r,\alpha}t^{pq}_{r\alpha}(t^{pq}_{r\alpha})^*=1,\quad
   t^{pq}_{r\alpha}\rho_r(a)=\rho_p\rho_q(a)t^{pq}_{r\alpha}.     \tag{42}
   $$
   Check the latter on all rational interval generators. Normalize
   the two unit fusions by identity in unit bases. Require the arrays
   $$
      t^{pq}_{b\alpha} t^{b l}_{m\beta}
         \quad\text{and}\quad
      \rho_p(t^{q l}_{d\gamma})t^{p d}_{m\delta}                 \tag{43}
   $$
   to have exactly the prescribed change-of-basis matrix for the
   arrows $m\to(p q)l$ and $m\to p(q l)$ in $\mathcal B$, transporting
   the former by its associator. Take all indices.
3. At one rational $J$ strictly to the right of $I_0$, require
   $$
     \rho_q(u_{p,J}^*)u_{p,J}\ t^{pq}_{r\alpha}
        =\sum_\beta t^{qp}_{r\beta}
                      [c_{p,q}]^{r}_{\beta\alpha}.                \tag{44}
   $$
   The constants are those of the given positive exchange on the
   same bases. Do not square the moduli of these entries.

**Output.** The joint branch exists if and only if there is a completely
rational chiral conformal net with the chosen grading and a unitary
braided identification of its finite DHR category with $Z(\mathcal C)$,
respecting any imposed observations and the exchange convention.
All the irreducible sectors constructed have positive-energy Möbius
covariance. There is no separate irreducibility test or assumption
of absence of hidden charges. With a profile of all discrete witnesses
this is a criterion by finite scalar tests. With no profile it is an
existence criterion by an infinite branch. It does **not** prove that
every category passes.

**⟨1⟩1.** The arrays of test 1 construct transportable localized
endomorphisms.

**Proof.** Equation (41) defines a compatible normal unital star
homomorphism on each rational interval. For nested intervals use a
common $J$ outside the larger one. The image is in a bounded interval
algebra by the membership of the transporter. The maps are contractive,
so extend to $A_0$. They are normal on every bounded interval by
restriction from a larger rational one. For an interval disjoint from
$I_0$ use $J=I_0$ to obtain the identity, first on rational intervals
and then by inner continuity. Consequently $\rho_p$ is localized
in $I_0$. Likewise $\operatorname{Ad}u_{p,J}\circ\rho_p$ is localized
in $J$, so arbitrary smaller rational localizations give transportability.
For $I\supset I_0$ the image of $\mathcal A(I)$ commutes with the
complementary line algebra by locality and localization. Line Haag
duality puts it in $\mathcal A(I)$ itself. This justifies iteration
in the tests, independently of any recursive choice of exterior interval.

**⟨1⟩2.** Tests 2–3 give a braided unitary tensor functor on the
specified fusion category, initially without assuming fullness.

**Proof.** Equations (42) are the isometric direct sum decompositions
of the composite endomorphisms. Intertwining holds on the local
algebras by normality and then on $A_0$ by norm continuity.
Send simples to $\rho_p$, extend by finite sums and let matrices on
multiplicity spaces act by their entries. One may use the additive
completion of the DHR category. The tensor comparisons on the simple
summands are the columns $t^{pq}_{r\alpha}$. Equation (43) gives
exactly their associativity diagram on all triples, and (42) the unit
and unitarity laws. This defines a star tensor functor. In particular
the conjugate equations of the source hold on its images, giving finite
statistical dimensions. By the DHR exchange formula with the second
transporter equal to identity, the left multiplier in (44) is the
braiding. Thus the functor is braided. Denote it temporarily by $F$.

**⟨1⟩3.** Nondegeneracy forces full faithfulness.

> **⟨2⟩1.** If $p$ is simple and $0\ne s:1\to F(p)$, then $p$
> braids trivially in both directions together with every $q$.
>
> **Proof.** Write $B_{pq}=c_{q,p}c_{p,q}$ in the source and suppress
> tensorators. By naturality of the **target** braiding for the possibly
> new arrow $s$, $F(B_{pq})(s\otimes1)=s\otimes1$ on $F(q)$.
> Close the $q$ leg using the **images** of its standard cups and
> caps. The right side closes to $d_q s$ and the left to
> $\lambda_{pq}s$, where the partial trace of $B_{pq}$ is
> $\lambda_{pq}1_p$ by simplicity in the source. Hence
> $\lambda_{pq}=d_q$. Thus $\operatorname{Tr} B_{pq}=d_p d_q$.
> Since $B_{pq}$ is unitary, the positive spherical trace of
> $(B_{pq}-1)^*(B_{pq}-1)$ is zero. Its faithfulness gives
> $B_{pq}=1$. The argument uses no prior standardness of the
> transported solutions in the target.
>
> **⟨2⟩2.** The unit arrow spaces have no extra dimensions.
>
> **Proof.** By Müger's nondegeneracy theorem only the tensor unit
> can be a transparent simple. For it the target endomorphism space
> is scalar by irreducibility of the vacuum representation. Apply
> ⟨2⟩1 and extend to finite sums.
>
> **⟨2⟩QED.** The conjugate equations identify arrows $X\to Y$ with
> arrows from the unit into $\bar X Y$ in both categories, compatibly
> with $F$. Step ⟨2⟩2 therefore proves bijectivity on every arrow
> space. This includes irreducibility and inequivalence of the listed
> simple images.

**⟨1⟩4.** There is no unseen irreducible sector.

**Proof.** The positive statistical dimensions of the simple images
are their $d_p$. Indeed (42) gives the same fusion rules. The two
positive dimension vectors are right eigenvectors of the strictly
positive sum of all fusion matrices (strict positivity by reciprocity).
They therefore agree after normalization at the unit. Their squared sum is
$\dim Z(\mathcal C)=\mathcal D^2$. P6-INDEX bounds the total squared
sum by exactly this number and excludes additional infinite-dimensional
irreducibles. Use the cited Proposition 50 for line-to-circle
localizable representations and Corollary 40 for positive-energy
Möbius covariance. This proves essential surjectivity on the finite
sector category.

**⟨1⟩5.** Conversely every such realization gives the tested scalars.

**Proof.** Use P6-CHIRAL to choose a countable generating list, keeping
any prescribed labels. The index is $\mathcal D^2$ by the stated
dimension theorem for the center and the KLM index sum, so P6-INDEX
supplies (40a). Choose simple representatives localized in $I_0$
and a transporter to each rational interval, trivial for the unit.
Each transporter lies in every larger interval containing both
localizations by Haag duality. Outside its target interval the
transported endomorphism is the identity, giving (41).
The tensor equivalence gives the isometric decompositions (42)
with (43) and (44). Their arrows are in $\mathcal A(I_0)$ by duality.
The unitors can be identified with the identity maps by choosing
the tensor unit representative compatibly.

**⟨1⟩QED.** Steps ⟨1⟩1–4 construct and exhaust the sectors and ⟨1⟩5
proves necessity. P6-SCALAR applies because the transporter formula
uses finite products on each bounded support, all algebra memberships
and interval generator lists are countable, and all unknown arrays
apart from the specified index witnesses are contractions. The
spherical dimensions and center data are intrinsic finite category inputs.
No completeness theorem for a proposed microscopic limit has been used.

## What is marked

The sign in (44), the localizations and the relative phases of the
intertwiner bases are retained together. Reversing the exchange
direction requires changing the given braiding. This realizes the
center. Selecting its algebra that represents the **oriented**
inclusion is a further operation. Nor does this equate any chiral
vacuum character, or a neutral word vacuum, with a scalar modular
invariant on a full cylinder.
