# P5-POS · Which Airy spectral measures are occupation laws?

[Register](../../dag.md) · [Growth theorem](airy-growth.md) · Proposed

**Inputs.** Take [P5-weight](../../glossary.md#p5-weight), allowing a
complex measure and an unknown admissible tilt. Use
[P5-AENT](airy-growth.md) for the Airy contour and kernel. The support
line is fixed, as are the cut origin and units. Write
$\widehat f(\xi)=\int e^{-i\xi x}f(x)\,dx$.
We test the quadratic forms on **every** real right half-line.

**Output.** The full two-variable kernel identifies the measure even
without a specified common tilt. There is a bounded operator on the
line with the given compressions exactly when $\mu=w(r)\,dr$ with
$w\in L^\infty$. Its norm is $\|w\|_\infty$. In particular
$$
 0\le L_{\mu,s}\le I\quad\text{for all real }s
 \quad\Longleftrightarrow\quad
 d\mu=w(r)\,dr,\quad 0\le w\le1\quad\text{a.e.}
 \tag{1}
$$
This is a one-particle criterion for a positive contraction. It asserts
no local Hamiltonian or Gaussianity of a measured state.

**⟨1⟩1.** The integral transform
$(\mathcal A f)(x)=\int\operatorname{Ai}(x+r)f(r)\,dr$
extends to a unitary involution on $L^2(\mathbb R)$ with
$$
 \widehat{\mathcal A f}(\xi)=e^{i\xi^3/3}\widehat f(-\xi).
 \tag{2}
$$

**Proof.** In P5-AENT (2), the Fourier transform of
$e^{t x}\operatorname{Ai}(x)$ is $e^{(t-i\xi)^3/3}$. Send $t\downarrow0$
against Schwartz tests on the Fourier side. The modulus is at most
$e^{1/3}$ for $0<t\le1$, and the limit in physical space agrees on
compact tests with $\operatorname{Ai}$. The function itself has
polynomial growth, by choosing $t=(1+|x|)^{-1}$ for $x<0$ and $t=1$
for $x\ge0$. This proves the distributional identity. Apply it to
compactly supported smooth $f$, then use Plancherel, density and the
cancellation of the two opposite cubic phases. In particular (2)
acts continuously on Schwartz functions and tempered distributions.

**⟨1⟩2.** A row determines $\operatorname{Ai}(y+r)\,d\mu(r)$ by
$$
 \big(\mathcal A_x L_\mu(\cdot,y)\big)(r)=\operatorname{Ai}(y+r)\,d\mu(r)
 \quad\text{as distributions.}
 \tag{3}
$$

**Proof.** For fixed real $y$ the measure on the right is finite with
all absolute polynomial moments. At $-\infty$ use the tilt and polynomial
growth, at $+\infty$ use (2) of P5-AENT with any $t>b$, increasing
$t$ to absorb powers. Its Airy transform is the left row before applying
$\mathcal A_x$, by Fubini against Schwartz tests and the polynomial
bound from ⟨1⟩1. Apply the involution. For each fixed $r_0$ choose
real $y$ with $\operatorname{Ai}(y+r_0)\ne0$, possible since the Airy
function is nontrivial. Division in a neighbourhood and patching recover
$\mu$ uniquely. This also compares candidates with different tilts.

**⟨1⟩3.** A uniform bound $M$ on the compression norms implies
$\mu=w\,dr$ with $w\in L^\infty$ and a full-line operator
$L=\mathcal A M_w\mathcal A$.

> **⟨2⟩1.** The kernel defines a bounded operator $L$ on $L^2(\mathbb R)$,
> and for every $f\in C_c^\infty(\mathbb R)$
> $\mathcal A Lf=(\mathcal A f)\mu$ as distributions.
>
> **Proof.** Pair two compact tests on any common right half-line
> containing both supports. The pairings agree and are bounded by
> $M$ times the two $L^2$ norms. Extend by density and the Hilbert
> representation theorem. For fixed $f$, $Lf$ is the kernel integral
> on each compact interval by these pairings. Integrate (3) against
> $f(y)$ using the estimates there uniformly for compact $y$.
>
> **⟨2⟩2.** The measure has a locally square-integrable density.
>
> **Proof.** For each $r_0$ a smooth compact test $f$ can be chosen
> with $(\mathcal A f)(r_0)\ne0$ by nontriviality of the continuous
> row. On a smaller neighbourhood its modulus is bounded away from
> zero. The left side of ⟨2⟩1 is $L^2$, hence division gives the
> density there. The local densities agree almost everywhere on
> overlaps, and a countable subcover suffices.
>
> **⟨2⟩3.** Multiplication by this density on its maximal $L^2$
> domain equals $\mathcal A L\mathcal A$ throughout $L^2$.
>
> **Proof.** They agree on the dense set
> $\mathcal A C_c^\infty$ by ⟨2⟩1–2. The multiplication operator is
> closed, by taking a subsequence converging almost everywhere in both
> coordinates of any convergent graph sequence. Approximate an
> arbitrary vector by this dense set and use boundedness of
> $\mathcal A L\mathcal A$.
>
> **⟨2⟩QED.** The multiplication norm is the essential supremum,
> as seen by testing indicators of finite-measure level subsets.
> Apply ⟨2⟩3 and the involution.

**⟨1⟩4.** For bounded densities in the input class the given kernels
are precisely the compressions of $\mathcal A M_w\mathcal A$.

**Proof.** Evaluate on compact tests by Fubini, as in ⟨1⟩3. The
full-line norm is the supremum of compression norms by density of
compact tests. Positivity and the upper bound by identity likewise
hold on the full line exactly when they hold on every compression.

**⟨1⟩QED.** Step ⟨1⟩2 proves the inverse statement. Steps ⟨1⟩3–4
identify the bounded realization. Unitary conjugation reduces (1) to
the multiplication operator, where it follows by testing measurable
subsets. No choice of basis for the original microscopic particles is
made by this argument.
