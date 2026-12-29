# P5-SECTOR · How does a polynomial exponential define a marked spectral frame?

[Register](../../dag.md) · Proposed

**Inputs.** In an ordered basis let $J=\operatorname{diag}(1,-1)$.
Consider $Y_\lambda=A(\lambda)Y$ with traceless rational $2$ by $2$
coefficient. Supply a polynomial $Q$ of degree $d\ge1$ with constant
term fixed to zero, such that at infinity
$$
 A/Q'=J+O(\lambda^{-1}),\qquad
 \rho=\sqrt{-\det A}=Q'+O(\lambda^{-2})
 \tag{1}
$$
with the root chosen by the leading coefficient. In particular there
is no logarithmic term at infinity. Fix an initial sheet and enumerate
the $2d$ alternating inverse images near infinity of upper and lower
half-planes in $\xi=Q(\lambda)$ in counterclockwise order. Specify
continuation paths, a base direction and their lifts in the complement
of the finite poles. All bases at infinity are ordered. For comparison,
[P5-LW](../../glossary.md) §1.1 uses this cubic exponential in the
homogeneous II example. No result ID or sectorial existence assumption
is imported.

**Output.** On each such sector there is a unique fundamental matrix
$$
 Y_j=(I+O(\lambda^{-1}))e^{QJ}
 \tag{2}
$$
uniformly up to both boundary curves for sufficiently large
$|\lambda|$. The matrices $S_{j+1}$ in $Y_{j+1}=Y_jS_{j+1}$ after
continuation are unipotent, lower triangular across $\xi>0$, upper
triangular across $\xi<0$. These conventions include which side
continues into the other. The construction is locally holomorphic in
analytic coefficient families of fixed degree and fixed leading sheet.
An inverse uniqueness test with finite-point data is given below.

**⟨1⟩1.** There is an analytic change of basis $P=I+O(\lambda^{-1})$
near infinity giving
$$
 Y=PZ,\qquad
 Z_\xi=(J+E(\xi))Z,\qquad
 \|E(\xi)\|\le C|\xi|^{-1-1/d}.
 \tag{3}
$$

**Proof.** The projectors $(I\pm A/\rho)/2$ tend to the two coordinate
projectors. Apply them to the corresponding coordinate vectors to
form the columns of $P$. They are holomorphic in $1/\lambda$ near
zero, so $P^{-1}P'=O(\lambda^{-2})$. In that frame the coefficient
is $\rho J-P^{-1}P'$. Change variable by $Q$, using (1) and
$|Q'|\asymp|\lambda|^{d-1}$. On each exterior half-plane beyond
all critical values there are $d$ inverse branches, by the covering
property of a proper polynomial away from its critical values and
simple connectedness there. Here an exterior half-plane means
$|\xi|>R$ with a prescribed sign of $\operatorname{Im}\xi$.

**⟨1⟩2.** A convergent integral iteration gives (2) with controlled
remainders.

**Proof.** Write $M=Ze^{-\xi J}$, $\epsilon=\operatorname{sign}
\operatorname{Im}\xi$, and integrate on the vertical ray to
$\xi+i\epsilon\infty$ in the same half-plane. Set
$$
 M(\xi)=I-\int_{\xi}^{\xi+i\epsilon\infty}
 e^{(\xi-u)J} E(u)M(u)e^{-(\xi-u)J}\,du .
 \tag{4}
$$
Conjugation has norm one in the Euclidean operator norm. For all
points including the boundary approached from the chosen side the
integrated coefficient norm is bounded by
$$
 L(\xi)=C|\xi|^{-1/d}\int_0^\infty(1+t^2)^{-(1+1/d)/2}\,dt ,
