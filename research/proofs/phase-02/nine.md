# P2-NINE · When do relative lengths one, two and four reveal orientation?

**Inputs.** Use the unmarked continuum scalar hypotheses of
[P2-I](first-orientation.md). Restrict every relative permutation
to cycle lengths $1,2,4$ as in the measurements for smooth sewing.
Use [P3-TRIPLE](../phase-03/triples.md) for connected classes,
reflection, and target relabelling, [P2-PL](period-bounds.md)
for a conformal enclosure and [P3-BOSON](../phase-03/boson.md)
for oriented scalar separation. All image tuples and indices here
start at zero.

**Output.** The first possible nonreal calibrated scalar in this
restricted family is at **nine copies**. A word with this property
for some ordinary two-boson theories is $(1,a,h)$ with
$$
 a=(0,2,3,5,6,1,7,8,4),\qquad h=(2,3,6,7,0,1,4,5,8)
 \tag{1}
$$
in image notation. The three relative partitions are all $(4,4,1)$.
A single midpoint subdivision gives an exact non-self-conjugacy
certificate. The [integer check](verify_orientation.py) reproduces
the two finite calculations below with no numerical uniformization.

**⟨1⟩1.** Only five small passport cases need to be tested below
nine copies.

**Proof.** Through five copies apply P2-I. Spheres are self-conjugate
and disconnected scalars multiply. For a connected degree $n$ and
positive genus the sum of the three cycle counts is at most $n$.
At $n=6$ each needs at least two cycles, forcing three $(4,2)$.
At $n=7$ each needs at least three, impossible. At $n=8$ each
needs at least two and the sum is even. For sum six all are $(4,4)$.
For sum eight the counts are $(2,2,4)$ or $(2,3,3)$. The possibilities
are precisely those in ⟨1⟩2. Holomorphic relabelling of the target
permits putting the partitions in the indicated order.

**⟨1⟩2.** All these sources are isomorphic to their mirrors.

**Proof.** Normalize to $(1,a,h)$. Fix $a=(0\,1\,2\,3)(4\,5)$ or
$(0\,1\,2\,3)(4\,5\,6\,7)$ in **cycle** notation. In the table a
partition is written by juxtaposing its parts. The five counts are
successive filter sizes.

| type of $a$ | type of $h$ | type of $a^{-1}h$ | candidates | type match | connected | representatives | exceptions |
|---|---|---|---:|---:|---:|---:|---:|
| 42 | 42 | 42 | 90 | 16 | 16 | 2 | 2 |
| 44 | 44 | 44 | 1260 | 116 | 116 | 6 | 0 |
| 44 | 44 | 4211 | 1260 | 160 | 160 | 6 | 2 |
| 44 | 44 | 2222 | 1260 | 13 | 12 | 2 | 0 |
| 44 | 422 | 422 | 1260 | 114 | 112 | 5 | 0 |

Here is complete enumeration pseudocode. Products act rightmost first,
and the order for representatives is lexicographic on image tuples.

~~~text
C = all permutations p with pa = ap
D = all permutations p with pa = inverse(a)p
for h in permutations of the n letters with the specified type
    retain if inverse(a)h has the specified type
    retain if closing {0} under a and h gives all n letters
    retain if h is least among p h inverse(p) for p in C
    retain as exception if no p in D satisfies p h = inverse(h)p
~~~

The third filter selects one member per simultaneous conjugacy orbit
once $a$ is fixed. A representative failing the last filter admits
a reversal by the conjugator found there. For completeness the four
exceptional $h$ are paired below with permutations $p$, both in
image notation.

~~~text
204513    102435
241503    021435
12450736  01243576
12460753  01243657
~~~

In each case $pa=hp$ and $ph=ap$. Thus a bare odd interchange of
arc colours $B,C$ preserves the ordered word class. By P3-TRIPLE
⟨1⟩6–7 that bare interchange gives the mirror up to holomorphic
target relabelling. This proves the unmarked assertion for all five
passports.

**⟨1⟩3.** The nine-sheet word (1) gives a torus with an explicit
integral cohomology basis.

