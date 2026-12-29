# P3-TNET · What replication cost is sharp near the torus cusp?

**Inputs.** Use the square lifts of [P3-TORUS](torus.md), with arbitrary
oriented integral period bases recorded. Let $\tau=x+iy$, $y>0$, denote
the target modulus and $r>0$ the allowed [P3-distance](../../glossary.md#p3-distance).
A basis change is free for this geometric question. For physical use
without a marked basis require scalar modular invariance as in
[P3-HECKE](hecke.md), whose predictions are not needed in the proof.
No lattice size limit.

**Output.** A marked approximation of distance at most $r$ costs $4m$
copies with
$$
t=\tanh r,\quad d=\left\lceil\frac{1+t}{2\sqrt2\,y t}\right\rceil,\qquad
m\le d^2y+d/2.                                                         \tag{1}
$$
In the height band $Y\le y\le 2Y$ with $Y\ge1$ and $0<r\le1/10$ the
worst minimum index is of order $Y+1/(Yr^2)$ with absolute constants.
This lower order holds even allowing a modular change on the target.
Only square **unramified lifts** are subject to this lower bound.

**⟨1⟩1.** The marked distance of moduli $\tau,\tau'$ is
$\operatorname{artanh}(|\tau'-\tau|/|\tau'-\bar\tau|)$.

**Proof.** The real-linear map sending $(1,\tau)$ to $(1,\tau')$ has
antilinear to linear coefficient ratio of that modulus by substitution.
The ratio of its largest to smallest stretch is $(1+u)/(1-u)$ for
this modulus $u$. To see optimality, lift any admissible quasiconformal
map to that linear map $A$ plus a periodic $W^{1,2}_{\rm loc}$ function.
The average derivative is $A$ and the average determinant is $\det A$,
by periodic integration by parts, first for smooth periodic perturbations
and then by $W^{1,2}$ approximation (products converge in $L^1$).
Averaging $\|DF\|_{\rm op}^2\le K\det DF$ and using convexity gives
$\|A\|_{\rm op}^2\le K\det A$. This lower bound for $K$ is attained.

**⟨1⟩2.** Round $dx,dy$ to integers $b,a$. Then $a>0$, and (1)
suffices for the word with periods $(d,b+ai)$.

**Proof.** The Euclidean modulus error is at most
$\delta=1/(\sqrt2 d)\le 2yt/(1+t)<y$, proving positivity. The denominator
in ⟨1⟩1 is at least $2y-\delta$ by the triangle inequality, so the
distance is at most $\operatorname{artanh}t$. The index is
$ad\le d^2y+d/2$ by P3-TORUS. For $r\le1/10$, $\tanh r\ge r/2$, so
$d\le1+2/(yr)$. Expanding (1) gives the upper order in the band
using $1/r\le (Y+1/(Yr^2))/2$.

**⟨1⟩3.** Every approximant has $m\ge y e^{-2r}$. At some target in
the band it also satisfies $m\ge e^{-2r}/(121\,Yr^2)$.

**Proof.** After a simultaneous modular change, every close unmarked pair
can be written with the given target $\tau$ and the approximant
$\tau'=v/u$ for an oriented basis $u,v\in\mathbb Z[i]$ of its sublattice.
Indeed the action changes integral bases, and the distance is invariant
under changing both markings. A closest basis exists since the orbit
is locally finite (bounded imaginary part away from zero bounds the
denominator, then bounded real part bounds the translations).
By ⟨1⟩1 the allowed $\tau'$ lie in the closed Euclidean disc of centre
$x+i y\cosh(2r)$ and radius $y\sinh(2r)$, by squaring and completing
the square. Thus
$m=|u|^2\operatorname{Im}\tau'\ge |u|^2 y e^{-2r}$.

Take $k=\lceil Y\rceil$ and $\tau=3r k+ik$. Its height is in the band.
Here $|\tau-ik|=3rk$ and
$|\tau'-\tau|\le k(e^{2r}-1)\le 2.5kr$ for $0<r\le1/10$.
Consequently $0<|\tau'-ik|\le5.5kr\le11Yr$. The nonzero Gaussian
integer $v-iku$ has modulus at least one, so $|u|\ge1/(11Yr)$.
Insert this into the index bound with $y\ge Y$.

**⟨1⟩QED.** The construction in ⟨1⟩1–2 and matching lower orders in
⟨1⟩3 give the asserted cost.

## Boundary

Reducing the real part modulo one in (1) leaves the word unchanged.
The marking records any missing full turns. For a finite measurement list
one uses (1) separately, then the maximum number of copies or their sum
according to the cost model. This estimates neither shot noise nor the
error of a microscopic limit.
