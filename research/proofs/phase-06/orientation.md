# P6-ORIENT · Can the input category itself prescribe the oriented extension mark?

**Inputs.** An arbitrary unitary fusion category $\mathcal C$.
Use its unitary center $\mathcal B=Z(\mathcal C)$, the forgetful
central tensor functor $F_0:\mathcal B\to\mathcal C$ and positive
spherical traces. Use [P6-MARK](marked.md) and [P6-QTEST](qtest.md).
For the algebraic orientation and the center of the module category use
[Davydov–Müger–Nikshych–Ostrik, Lemma 3.5, (16), Corollary 4.1 and Proposition 4.4](https://arxiv.org/pdf/1009.2117#page=16),
abbreviated DMNO. Use [Reutter, Theorem 5](https://arxiv.org/pdf/1906.09710#page=2)
for unitarization of a braided equivalence between unitary braided
fusion categories. The finite-index comparison is as in P6-QTEST.

Consider the following forms of existence, in the nontrivial separable
chiral net convention of [P6-CHIRAL](chiral.md). A trivial input
category is allowed. No trace-class hypothesis is imposed unless
separately added.

1. There is a completely rational chiral conformal net $\mathcal A$
   with a unitary braided identification
   $\operatorname{DHR}_{\rm fin}(\mathcal A)\simeq Z(\mathcal C)$.
2. There is an **ordered** irreducible finite-index local chiral
   conformal inclusion $\mathcal A\subset\mathcal B_{\rm ext}$ with
   $\mathcal B_{\rm ext}$ completely rational and holomorphic
   ($\mu_{\mathcal B_{\rm ext}}=1$), in which the right modules of
   the inclusion's algebra in $\operatorname{DHR}_{\rm fin}(\mathcal A)$
   recover $\mathcal C$ up to monoidal equivalence. Use the minus
   product, with left action on a right module $M$ given by
   $r_M c_{M,Q}^{-1}$.

**Output.** The two assertions are equivalent. Each is equivalent to
the unprescribed-grading branch of P6-MARK. In the first-to-second
direction the input category determines a specific additional
multiplication to test under its **chosen** center identification.
The interval index is $\mathcal D$. The vacuum of the extension,
restricted to the smaller net, contains simple $x$ with multiplicity
$\dim\operatorname{Hom}_{\mathcal C}(F_0x,1)$. Equation (50a) below gives
its physically normalized charged products. This gives a conditional
construction, not a proof of feasibility of the center test. The two
targets refine the pinned [UR0 and action statements](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/realisation/conjecture.md#L7-L15).

**⟨1⟩1.** There is a right adjoint $I$ to $F_0$ with unitary
trace-pairing identifications
$$
 \operatorname{Hom}_{\mathcal B}(T,I(Y))\longrightarrow
 \operatorname{Hom}_{\mathcal C}(F_0T,Y),\qquad f\mapsto e_Y F_0(f).
$$

**Proof.** In $I(Y)$ put the multiplicity space of a simple $x$ equal
to $\operatorname{Hom}_{\mathcal C}(F_0x,Y)$ with inner product
$d_x^{-1}\operatorname{Tr}_{F_0x}(f^*g)$. Use postcomposition on
multiplicities, so $I$ is a star functor. The counit $e_Y$ evaluates
the corresponding morphism on each copy. Resolving $T$ into simples
proves the bijection and the isometry for the **unnormalized** traces
on the displayed Hom spaces. Forgetting a central object preserves
standard duality and trace: the underlying positive dimension is the
unique positive dimension character by fusion and normalization at
the unit. The images of standard solutions therefore still have the
minimal conjugate norms, and direct sums give the trace statement.

**⟨1⟩2.** For $X\in\mathcal B$ the projection formula
$\phi_{X,Y}:X I(Y)\to I(F_0X\,Y)$, adjoint to $1_{F_0X}\otimes e_Y$,
is unitary. It is natural and compatible with products in $X$.

**Proof.** On $\operatorname{Hom}(T,X I(Y))$ bend the first output
to get $\operatorname{Hom}(\bar X T,I(Y))$, apply ⟨1⟩1 and bend
back to $\operatorname{Hom}(F_0T,F_0X\,Y)$. Bending preserves the
unnormalized trace norms by the partial trace rule. The composite
is exactly $f\mapsto(1\otimes e_Y)F_0(f)$ by cancellation of the
cups. Thus composition with $\phi_{X,Y}$ is unitary on every test
space, hence the arrow is unitary. Both naturality and
$\phi_{XX',Y}=\phi_{X,F_0X'Y}(1_X\otimes\phi_{X',Y})$
follow by applying the adjunction.

**⟨1⟩3.** Put $Q=I(1)$ and $e=e_1$. Define $u:1\to Q$ and
$m:QQ\to Q$ by
$$
                 e F_0(u)=1,\qquad e F_0(m)=e\otimes e .         \tag{49a}
$$
This is a connected, braided commutative special dagger Frobenius
algebra with $u^*u=1$ and $mm^*=(\dim Q)1_Q$.

> **⟨2⟩1.** Unit, associativity and connectedness follow by adjunction.
> Commutativity uses the actual half-braiding.
>
> **Proof.** Apply $e F_0(-)$ to either side of each product law.
> Unit and associativity reduce to tensoring the indicated number of
> copies of $e$. The space $\operatorname{Hom}(1,Q)$ identifies with
> $\operatorname{Hom}(1,1)$ isometrically, giving the unit assertions.
> Naturality of the half-braiding of $Q$ in its **second** argument
> at the ordinary arrow $e:F_0Q\to1$ gives
> $(e\otimes e)F_0(c_{Q,Q})=e\otimes e$.
>
> **⟨2⟩2.** $m=I(e)\phi_{Q,1}$ and $ee^*=(\dim Q)1$.
>
> **Proof.** The first equality follows from (49a) and counit
> naturality. The second follows by ⟨1⟩1 on $1_Q$ and trace cyclicity.
> Hence $mm^*=(\dim Q)1_Q$ by ⟨1⟩2.
>
> **⟨2⟩3.** $m^*m=(1\otimes m)(m^*\otimes1)$.
>
> **Proof.** Conjugate both sides by $\phi_{Q,1}$. On the left this
> gives $I(e^*e)$. On the right, use ⟨1⟩2 to insert
> $\phi_{QQ,1}^*\phi_{QQ,1}$ between the two factors. The image is
> $I((1_{F_0 Q}\otimes e)F_0(m^*))$. Now
> $1\otimes e=e_{F_0Q} F_0(\phi_{Q,1})$ and
> $m^*=\phi_{Q,1}^* I(e^*)$. By counit naturality the inside is
> $e^*e$, as required. Take adjoints for the other Frobenius equality.
>
> **⟨2⟩QED.** The three steps establish all the normalized equations
> of P6-QTEST, independently of any presumed physical inclusion.

**⟨1⟩4.** The pair $(\mathcal B,Q)$ has $\dim Q=\mathcal D$ and
$\mathcal B_Q^-\simeq\mathcal C$ with its original tensor order.

**Proof.** Equations (49a) give precisely the right-adjoint algebra
of the central forgetful functor. Apply DMNO Proposition 4.4 with its
right-module convention (16), including the dimension of $I(1)$
there. Positive spherical dimensions coincide with Frobenius–Perron
dimensions in unitary fusion categories. The product uses the inverse
crossing of the next module with $Q$. For the explicit order on free
modules, applying $F_0$ to that inverse crossing and evaluating $e$
on the moved $Q$ gives $e\otimes1$ by half-braiding naturality.
Changing that crossing without changing the order would discard the
specified orientation.

**⟨1⟩5.** Under assertion 1 the inclusion of assertion 2 exists with
specified complex coefficients.

**Proof.** Transport $Q$ through the given braided identification.
For each simple $x$ take coisometries
$b_{xi}^0:F_0x\to1$ with $b_{xi}^0(b_{xj}^0)^*=\delta_{ij}1$,
spanning that Hom space. In ⟨1⟩1 the isometric inclusions of $x$ into
$Q$ correspond to $\sqrt{d_x}\,b_{xi}^0$, by the normalized inner
product there. The coefficients in the physical normalization (45a)
are therefore
$$
   D^{z,k,t}_{x,i;y,j}
      =(b_{xi}^0\otimes b_{yj}^0)\, F_0(t)\,(b_{zk}^0)^* .        \tag{50a}
$$
Indeed the multiplication on inclusions has the multiplier
$\sqrt{d_xd_y/d_z}$ by (49a), which P6-QTEST removes. The extension
is local, has interval index $\dim Q=\mathcal D$ and two-interval
index $\mathcal D^2/\mathcal D^2=1$ by P6-MARK and P6-QTEST.
Its vacuum restricts to the dual canonical object $Q$ by BKLR
§5.2.1, giving exactly these multiplicities. Apply ⟨1⟩4.

**⟨1⟩6.** Assertion 2 implies assertion 1.

**Proof.** Longo Theorem 24 and Lemma 22 give complete rationality
of the smaller net and its two-interval index equal to the square
of the interval index. The extension's dual canonical object $Q'$
is a connected commutative Q-system of dimension the interval index.
It is separable since $m^*/\dim Q'$ splits its multiplication as a
bimodule map in the normalization of (47a). By the KLM index sum
it is Lagrangian in the smaller category, meaning that its dimension
squared is the global dimension there. Apply DMNO Corollary 4.1
and Proposition 4.4 to obtain the braided identification with the
center of its right modules. Assertion 2 identifies those modules
monoidally with $\mathcal C$. A tensor equivalence transports half-
braidings by its tensorators and a quasi-inverse. The resulting braided
equivalence between the two unitary braided categories can be made
unitary by Reutter Theorem 5.

**⟨1⟩QED.** Steps ⟨1⟩1–5 construct assertion 2 from assertion 1.
Step ⟨1⟩6 gives the converse, and P6-MARK gives the branch criterion.
The designated inclusion depends on the braided identification or
on the multiplication mark, not on the vacuum trace alone. No lattice
interaction has been constructed by this chiral implication.