**Proof.** Its relative permutations $a,a^{-1}h,h^{-1}$ have the
stated partitions by traversal. The orbit of zero is all letters.
Riemann–Hurwitz gives genus one. Number the equilateral edges of
P2-PL by ket labels, first $A$ then $B$ then $C$, nine of each.
Orient each edge along the ket boundary, in cyclic order $A,B,C$.
Faces in this order are $(i,9+i,18+i)$ for kets and
$(i,9+a(i),18+h(i))$ for bras, with opposite surface orientation
for the latter. The following three rows are the starting vertices
of the three edge groups. Ending vertices are the next row cyclically.

~~~text
0 1 0 1 0 1 0 1 2
3 4 4 4 5 4 5 5 5
6 7 6 6 8 8 6 8 8
~~~

These vertices obey all face identifications and there are exactly
nine by the cycle counts. Use two cochains with nonzero entries
$$
 \begin{array}{c|c|c}
       &+1&-1\\ \hline
 u&23,25&7,14\\
 v&6,12,25&3,16,24
 \end{array}
$$
where entries are edge indices. They sum to zero on each face.
The intersection is half the signed sum of
$u_p v_q-v_p u_q$ on the first two edges $(p,q)$ of each face,
by area of the affine image. Only ket 7 and bra 3 contribute,
each $+1$ after the orientation sign. Thus the intersection is one.

**⟨1⟩4.** One uniform subdivision proves strict reduction.

**Proof.** Assign the following two rows of potentials divided by
$16$ to the nine original vertices, then to the 27 edge midpoints
in edge order, nine per group.

~~~text
u   0 -7  4 -1 -5  3 -2 -6  5
v   0 -6 -3 -3  0 -6 -6 -3  0

u  -1 -6 -3 -6  2 -7  2 -2  4
v  -3 -4  1 -3 -3 -2 -3 -7 -3

u  -1 -6 -4 -4  4  0  1  4  5
v  -3 -3 -3 -3 -2  1 -7 -3 -4

u   0 -6 -2 -5  3 -1 -1 -1  4
v  -4 -3 -2 -7  1 -3 -3 -3 -3
~~~

Split each old edge value in half. Within a face $(p,q,r)$ and
its cyclic shifts use $-u_r/2,-v_r/2$ from midpoint $p$ to
midpoint $q$. Add the potential difference (end minus start)
on every refined edge. Summing the triples $(u^2,uv,v^2)$
multiplied by $256$ over the split groups $A,B,C$ gives
$(51,11,180),(51,11,180),(54,14,180)$. The inner edges of the
ket faces and those of the bra faces each give $(56,13,180)$.
Consequently
$$
 B=\frac{1}{256\sqrt3}
     \begin{pmatrix}268&62\\62&900\end{pmatrix},\qquad
 \det B=\frac{237356}{196608},\qquad 0<\eta<1/5 .
$$
Use P2-PL (1) and $\sqrt{268\cdot900}<500$. In units
$1/(256\sqrt3)$ the true $Q_{12}$ lies strictly between
$62-(62+500)/10$ and $62+(500-62)/10$. The first is positive
and twice the second is below $4\cdot268/5$. Also
$Q_{11}$ in these units is at least $4\cdot268/5$ and at most
$268<4\cdot900/5\le Q_{22}$. This proves the strict inequalities.

**⟨1⟩5.** The orientation is detectable on the unmarked torus.

**Proof.** By P2-PL the strict inequalities rule out an
orientation-reversing conformal automorphism. P3-BOSON for the
two nonisomorphic mirror tori implies that for some rank-two
compact-boson target the conjugate scalars differ. Hence (1)
can have nonreal calibrated response. This uses the oriented
scalar law, without an assertion of a particular lattice regulator.

**⟨1⟩QED.** The lower bound is ⟨1⟩1–2 and the upper bound is
⟨1⟩3–5. There are no limits in the finite certificate. An
experiment still requires the fixed-word continuum matching
on its own list.

## Scope

The minimum here concerns calibrated **closed, unmarked** scalars
under the stated length restriction. An uncalibrated spin contraction,
a decorated observable or a measurement on an independently chosen
boundary state can have different symmetry properties.
