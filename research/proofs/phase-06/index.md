# P6-INDEX · Can a scalar test put a ceiling on all unseen charges?

**Inputs.** Take [P6-CHIRAL](chiral.md) with its strong additivity test.
Let $D_*>0$ be a fixed finite number. Take four nonempty consecutive
open arcs $I_1,I_2,I_3,I_4$ of rational endpoints in cyclic order,
omitting only their endpoints from the circle. Put
$$
 N=\mathcal A(I_1)\vee\mathcal A(I_3),\qquad
 M=(\mathcal A(I_2)\vee\mathcal A(I_4))'.
$$
Use [P6-SCALAR](scalar.md) and
[Bischoff–Kawahigashi–Longo–Rehren, §2.2, (2.2.1)–(2.2.2)](https://arxiv.org/pdf/1407.4793#page=9)
for conjugate homomorphisms of infinite factors and minimal index.
Use [Kawahigashi–Longo–Müger, Definition 8, Theorem 33 and Corollary 39](https://arxiv.org/pdf/math/9903104v2#page=24)
with the line obtained by removing a point inside $I_4$. Its localized
endomorphisms are understood to be transportable.

**Test.** On the grade coordinates $\mathcal H$ seek a scalar matrix
$V:\mathcal H\to\mathcal H\otimes\ell^2$ and two arrays $w,v$ of norm
at most $\sqrt{D_*}$. For the tests denote by $\beta(b)$ the product
$V^*(b\otimes1)V$. Require
$$
 \begin{split}
   V^*V&=1,\quad [VV^*,b\otimes1]=0,\quad\beta(b)\in N
                      &&(b\in M),\\
   w&\in N,\quad v\in M,\quad
   w a=\beta(a)w,\quad v b=\beta(b)v
                      &&(a\in N,\ b\in M),\\
   v^* w&=1,\qquad w^*\beta(v)=1 .
 \end{split}                                                     \tag{40a}
$$
Inclusions of $N$ into $M$ are implicit in the products. These are
new unknown scalar coordinates, not data to be furnished by a net.

**Output.** Together with the chiral tests, (40a) admits a branch
exactly for a completely rational realization with two-interval index
$\mu_{\mathcal A}\le D_*^2$. The total squared statistical dimensions
of all inequivalent simple localized sectors then sum to at most
$D_*^2$, and on separable spaces there are no other irreducible sectors.

**⟨1⟩1.** The inclusion is an irreducible inclusion of infinite factors.
It suffices to test its index on these four arcs.

**Proof.** By P6-CHIRAL the interval algebras are type III factors and
separated pairs are split, giving spatial tensor products for the
two joins of disjoint arcs. The commutant defining $M$ is also a
factor and properly infinite, since it contains the unital infinite
factor $N$ by locality. A relative commutant element commutes with
each of the four arcs, hence with the global algebra by repeated strong
additivity. The latter is irreducible. A smooth orientation-preserving
circle diffeomorphism maps any cyclic quadruple of distinct boundary
points to any other. For instance integrate a smooth positive derivative
of sufficiently small constant background plus bumps on the four arcs
to match their four target lengths. Covariance therefore identifies
all such inclusions. Deleting a point in one gap gives the line
definition of the same complementary algebra by strong additivity
and inner continuity. Interval duality on that line follows likewise
from the circle duality. The line net is irreducible by strong additivity
at the deleted point. Modular PCT is automatic for a conformal net,
as specified before Corollary 10 of Kawahigashi–Longo–Müger.

**⟨1⟩2.** Any normal unital representation $\beta$ of the concrete
$M$ on $\mathcal H$ can be written as in (40a) with a reducing isometry.

**Proof.** Decompose the representation into countably many orthogonal
cyclic summands by separability. A cyclic vector defines a normal
positive functional $\phi$ on $M$. By ultraweak continuity it extends
to an ultraweak continuous linear functional on $B(\mathcal H)$:
the subspace topology is given by the restrictions of trace-class
pairings, and a continuous linear functional factors through finitely
many of them. Take the Hermitian part of a representing trace-class
matrix. Its positive part gives a normal positive functional $\psi$
dominating $\phi$, implemented by one vector in the countable
amplification using its spectral decomposition. On the cyclic subspace
of this latter vector the map $b\xi_\psi\mapsto b\xi_\phi$ is
contractive with dense range. It intertwines the representations.
The polar isometry of its adjoint embeds the $\phi$ representation
into the amplification, since the adjoint is injective and its
absolute value commutes with the representation. The ranges reduce
the star algebra. Combine the countably many amplifications.

**⟨1⟩3.** Equation (40a) is equivalent to an index at most $D_*^2$.

**Proof.** In (40a) the reduction identity makes $\beta:M\to N$ a
normal unital star homomorphism. For $\iota:N\hookrightarrow M$, the
arrows are $w:1_N\to\beta\iota$, $v:1_M\to\iota\beta$. The last two
equations are precisely $v^*\iota(w)=1_M$ and $w^*\beta(v)=1_N$.
Apply the conjugate equations and index formula of the cited §2.2.
Rescaling by reciprocal positive numbers equalizes the two norms, so
$\dim(\iota)\le\|w\|\|v\|\le D_*$. Conversely choose a standard
solution for the finite-index inclusion, with both squared norms
$\dim(\iota)=[M:N]^{1/2}\le D_*$. Its conjugate is normal and has
the representation in ⟨1⟩2. No unitary implementation of an arbitrary
endomorphism on its original range is being assumed.

**⟨1⟩4.** The test is one of the finite scalar branch tests.

**Proof.** Use P6-SCALAR for the two generated algebras and their
commutants. Check the universal conditions on countable contraction
lists with weakly dense convex hull. They extend on the balls by
linearity and weak continuity there, since $b\mapsto b\otimes1$ is
weakly continuous on bounded sets by approximation of vectors by finite
sums. Membership in $N$ is weakly closed. The remaining equations
are bounded products of named arrays. This uses no weak continuity of
joint multiplication of two unknown limits.

**⟨1⟩QED.** By ⟨1⟩1 and ⟨1⟩3, (40a) supplies exactly the missing
finite two-interval index in Definition 8 with the given ceiling.
Kawahigashi–Longo–Müger Theorem 33 identifies this index with the
sum of squared dimensions of irreducible finite-dimensional sectors.
Corollary 39 gives the stated exhaustion. Step ⟨1⟩4 makes this a
scalar test. It does not exhibit any particular charged label.
