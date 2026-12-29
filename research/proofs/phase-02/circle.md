# P2-U · Recognition and inversion from torus words alone

**Inputs.** A sequence of finite spin states on three fixed positive
arcs, with the [P2-row](../../glossary.md#p2-row) data. Use the
[P2-width](../../glossary.md#p2-width) tests of [P2-P](tower.md),
including its extension of the sparse fixed-word limits, scale
$B=R(2,2,0)^{-1/3}$ and $Q(d,a,b)=B^{ad}R(d,a,b)$.
Write $Q(x+iy)=Q(d,a,b)$ for $x=b/d$, $y=a/d$ with rational $x,y$
and $y>0$. This is well defined by (1) of P2-P and periodic in $x$.
There is no assumed circle theory. The result imports P2-P and,
for the optional representation test, [P2-V](virasoro.md).

Define solely from the numbers
$$
 \begin{aligned}
 F_{d,r}(a)&=\frac1d\sum_{b=0}^{d-1}
               e^{-2\pi i br/d}Q(d,a,b),\\
 t_{d,r}&=\lim_{a\to\infty} F_{d,r}(a)^{1/a},\\
 E_*&=-\frac{\log t_{1,0}}{2\pi},\qquad
 |r|_d=\min_{n\equiv r\bmod d}|n| .
 \end{aligned}
 \tag{1}
$$
Each limit in (1) is taken **after** the fixed-word limits. The
Fourier averages are nonnegative by P2-P. A zero sector has $t_{d,r}=0$.

**Output.** The width tests together with
$$
 t_{d,r}\ \le\ \exp[-2\pi(E_*+|r|_d)/d]
 \qquad(d\ge1,\ r\bmod d)
 \tag{2}
$$
are necessary and sufficient on these spin data for the **whole**
square-lift table of limits to have the ordinary
[P2-trace](../../glossary.md#p2-trace) form with integral signed
spin, $(h,\bar h)\ge0$, $\kappa=c/12$, $\lambda=0$ and possibly
multiple vacua. The spectrum is unique, with
$$
 Z_\square=B,\qquad c=-12 E_*\ge0,\qquad
 g_0=\lim_{a\to\infty}\frac{Q(1,a,0)}{t_{1,0}^a}.
 \tag{3}
$$
The usual simple vacuum test is $g_0=1$. It suffices to check (2)
on **any cofinal divisibility sequence**, such as the factorials.

* For mere integer spins without the bound $|s|\le E-E_*$ there is
  a single angular continuity test (4) below.
* For **full scalar modular invariance** in addition to (2), a
  single sequence of rational comparison pairs (5) is necessary
  and sufficient.
* P2-V tests exactly whether the resulting graded data admit the two
  unitary Virasoro actions at the recovered charges. Locality and
  realization by conformal correlation functions are separate.

**⟨1⟩1.** The numbers in (1) measure sector ground energies.

**Proof.** By (2) of P2-P,
$F_{d,r}(a)=\sum_{E,\nu:\nu_d=r} g_{E,\nu} e^{-2\pi a E/d}$.
If nonempty this is a summable list of positive bases at $a=1$.
Its $a$-th root tends to the largest base by separating that entry
and bounding all remaining powers by the maximum to power $a-1$
times the sum. Thus $E_*$ is the least energy. The same extraction
works on any unbounded height subset. Division by that largest
base to power $a$ gives its multiplicity by dominated convergence,
proving the last formula in (3).

**⟨1⟩2.** All labels of P2-P arise from actual integers exactly when
$$
 \lim_{d\to\infty}\big[B-\operatorname{Re}Q(d,d,1)\big]=0 .
 \tag{4}
$$
If the bracket is $<e^{-2\pi E_{\max}}$ for every $d\ge D_0$ then
all labels through energy $E_{\max}$ are integers of absolute value
$<D_0/4$.

**Proof.** The bracket is the sum over states of
$e^{-2\pi E}(1-\cos(2\pi\nu_d/d))\ge0$. If all labels are integers,
dominate by twice the heat sum at one. Conversely the quantitative
bound forces every individual least representative $r_d$ through
$E_{\max}$ to satisfy $|r_d|<d/4$ for $d\ge D_0$. Then
$r_{2d}-r_d$ is a multiple of $d$ of absolute value $<3d/4$, so
the representatives stabilize on each doubling sequence. For
$d,d'\ge D_0$ compare $dd'2^k$ to $d2^k$ for every $k$. Their
stabilized representatives differ by a multiple of $d2^k$ for all
$k$, hence agree. Interchanging $d,d'$ gives a single integer on
the tail. Reduction from multiples yields all smaller residues too.
Use $d=D_0$ for the quantitative bound. Under (4) repeat at each
finite energy. This test asks only for the stated real values at
height one, without assuming joint continuity.

**⟨1⟩3.** Condition (2) is equivalent to all labels being integers
with $|s|\le E-E_*$.

**Proof.** By ⟨1⟩1 it says that each individual state satisfies
$|\nu_d|_d\le E-E_*$ for every tested $d$. For a fixed state put
$K=E-E_*$. Each tested modulus greater than $2K$ has a unique
representative in $[-K,K]$ when it satisfies the test. For any two
such moduli take a tested common multiple, possible by cofinality.
The representative there reduces to both with no ambiguity inside
the interval. Thus one integer gives the label at all moduli. The
converse follows from $|s\bmod d|_d\le |s|$. In particular the
ground spins are all zero.

**⟨1⟩4.** These tests yield precisely the claimed oriented trace
without assuming a ground-state convention in advance.

**Proof.** P2-P gives a discrete bounded-below list, all heat traces
and $q(y)=q(1/y)$ on the imaginary axis. If $E_*>0$ then
$q(y)\to0$ as $y\to\infty$ whereas $q(1/y)$ is bounded below by
the ground contribution tending to $g_0\ge1$. Thus $E_*\le0$.
Put $\Delta=E-E_*$, $h=(\Delta+s)/2$,
$\bar h=(\Delta-s)/2$, $\kappa=-E_*$. Step ⟨1⟩3 gives nonnegative
weights and a vacuum. P2-P (2) becomes the required torus formula
at all rational points, with the stated scale and charge. The
heat hypothesis gives absolute convergence at every real angle
and positive height. Conversely the given form has minimum energy
$-c/12$ and character $\nu_d=s\bmod d$. It satisfies the width
tests by direct substitution and (2) by nonnegative weights. P2-P
and ⟨1⟩3 prove uniqueness including repeated weights. If $c=0$,
the turn and monotone convergence give total Hilbert dimension $g_0$.
The interpretation of $c$ as a Virasoro or Weyl coefficient requires
those respective structures.

**⟨1⟩5.** Under (2) the extra scalar modular condition is equivalent
to
$$
 Q(\tau_j)=Q(-1/\tau_j),\qquad
 \tau_j=1/j+i(1+2^{-j}),
 \tag{5}
$$
for any fixed infinite subset of integers $j\ge2$.

**Proof.** Integral spin already gives period one. Write $Z$ for
the trace from ⟨1⟩4. It is real analytic in $x,y$ for $y>0$.
Indeed its complexified series in those two variables converges
normally where $\operatorname{Re}y>|\operatorname{Im}x|$, by the
light bound and positive heat at all earlier times. Thus the
difference $Z(\tau)-Z(-1/\tau)$ is real analytic everywhere in
the upper half-plane. Near $(x,y)=(0,1)$ group its convergent Taylor
series in powers of $u=y-1$, with analytic coefficients in $x$.
If there is a first nonzero coefficient at order $l$ in $u$, it
equals $A x^k+O(x^{k+1})$ for some $A\ne0$, $k\ge0$. After division
by $u^l$ the remaining terms are $O(|u|)$ uniformly on a smaller
polydisc. At $(1/j,2^{-j})$ this cannot vanish for large $j$.
The points and their turns are rational, so (5) forces the whole
germ to vanish. Real-analytic continuation on the connected domain
gives the turn everywhere. The turn and the unit translation
generate the modular group by the Euclidean algorithm. Necessity
is immediate.

**⟨1⟩6.** The recovered ordinary spectrum admits exactly the
representation-level upgrade tested by P2-V.

**Proof.** Supply the exact pairs and charges $c_L=c_R=c$ of
⟨1⟩4 as the direct inputs of P2-V. Its grade tests are necessary
and sufficient and uniquely determine the equivalence class of a
passing representation. This argument does not infer those grade tests from the radius tests.

**⟨1⟩QED.** The scale and ground data follow from P2-P and
⟨1⟩1. Steps ⟨1⟩2–4 give the exact recognition criteria and
inversion. Steps ⟨1⟩5–6 give the two separate upgrades.

## Scope

All tests use only the indicated numbers on square lifts over three
arcs. They classify **spectral interpretations** of these limits.
In particular they do not prove that the physical Hamiltonian giving
the finite states has those energy levels. The tests make no inference
from a finite number of replica orders. If a level has bounded energy,
one sufficiently large modulus separates all its spins after (2)
has been established. No finite modulus checks (2) for the full tail.