$$
since $|\xi+i\epsilon v|^2\ge|\xi|^2+v^2$ for $v\ge0$. At the
$n$th substitution the vertical parameters are ordered, so the
term from $I$ has norm at most $L(\xi)^n/n!$. The sum converges
uniformly and differs from identity by at most $e^{L(\xi)}-1$.
It is holomorphic inside by local uniform convergence of holomorphic
integrals and continuous up to the boundary. Differentiating along
the vertical line gives $M_\xi=[J,M]+EM$ by the fundamental theorem
of calculus after conjugating by $e^{-\xi J}$. Consequently (3)
holds, and multiplication by $P$ gives (2). The determinant of $Y$
is constant since $\operatorname{tr}A=0$, and tends to one.

**⟨1⟩3.** The frames are unique and have the asserted Stokes matrices.

**Proof.** Two frames in a sector differ by a constant right factor
$T$. Normalization gives $e^{\xi J}T e^{-\xi J}\to I$ in the
sector. Rays with both signs of $\operatorname{Re}\xi$ force $T=I$.
Continue across the regular boundary curves by the ODE. On a
shared boundary the analogous condition for $S_{j+1}$ fixes its two
diagonal entries, and kills its upper entry on $\xi>0$ or its
lower entry on $\xi<0$. All comparisons use the same spectral
coordinate and eigenvector order. With the convention that a full
counterclockwise turn continues $Y_0$ to $Y_0 M_{\rm loop}$, the
ordered product $S_1\cdots S_{2d}$ equals $M_{\rm loop}^{-1}$.
Indeed the last sector after a full turn is canonically the first.

**⟨1⟩4.** For analytic families with (1) locally uniform, the
construction is locally holomorphic, and changes of frame satisfy
the following bounds.

**Proof.** The projectors and inverse branches are holomorphic under
small parameter changes on compact subsectors with fixed labels.
Use (4) and its uniform majorants first at fixed $\xi$, then compose
with $Q(\lambda)$ on a common interior ray and continue by the
linear ODE. The estimates remain uniform on compact parameter sets
with the indicated common bounds, degree, and separation of the
leading coefficient from zero. On the same $\xi$ ray, if two
coefficients have integrated norms at most $L$ and their difference
has integral norm at most $\Delta$, subtract (4) and iterate to get
$\|M_1-M_2\|\le e^{2L}\Delta$. Indeed the forcing difference is
bounded by $e^L\Delta$ on the whole ray and the Volterra series
amplifies by at most $e^L$. This estimate is for the normalized
frames there. Exponential factors on subsequent continuation paths
must still be included.

**⟨1⟩5.** Suppose a finite list of spectral punctures and generating
loops is fixed. Continue the first canonical frame to each puncture
on fixed paths. Record local frame data up to left multiplication
by a single-valued holomorphic invertible germ **through** the
puncture. With this local equivalence, $Q$, the jumps and these data
identify the coefficient in the specified global frame.

**Proof.** For two realizations take the ratio
$Y^{(2)}(Y^{(1)})^{-1}$. Local equivalence makes the right monodromies
about all generating loops equal and extends the ratio holomorphically
at their punctures. Thus it is single-valued on the finite plane.
The common jumps cancel, so on each exterior sector the ratio can
be evaluated using the two corresponding canonical frames. By (2)
it tends to $I$ uniformly, including along the boundary curves.
Liouville forces identity. The same proof gives uniqueness for the
inverse factorization problem with these jumps and local types
even before specifying a coefficient. Its solution, if it exists,
gives the coefficient $Y_\lambda Y^{-1}$.

**⟨1⟩QED.** The transformation, integral construction and comparison
in ⟨1⟩1–3 give the marked sector data. Steps ⟨1⟩4–5 establish parameter
dependence and inverse uniqueness. A constant change of the ordered
global basis commuting with $J$ conjugates all jump matrices and
changes local representatives accordingly. If the basis is fixed
this is not an allowed identification. Arbitrary puncture germs are
not a finite data prescription. A separate local reduction is needed
for that conclusion, and for existence of the inverse on any proposed
parameter space.
