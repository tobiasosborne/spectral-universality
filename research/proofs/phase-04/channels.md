# P4-CHANNEL · How much charged multiplication need be measured?

**Inputs.** Let $\mathfrak A$ be a recovered observable algebra on
an oriented patch. Fix one proper region $I$ and a specified unitary
fusion category $\mathcal C_0$ of transportable endomorphisms localized
inside $I$, with composition $\rho\sigma=\rho\circ\sigma$ and arrows
in $A(I)$. Work in this concrete strict tensor category, or carry the
chosen tensor identifications along. Fix representatives of every
simple, including $\mathbf1=\mathrm{id}$, conjugate solutions, and
orthonormal resolving isometries
$t\in\operatorname{Hom}(z,xy)$ for simple $x,y,z$, satisfying
$\sum_{z,t}tt^*=1_{xy}$. In formulas an object name also denotes
its endomorphism. The exchange convention is fixed. These data are
extra hypotheses on the type of observable theory, not consequences
of the sewing trace.

Consider a unital represented extension $\pi:\mathfrak A\to\mathfrak B$
with $\pi(A(I))\subset B(I)$ and $B(I)\cap\pi(A(I))'=\mathbb C1$,
and a normalized vector state $\omega_B$. With the orientation of
[P4-PR8](../../glossary.md#p4-pr8) §4 define
$$
 \mathcal F(x)=\{b\in B(I): b\pi(x(a))=\pi(a)b
                                  \text{ for all }a\in\mathfrak A\}.
                                                                    \tag{45}
$$
Assume these spaces finite-dimensional for all simples. For
identification of this algebra object no assertion that these fields
generate $B$ is needed.

**Additional experiments.** Supply spanning lists of the spaces (45)
with two-field Gram values $\omega_B(c b^*)$ and the identity field.
After Gram reduction write $b_{xi}$ for an orthonormal basis, taking
$b_{\mathbf1,1}=1$. Measure the **complex** numbers
$$
 D^{z,k,t}_{x,i;y,j}
      =\omega_B\big(b_{yj} b_{xi}\,\pi(t)\, b_{zk}^*\big),
       \qquad t:z\longrightarrow xy .                           \tag{46}
$$
Instead one may measure the same multilinear data in the spanning
lists, then perform the changes of coordinates. A finite list of
scalars suffices once the category and spanning property are known.
These are mixed charged measurements with the order and neutral
resolving arrow retained. Unmarked permutations do not specify them.

**Output.** These data determine the contravariant field functor, its
unit and product, equivalently a represented algebra object
$Q=\bigoplus_x\mathcal F(x)\otimes x$ in $\mathcal C_0$ with its
multiplication. Here a vector space multiplicity means the corresponding
finite direct sum. The answer is up to simultaneous unitary change
in each charged multiplicity space fixing the unit. Once the neutral
arrows have been fixed, a basis-free alternative is all complete
mixed contractions of these multiplication tensors and their conjugates
with their unit and Hilbert pairings. In particular a sufficient
measurement of the categorical marking need not identify a basis of
the entire enlarged Hilbert space.

**⟨1⟩1.** The product $cb^*$ for $b,c\in\mathcal F(x)$ is a scalar
multiple of identity. With that scalar as $\langle b,c\rangle$ this
is a positive definite inner product.

**Proof.** Taking adjoints in (45) gives
$b^*\pi(a)=\pi(x(a))b^*$. Hence $cb^*$ commutes with the whole
represented neutral algebra and belongs to $B(I)$. Apply local
irreducibility. Positivity and faithfulness on the diagonal follow
from $bb^*=\|b\|^2 1$ for such a scalar multiple. Thus the measured
Gram form loses only linear relations. The tensor-unit space is
one-dimensional by the same argument.

**⟨1⟩2.** For $T:x\to x'$ the pullback is
$b'\mapsto b'\pi(T)$, and for $b\in\mathcal F(x)$,
$c\in\mathcal F(y)$ the ordered product is $cb\in\mathcal F(xy)$.

**Proof.** Substitute the intertwining identity for $T$ in (45).
For the product use
$cb\pi(xy(a))=c\pi(y(a))b=\pi(a)cb$.
For $V:y\to y'$ naturality follows from
$c'\pi(V)b'\pi(T)=c'b'\pi(x'(V)T)$, where $x'(V)T$ is the
arrow tensor in the given order. Associativity and the unit follow
from multiplication in $B(I)$. Moreover, on simple source spaces
the product map is an isometry:
$(c'b')(cb)^*=\langle b,b'\rangle\langle c,c'\rangle 1$.
This last identity concerns the tensor product of the two indicated
field spaces, which need not exhaust $\mathcal F(xy)$.

**⟨1⟩3.** All functor and product entries follow from (46).

**Proof.** Given a resolution by isometries $t:z\to X$,
$d\mapsto(d\pi(t))_{z,t}$ identifies $\mathcal F(X)$ with
$\bigoplus_{z,t}\mathcal F(z)$. Its inverse sends $(d_t)$ to
$\sum_t d_t\pi(t^*)$, by the resolution relations. Thus the arrow
action is determined by the neutral matrices of arrows. In particular
$$
 b_{yj}b_{xi}
  =\sum_{z,t,k} D^{z,k,t}_{x,i;y,j}\ b_{zk}\pi(t^*) .            \tag{47}
$$
Indeed $b_{yj}b_{xi}\pi(t)\in\mathcal F(z)$ and its coefficient
against $b_{zk}$ is (46) by ⟨1⟩1. Naturality and finite direct-sum
resolutions now determine the product on arbitrary objects.

**⟨1⟩4.** Write $i_{x,i}:x\to Q$ for the inclusions in the indicated
direct sum. The multiplication $m:Q\otimes Q\to Q$ and unit are
exactly
$$
 m(i_{x,i}\otimes i_{y,j})t
      =\sum_k D^{z,k,t}_{x,i;y,j}i_{z,k},\qquad
                  u=i_{\mathbf1,1}.                            \tag{48}
$$

**Proof.** On simple objects $b_{xi}\mapsto i_{x,i}$ represents
$\mathcal F(x)$ as $\operatorname{Hom}(x,Q)$. Step ⟨1⟩3 extends
this naturally to all objects and gives (48). The indicated incoming
isometries jointly resolve the identity on $Q\otimes Q$, so the arrow
is unique. Its associativity and unit equations hold upon testing
on every resolved input by ⟨1⟩2–3. This constructs the algebra from
the measured multiplication. Knowing the multiplicity list alone
would construct only its object. No separability or commutativity
claim for arbitrary supplied fields follows without further tests.

**⟨1⟩5.** Only the listed unitary freedom remains. If the channels
cannot be individually calibrated, the basis-free data in the output
give the same answer.

**Proof.** The Gram form fixes each multiplicity space up to a unitary.
The ordered coefficient arrays are maps
$\mathcal F(x)\otimes\mathcal F(y)\to\mathcal F(z)$ indexed by $t$.
Apply [P4-ORBIT](orbit.md) with one colour per nonzero multiplicity,
including the unit vector as an additional one-port vertex. All
complete contractions determine exactly the orbit. A zero multiplicity
is known and contributes no tensor. The statement describes
identifiability for actual marked data. For arbitrary contraction
tables P4-ORBIT has its own positivity requirements, and the recovered
arrays must additionally satisfy the field and algebra conditions.

**⟨1⟩QED.** Steps ⟨1⟩1–4 construct the marked algebra and ⟨1⟩5 gives
the basis ambiguity. If comparing two different neutral theories,
first transport the neutral endomorphisms and arrows by the specified
oriented equivalence. A separate theorem is needed to conclude that
the measured channels exhaust an enlarged net or that this algebra
has the canonical multiplication of a chosen centre.
