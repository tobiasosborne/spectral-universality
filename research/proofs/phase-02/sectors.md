# P2-Z · Which sector can use the scalar modular calibration?

**Inputs.** In [P2-L](agreement.md) the torus is closed by the
ordinary trace on the **whole circle object** supplied by sewing.
For the comparison here take a full integral-spin trace with
$c_L=c_R=c$, $\kappa=c/12$ and a specified finite symmetry $G$ as
in [P2-Y](symmetry.md). Denote by $Z_{h,g}$ a trace in the spatial
$h$-twisted sector with temporal insertion $g$ for a commuting pair,
when that sector is supplied. Then $Z_{1,1}$ is the unmarked trace.
For one illustrative turn law assume
$$
 Z_{1,g}(-1/\tau)=Z_{g^{-1},1}(\tau).
 \tag{1}
$$
This fixes the cycle convention. Inverting all spatial labels gives
the equivalent opposite convention. Equation (1) is extra input,
including its phases. See [P2-Orb](../../glossary.md#p2-orb),
(8.15)–(8.17). A specified algebraic vacuum sector need not be
a finite-group invariant sector.

More generally take a finite vector $\mathbf Z(y)$ of marked
imaginary-axis amplitudes with
$\mathbf Z(y)=M\mathbf Z(1/y)$ near $y=1$ for a known constant matrix
$M$ in a common frame. Write $\mathbf Z(y)=e^{2\pi y\kappa}\mathbf B(y)$
for a common cylinder shift, allowing nonzero ground dimensions in
$\mathbf B$. Require finite earlier heat for the spectral series and
bounded insertions so derivatives at one exist. For the calibration
assume $\mathbf B(1),\mathbf B'(1)$ known up to the **same** nonzero
constant. Additional imports are [P2-R](rectangles.md) ⟨1⟩6 and
[P2-F](finite.md) (1).

**Output.** The unmarked trace, its projection to invariant vectors,
and traces with spatial twists have different measurement contracts.
The projected trace can use a scalar turn only under an additional
equality of amplitudes. The vector formula (3) below gives the
correct calibration when sectors mix. A unitary compact boson gives
both a failure of the scalar turn for the projected trace and a
strictly wrong charge if that calibration is applied to it. This
statement makes no identification with a particular observable net.

**⟨1⟩1.** With ordinary unitary $U$ on the unmodified circle the
projected trace and its turn obey
$$
 Z_{\rm inv}(\tau)=\frac1{|G|}\sum_{g\in G} Z_{1,g}(\tau),\qquad
 Z_{\rm inv}(-1/\tau)=\frac1{|G|}\sum_{h\in G} Z_{h,1}(\tau).
 \tag{2}
$$

**Proof.** The average of the $U(g)$ is the orthogonal projection
onto the invariant subspace by multiplication in the group and
unitarity. Insert it in the absolutely convergent trace. The second
formula uses (1) and the inversion bijection of $G$. Consequently
scalar turn invariance of the first average is **equivalent** to
its equality with the second. The unmarked condition at $g=1$
alone does not assert this equality. Neither expression is the
sum over all commuting pairs. P2-Y recovers invariants by characters
in the original space. It does not construct spatial sectors.

**⟨1⟩2.** On the vector input any row $\ell$ with
$\ell(I+M)\mathbf B(1)\ne0$ yields
$$
 \boxed{\quad
 \kappa=-\frac{\ell(I+M)\mathbf B'(1)}
                 {2\pi\,\ell(I+M)\mathbf B(1)} .
 \quad}
 \tag{3}
$$

**Proof.** Differentiation gives $(I+M)\mathbf Z'(1)=0$.
Insert the common exponential and divide. Earlier heat justifies
the derivative termwise. Any positive nonzero component at the
fixed point supplies a row since $M\mathbf B(1)=\mathbf B(1)$.
A left-invariant row $\ell M=\ell$ gives the scalar derivative rule
of P2-R when the denominator is nonzero. For another row it is the
combination with its turned row that enters (3). An unknown
independent normalization in each sector or mixing by a
modulus-dependent matrix requires more data. In the differentiable
case $M=M(y)$ the right side of the differentiated equation becomes
$M'(1)\mathbf Z(1)$, which must be included.

**⟨1⟩3.** A compact boson with momentum parity already distinguishes
the three traces.

**Proof.** Use P2-F with one boson and radius one in its normalization.
Put $\Theta(y)=\sum_{n\in\mathbb Z} e^{-\pi y n^2}$ and
$\Theta_{1/2}(y)=\sum_{n\in\mathbb Z} e^{-\pi y(n+1/2)^2}$.
On the imaginary axis the oscillator factor is independent of
momenta and windings. Inserting the invariant projection for
$(-1)^p$ selects even momenta, so
$$
 \frac{Z_{\rm inv}(iy)}{Z_{1,1}(iy)}
     =\frac{\Theta(4y)}{\Theta(y)},\qquad
 \frac{Z_{\rm inv}(i/y)}{Z_{1,1}(i/y)}
     =\frac{\Theta(y)+\Theta_{1/2}(y)}{2\Theta(y)} .
 \tag{4}
$$
Indeed periodizing the Gaussian and taking its Fourier coefficients
gives $\Theta(1/y)=\sqrt y\,\Theta(y)$ and
$\Theta(4/y)=\sqrt y\,\Theta(y/4)/2$. Split $\Theta(y/4)$ into
even and odd labels. The second term is the half-winding spatial
sector. The full scalar is turn invariant in this compact-boson
model. As $y\to\infty$ the two ratios tend to one and one half.
Thus the invariant projection has no scalar turn.

**⟨1⟩4.** Even its first derivative at the square gives an incorrect
central charge if treated as a full trace.

**Proof.** The full heat-weighted dimension at the square is $1/12$
by P2-R. The projection leaves oscillator and winding distributions
unchanged and conditions the momentum distribution, proportional
to $e^{-\pi p^2}$, on even $p$. The conditional expectation of
$p^2$ on odd labels is at least one. On even labels it is at most
$8\sum_{n\ge1} n^2 e^{-4\pi n^2}<1$. For the last bound replace
$e^{-4\pi n^2}$ by $q^n$, $q=e^{-4\pi}<1/100$, and use
$\sum n^2 q^n=q(1+q)/(1-q)^3$. Both parity probabilities are
positive. Hence the conditional mean of $p^2/2$ strictly decreases.
The projected square mean of $\Delta$ is below $1/12$ although
the cylinder shift remains $1/12$.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the precise domain and correction.
Steps ⟨1⟩3–4 show that the extra test cannot be omitted even for an
actual symmetry projection.

## Handoff

A trace of the vacuum representation of a specified neutral algebra
is another possible sector choice. One must identify its Hilbert
space, generator, the trace operation and what happens to its sector
under exchange of cycles. No such identification follows from the
word “neutral” or from sharing a cap state. If only that sector's
rectangles are provided, they give the total *relative* spectrum
inside that sector by the positive inverse, with its own normalization.
No missing sectors are reconstructed by that calculation. The
positive-discrete torus recognition tests in [P2-U](circle.md)
include an imaginary-axis turn from the two unmarked rectangular
directions. Applying them unchanged to a marked sector which changes
under the turn would use the wrong data.
