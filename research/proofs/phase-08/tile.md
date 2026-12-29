# P8-TILE · Can all the required product diagrams be exact replica covers?

[Register](../../dag.md#p8-tile) · [Interface](INTERFACE.md)

**Inputs.** Let $a\ge1$ be an integer. In the $z$-sphere put
$$
 q(z)=\frac{z^2-1}{z^2+1},\qquad w=\log q(z),\qquad
 t_0=2\pi a,\qquad
 F=\{e^{-t_0}\le |q(z)|\le e^{t_0}\}.
$$
Imaginary parts of $w$ are taken modulo $2\pi$. Use the circles
about $1,-1$ as inputs and those about $i,-i$ as outputs.
The four boundary parameters are $\operatorname{Im}w$, with
time $\operatorname{Re}w$ increasing from inputs to outputs.
Give $F$ a smooth conformal metric equal to $|dw|^2$ except
in small discs about its two critical points as specified in
step 5. Take the reflected piece as its adjoint.

Use $V\ge1$ copies of either piece in any closed matching of
outputs to inputs, including self-edges. Insert cylinders of lengths
$2\pi k_e$, $k_e\in\mathbb Z_{\ge0}$, and twists $2\pi b_e/D$
for $b_e\in\mathbb Z$ and fixed **even** integer $D\ge2$.
Zero length means direct gluing with that twist on existing collars.
Let $K=\sum_e k_e$. Use [P3-TORUS](../phase-03/torus.md) at the
square, [P3-TRIPLE](../phase-03/triples.md) for oriented words and
[P4-radial](../../glossary.md#p4-radial) for the rotation.
No microscopic assumption is needed for the geometry.

**Output.** The closed surface is a replica cover of degree
$$
 n=4m,\qquad m=D^2(4aV+K).                                  \tag{1}
$$
There are $m$ four-cycles over each of the first two junctions,
and $2m-4V$ two-cycles and $2V$ four-cycles over the last.
A connected component with $V'$ vertices has genus $1+V'$.
The word is constructible with linear work in $n$ on a word RAM
after the edge instructions are supplied. Step 5 gives the
metric conversion. In particular the **total** cylinder order
of [P8-SEW](sew.md) costs linearly in replicas at fixed $D$.
This construction has no approximation of a point in moduli space.

**⟨1⟩1.** The four-ended sphere is a degree-two branched cover
of the flat cylinder $[-t_0,t_0]+i\mathbb R/(2\pi i\mathbb Z)$,
simply ramified at $w=0,i\pi$, with two separate degree-one
boundary circles at each end.

**Proof.** The equation $z^2=(1+q)/(1-q)$ branches only at
$q=\pm1$ with simple ramification. The inverse sheets near zero
and infinity in the $q$-sphere are separate by the four simple
zeros and poles. Restrict to the annulus and take logarithms.
The complement consists of four discs. On the reflected piece
use the holomorphic coordinate $w^\dagger=-\bar w$ with time
reversed and angular parameter preserved. The two critical
values are unchanged modulo the imaginary period.

**⟨1⟩2.** There is a holomorphic map of the whole matching to
the square torus $\mathbb C/\mathbb Z[i]$, given piecewise by
$$
 p=\frac12+\frac{D}{2\pi}w\pmod{\mathbb Z[i]},                \tag{2}
$$
with $w^\dagger$ on reflections and the ordinary time plus imaginary
angle on the inserted cylinders. Its only ramification consists of
two points of degree two on each vertex, all mapping to $1/2$.

**Proof.** Logarithm periods become torus translations. The end
times $\pm t_0$ and all cylinder end times also map to integer
translations, as do angular differences of $2\pi b_e/D$.
For the positive rotation use the cylinder output parametrization
$x\mapsto(2\pi k_e,x-2\pi b_e/D)$ of P4-CIRCLE (7).
This identifies a cylinder point of angle $y$ with the next
input angle $y+2\pi b_e/D$. All transition derivatives agree on
open collars. Thus the formulas glue as maps, not just as boundary
values. Away from the two simple points per vertex each is a local
isomorphism. The even choice of $D$ sends both $0,i\pi$ to $1/2$
after the offset. This offset puts every extra branch point above
the **half-turn** junction of the square quotient.

**⟨1⟩3.** Equation (1) and the cycle and genus counts follow.

**Proof.** Count areas using the map, before smoothing any metric.
In units $(2\pi)^2$ the flat cylinder under one vertex has
area $2a$, so the vertex contributes $4a$ including its two
sheets. The other cylinders contribute $K$. Formula (2)
multiplies area in these units by $D^2$. The torus has unit
area, so the total map degree is $m$. Compose with the
quarter-turn quotient of P3-TORUS. Its two quarter-turn values
each have $m$ regular lifts of index four. The half-turn value
comes from $1/2,i/2$. Relative to the unramified count of $2m$
points of index two, each of the $2V$ simple points consumes
two such lifts and gives one point of index four. There are no
other branch values. Each vertex has Euler characteristic $-2$,
and gluing circles and cylinders does not change the sum.

**⟨1⟩4.** There is a finite construction of the bra-to-ket word
with its ordered ports and specified twists.

**Proof.** On each underlying log cylinder cut from $0$ to $i\pi$
along the vertical segment. Glue two copies across that slit
by a bank exchange. The monodromy around either endpoint is
the nontrivial transposition, and the end circles have trivial
monodromy. These generate all the monodromy data of this double
cover. To fix the two input and output labels use the inverse
square root in step 1 along a horizontal line of angle
$-\pi/2$, avoiding the slit. At that angle
$(1+q)/(1-q)$ travels in the lower half-plane from 1 to $-1$
as the time travels from negative to positive infinity. Thus
the positive input sheet reaches the $-i$ output, and the
negative one reaches $i$. Use reflection for the adjoint.

In the coordinate (2) overlay the lifted square quotient triangles
of P3-TORUS step 2. Cylinder seams and slit are vertical half-grid
lines with end times and critical endpoints at grid vertices
for the marking just chosen. The integer translations preserve
this triangulation and the two hemisphere labels. Create the eight
triangles per unit area with their local edge neighbours, identify
banks and translated seam segments, then number each colour of
face and read the three edge permutations as in P3-TRIPLE.
All edges have bounded local incidence. A uniform rectangular
array per cylinder before the identifications and an adjacency
array afterwards take $O(n)$ operations and words with
$O(\log(2n))$ bits, reducing twists modulo $D$ first. No canonical
minimization is required.

**⟨1⟩5.** Let $G_\Gamma$ be the positive conversion of
[P1-FRAME](../phase-01/frame.md) (1) for the composed word, using
the smooth sewn metric $h_\Gamma$ as reference. Let $G_\square$
be its square counterpart with flat reference metric
$h_\square=(2\pi/D)^2|dp|^2$. With fixed junction charts, radii
and cap profiles there is a positive number $P$ independent of
the graph, its twists and lengths such that
$$
                    G_\Gamma=G_\square^m P^{2V}.               \tag{3}
$$
The assertion uses the smooth Weyl law with $c_L=c_R=c$ and no
additional metric terms. Only a **fixed** $D$ is compared.

**Proof.** Away from simple points, $p^* h_\square=|dw|^2$.
Choose a small embedded round disc about $1/2$ in the square torus,
disjoint from all other special points and inside the lifted
half-turn cap region of P1-FRAME. Its full inverse image consists
of regular discs and the simple power discs of step 2. Indeed the
punctured disc has no other branch values, and (2) supplies identical
local models at the simple points, strictly inside the vertices.
On each such point use the local coordinate $\xi^2=p-1/2$
with the local lift chosen at that point. Smooth the pulled-back
metric at the centre by one fixed positive smooth radial density
in $\xi$ matching $p^*h_\square$ near the boundary. Keep the
metric unchanged elsewhere. This is the stipulated fixed smooth
metric on $F$ and its reflection, and it keeps every cylinder
standard. The torus reflection $p\mapsto-\bar p$ preserves the
chosen radial profile. Choose the real-symmetric base data of
P1-FRAME with radial caps, so the same model applies to both
orientations.

The capped metric $h'_\Gamma$ in P1-FRAME is exactly the
unramified pullback of $h'_\square$ outside these simple discs.
Inside each, it has the same index-four cap model in place of
two regular lifts of the square's index-two cap. By locality
of the integral defining $L_{h_\Gamma}$, the exponent $a_\Gamma$
in P1-FRAME equals $m a_\square$ plus $2V$ times one fixed
difference of disc integrals. The cap sum also changes by $2V$
times the same fixed replacement $k_4-2k_2$ per simple point,
and the degree term is exactly $m$ times the square term.
This proves (3) by exponentiating. The reference metric need
not be the constant-curvature one, since changing it transfers
the factor by the closed Weyl cocycle of P1-FRAME step 5.

**⟨1⟩QED.** The map and passport are proved in steps 1–3,
the word construction in step 4 and its metric conversion in
step 5. In particular no Weyl law on the intermediate singular
flat metric was used. The existence of a normalized spin overlap
with the claimed scalar and error is a separate hypothesis.
