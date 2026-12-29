# P6-QTEST · Which measured charged products admit a local extension?

**Inputs.** A completely rational chiral conformal net obtained on a
branch of [P6-MARK](marked.md), or independently supplied under the same
chiral net assumptions with its unitary DHR category $\mathcal B$.
Use a bounded interval $I$ in the line, simple endomorphisms localized
there, and orthonormal resolving isometries $t:z\to xy$. The specified
measurements have the types of [P4-CHANNEL](../phase-04/channels.md)
(45)–(48). We repeat them here to fix normalization. For each simple
$x$ specify a finite number $n_x$ of prospective orthonormal fields
$b_{xi}$, with $n_1=1$ and $b_{1,1}=1$. They should exhaust
$$
 \{b\in B(I): b\iota(x(a))=\iota(a)b\ \text{for all quasi-local }a\}.
$$
The inner product $\langle b,c\rangle1=c b^*$ is ordered as shown.
The given complex product coefficients $D^{z,k,t}_{x,i;y,j}$ should be
the scalars
$$
             b_{yj} b_{xi}\,\iota(t)\, b_{zk}^* .                 \tag{45a}
$$
This formulation starts **before** a realizing extension is known.

Use the chiral local extension correspondence of
[Bischoff–Kawahigashi–Longo, §6.1 and Proposition 6.4](https://arxiv.org/pdf/1410.8848#page=33),
the normalization and standard conjugate relations of
[BKLR, §§2.2, 3.1–3.2 and 5.2.1](https://arxiv.org/pdf/1407.4793#page=21),
[Gui, Theorems 2.12 and 5.7](https://binguimath.github.io/Files/2021_Extensions.pdf#page=16)
for conformal covariance of a finite local extension, and
[Longo, Lemma 22 and Theorem 24](https://arxiv.org/pdf/math/0102196)
for the index comparison and complete rationality. The input is chiral.
No general higher-dimensional extension theorem is used.

## Finite test

Set $\theta=\bigoplus_x n_x x$ with inclusions $i_{x,i}$, and
$d=\dim\theta=\sum_x n_x d_x$. Here $d_x$ is statistical dimension.
Put $u=i_{1,1}$ and define $m:\theta^2\to\theta$ by
$$
   m(i_{x,i}\otimes i_{y,j})t
       =\sum_k\sqrt{\frac{d_xd_y}{d_z}}\ D^{z,k,t}_{x,i;y,j}
                                                    i_{z,k}.     \tag{46a}
$$
Use the actual unitors, tensorators and associator when computing in
fusion bases. Check unitality with $u$, associativity, and
$$
 \begin{split}
   m c_{\theta,\theta}&=m,\qquad mm^*=d\,1_\theta,\\
   m^*m&=(m\otimes1)(1\otimes m^*)=(1\otimes m)(m^*\otimes1).
 \end{split}                                                     \tag{47a}
$$
The crossing is the chiral exchange convention in P6-MARK.
The square roots in (46a) enter when testing **adjoints**, even if
only the algebraic isomorphism class is needed later.

**Output.** The tests are necessary and sufficient for an irreducible
finite-index local chiral conformal extension of the input net with
the specified complete fields and products. They construct the
extension, whose interval index is $d$ and whose two-interval index
is $\mu_{\mathcal A}/d^2$. The field product without the square roots
in (46a) describes an isomorphic **algebra** with a generally different
Hilbert normalization. A change of orthonormal multiplicity bases is
allowed simultaneously on the measured fields and the inclusions.

**⟨1⟩1.** The tested equations are precisely the connected commutative
standard Q-system equations in unit-isometry normalization.

**Proof.** Write $\lambda=d^{1/4}$, $w=\lambda u$ and
$x_0=\lambda^{-1} m^*$. Then $w^*w=\sqrt d$ and
$x_0^*x_0=\sqrt d\,1_\theta$. The unit and associativity equations
dualize to the counit and coassociativity equations. The last line of
(47a) gives the Frobenius equations. This is the standard normalization
of BKLR (3.1.1)–(3.1.4) and Definition 3.8, with
$x_0 w=m^*u$ the standard self-conjugate solution. Commutativity
dualizes since the braiding is unitary. Connectedness is $n_1=1$.

**⟨1⟩2.** Such a Q-system constructs a local irreducible extension with
the claimed indices and chiral covariance. Conversely every extension
in scope determines such a system.

**Proof.** Apply the cited chiral correspondence in §6.1 for the DHR
category of a local Möbius covariant net, and the explicit realization
of BKLR §5.2.1. In its notation one adjoins a generator $v$ with
$v\iota(a)=\iota(\theta(a))v$, $v^2=\iota(x_0)v$ and
$v^*=\iota(w^*x_0^*)v$, transports this generator by charge
transporters and extends the vacuum by the conditional expectation.
The extension is local by commutativity and irreducible by connectedness.
For conformal covariance one can apply Gui Theorem 2.12 to this
finite-index extension to place it in his extension construction.
Since it is local Möbius, the twist and commutativity conditions of
his Theorem 5.7 hold there, and the conformal base yields a local
conformal extension. This step does not compare the two conventions
for braiding coefficients. The dual canonical endomorphism is $\theta$,
so the interval index is $\dim\theta$ by BKLR §2.2 and (3.2.1).
Longo Theorem 24 and Lemma 22 give complete rationality and the stated
index ratio. Conversely the same correspondence recovers the standard
Q-system of the given inclusion.

**⟨1⟩3.** For a simple $x$, every charged field has a unique form
$$
        b_s=\lambda v^*\iota(s),\qquad s\in\operatorname{Hom}(x,\theta).
        \tag{48a}
$$
Its inner product obeys $b_s b_t^*= d_x(t^*s)\,1$.

> **⟨2⟩1.** The correspondence is bijective and takes $u$ to the unit.
>
> **Proof.** Use a standard pair $w,v$ for the interval embedding
> $\iota$ and its conjugate $\bar\iota$, so
> $\theta=\bar\iota\iota$, $x_0=\bar\iota(v)$.
> The displayed fields have the required intertwining relation by
> the generator law. Conversely send $b$ to
> $s=\lambda^{-1}\bar\iota(b)w$. This intertwines $x$ and $\theta$
> on the interval and hence globally, by strong additivity (split
> any larger interval at the two endpoints and use localization on
> the complement). The two compositions reduce to identities by
> $v^*\iota(w)=1$, $x_0^*w=1$ and the intertwining laws. This also
> gives $b_u=1$.
>
> **⟨2⟩2.** The factor $d_x$ is forced by the scalar trace.
>
> **Proof.** $v^*\iota(s t^*)v$ commutes with the interval subnet,
> so is scalar by irreducibility. Apply $w^*\bar\iota(-)w$, multiplying
> this scalar by $\sqrt d$. The result is
> $w^* x_0^* \theta(s t^*)x_0 w=\operatorname{Tr}_\theta(s t^*)$
> since $x_0w$ is standard. This is $d_x(t^*s)$. The prefactors
> in (48a) give precisely $\lambda^2=\sqrt d$.
>
> **⟨2⟩QED.** The two assertions follow from ⟨2⟩1–2. In particular
> the orthonormal fields are $b_{i_{x,i}}/\sqrt{d_x}$.

**⟨1⟩4.** For $s:x\to\theta$ and $r:y\to\theta$, one has
$b_r b_s=b_{m(s\otimes r)}$ using (48a) on the composite source.

**Proof.** Move $\iota(r)$ past $v^*$ using the adjoint intertwining
law and use $(v^*)^2=v^*\iota(x_0^*)$. The result is
$\lambda^2 v^*\iota(x_0^*\theta(r)s)$.
Here $\theta(r)s=s\otimes r$ and $\lambda x_0^*=m$.
Precomposing by a resolving $t$ corresponds to right multiplication by
$\iota(t)$ in (48a). By ⟨1⟩3 the coefficient of an orthonormal
$z$ field in the product of orthonormal $x,y$ fields is the coefficient
of $m$ multiplied by $\sqrt{d_z/(d_xd_y)}$. This is (46a).

**⟨1⟩5.** Omitting those factors preserves the algebraic marking but
can change the star equations.

**Proof.** Put $S=\sum_{x,i}\sqrt{d_x}\,i_{x,i}i_{x,i}^*$ and let
$\widehat m$ be the multiplication using only $D$ in (46a).
Then $S u=u$ and $m=S^{-1}\widehat m(S\otimes S)$.
Thus $S$ is an algebra isomorphism. If a noninvertible simple occurs,
the component of $m^*u$ in the summands $x\otimes\bar x$ is nonzero
for such an $x$ by the conjugate equations. On these components
$\widehat m^*u$ has the additional factor $1/d_x<1$, and on every
other component the factor is at most one. Hence
$\|\widehat m^*u\|^2<\|m^*u\|^2=d$ in this case.
The uncorrected product would fail a necessary equation in (47a)
even on a physical extension.

**⟨1⟩QED.** Steps ⟨1⟩1–2 construct the inclusion and classify its
scope. Steps ⟨1⟩3–4 show the exact measured entries in both directions.
Step ⟨1⟩5 explains the distinction from the algebraic reconstruction
in P4-CHANNEL. No assumption of the existence of the measured fields
was used in the sufficiency test.
