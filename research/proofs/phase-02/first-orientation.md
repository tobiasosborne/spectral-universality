# P2-I · What is the first replica count that can detect orientation?

**Inputs.** In the finite question allow all normalized pure states
on arbitrary finite arc dimensions and use the ordered
[replica](../../glossary.md#replica) words. For the continuum question
retain the **oriented unmarked source curve** with a closed scalar
in [P4-frame](../../glossary.md#p4-frame) obeying conjugation and
isomorphism invariance. Allow the two compact bosons of
[P3-BOSON](../phase-03/boson.md) among the probes. A physical
measurement of a continuum scalar assumes the matching fixed-word
limit with positive real conversions. Import
[P3-TRIPLE](../phase-03/triples.md) ⟨1⟩1–3,6–8. The construction in
⟨1⟩4 starts from the planar model of
[P2-LMF](../../glossary.md#p2-lmf) and verifies the needed properties
directly.

**Output.** The least possible copy number for a nonreal finite
contraction is **five**. For a nonreal calibrated scalar of a closed
oriented unmarked source it is **six**, already at genus one. A word
at that first continuum degree is
$$
 (\sigma_A,\sigma_B,\sigma_C)=
 (1,(0\,1\,2\,3\,4\,5),(0\,3\,1)).
 \tag{1}
$$
This is an existence and obstruction threshold for an orientation
signal. A given theory can be reflection symmetric at every order.

**⟨1⟩1.** Up to four copies every finite contraction is real.

**Proof.** Normalize the word to $(1,a,h)$ by relabelling. It suffices
to simultaneously conjugate $a,h$ to their inverses by P3-TRIPLE.
For at most four letters pad by fixed letters to four. Two involutions
(including identity here) already invert themselves. Two 3-cycles
share a pair of letters, whose transposition reverses both. For a
3-cycle and a transposition use that transposition when contained
in the triple, or swap the two letters of the triple outside the
transposition otherwise. For a 3-cycle and a double transposition,
one of the two pairs is contained in the triple and works. A 4-cycle
is reversed by either diagonal transposition and by the two double
transpositions different from its square, using its cyclic drawing.
One of the diagonals lies in any triple. A given transposition of an
edge is preserved by the double transposition flipping that edge and
the opposite edge. All double transpositions commute, and two
4-cycles admit a common reversing double transposition by avoiding
their two squares. This exhausts the cases. Padding does not change
the scalar.

**⟨1⟩2.** A five-copy finite signal exists.

**Proof.** Use letters modulo five and
$a(j)=j+1$, $h=(1\,2\,4\,3)$. A simultaneous conjugator inverting
$a$ must be a reflection $j\mapsto u-j$. Inverting $h$ forces it
to fix the unique fixed point zero, so it equals $h^2$ on the
other letters. This commutes with $h$ and does not invert it.
The two ordered classes are distinct. Their functions on unit
tensors are linearly independent when each arc has dimension at
least five by P3-TRIPLE ⟨1⟩8. They are conjugates, so at some state
the value is nonreal.

**⟨1⟩3.** Every source through five copies is isomorphic to its
mirror after the map and its markings are forgotten.

> **⟨2⟩1.** Only a connected five-sheet component of positive genus
> needs further analysis. After choosing such a component, arrange
> $a(j)=j+1$ and denote the normalized word by $(1,a,h)$.
>
> **Proof.** Step ⟨1⟩1 used actual permutation conjugators at degree
> four, so gives mirror equivalence of the maps there. For fewer
> letters one can remove padded singleton components. Spheres are
> isomorphic to their mirrors. At degree five and positive genus
> the three relative cycle counts sum to at most five by
> Riemann–Hurwitz. At least one is one, giving a 5-cycle. A target
> relabelling and conjugation put this cycle first, without changing
> the unmarked curve. Fixed-degree disconnected scalars multiply.
>
> **⟨2⟩2.** If $h$ is a 5-cycle, a 3-cycle, a 3-cycle times a
> disjoint transposition or a double transposition, there is a
> simultaneous reversing reflection.
>
> **Proof.** For a 3-cycle reflect to interchange the complementary
> pair. This also swaps two letters of the triple. For two disjoint
> transpositions reflect through the remaining point. On the other
> four letters this is a commuting double transposition.
> For 5-cycles there are $24/4=6$ cyclic subgroups of order five.
> Each has five reversing reflections, all double transpositions.
> By conjugacy the 15 double transpositions occur twice each.
> Two distinct subgroups share at most one such reflection, as
> the product of two different reflections would generate both.
> The 15 incidences with pairs thus cover all $\binom62$ pairs.
> Generators in the same subgroup share their reflections.
>
> **⟨2⟩3.** The remaining possible case is a 4-cycle $h$, and
> mirror equivalence still holds after forgetting the projection.
>
> **Proof.** Identity or a single transposition for $h$ would give
> total relative cycle count at least six. For a 4-cycle move its
> fixed letter to zero by rotation. The reflection $j\mapsto-j$
> reverses it unless it is the square of $h$. In that case the
> two possibilities are $h=(1\,2\,4\,3)$ and its inverse.
> Interchanging the first two arc colours gives $(a,1,h)$, or
> $(1,a^{-1},a^{-1}h)$ after relabelling. Conjugate this back
> to $(1,a,h)$ by $j\mapsto1-j$ for the first choice and
> $j\mapsto3-j$ for the inverse, as checked on the five letters.
> A bare odd interchange of arc colours gives the mirror up to
> holomorphic target relabelling, since the holomorphic odd rule
> in P3-TRIPLE ⟨1⟩7 also exchanges the two discs.
>
> **⟨2⟩QED.** The cases in ⟨2⟩1–3 give the unmarked assertion.
> Hence every calibrated scalar in question is real through degree five.

**⟨1⟩4.** There is an elliptic three-point cover of degree six
with nonreal source invariant and passport
$(6),(6),(3,1,1,1)$ up to order.

> **⟨2⟩1.** Choose a nonreal root $t^3=4$. Put
> $$
> \begin{aligned}
> P(x)&=3(t+2)x^2+6tx+3t-2,\qquad A(x)=2x^3+P(x),\\
> Q(x)&=(4x+3t-2)P(x),\qquad y^2=Q(x),\\
> f&=\tfrac12(A(x)+(x+1)y).
> \end{aligned}
> $$
> The smooth compactification has genus one, and $f$ has one zero
> and one pole, each of order six.
>
> **Proof.** The discriminant of the cubic $Q$ is
> $-48(t-1)(3t-2)^6\ne0$. The double cover has four simple branch
> points including infinity. At infinity $x,y$ have poles of orders
> two and three, so $f$ has pole order six and no other poles.
> Since $A^2-4x^6=(x+1)^2Q$, changing the sign of $y$ multiplies
> $f$ with its conjugate under this involution to $x^6$.
> At $x=0$ the two values are zero and $3t-2\ne0$.
>
> **⟨2⟩2.** There is one further ramification point, of order three.
>
> **Proof.** Differentiate the quadratic relation for $f$. With
> $L=(t+2)x+3t-2$ and $u=(t^2-4t)/6$ the identities are
> $$
> \frac{df}{f}=3\frac{y-L}{x}\frac{dx}{y},\qquad
> Q(x)-L^2=12(t+2)x(x-u)^2 .
> $$
> The first follows from $xA'-3A=-3(x+1)L$, the second by expansion
> using $t^3=4$. At $x=u$ both $u$ and
> $L(u)=(-t^2+5t-4)/3$ are nonzero. On the branch $y=L(u)$ the
> differential has a double zero. The defects $5+5+2=12$ exhaust
> Riemann–Hurwitz. The third value is finite and nonzero.
>
> **⟨2⟩3.** The curve cannot be isomorphic to its complex conjugate.
>
> **Proof.** For $Q=ax^3+bx^2+cx+d$ use the invariant
> $256(b^2-3ac)^3/(a^2\operatorname{disc}Q)$. Indeed a holomorphic
> isomorphism of elliptic curves can be adjusted by translation to
> preserve infinity. The pole bases at infinity of orders at most
> two and three are $(1,x)$ and $(1,x,y)$ by Riemann–Roch. Thus
> the new $x$ is affine in $x$, and the new $y$ is a nonzero scalar
> times $y$ since squaring must remove the mixed term. The displayed
> ratio is invariant under affine variable change and overall scaling
> of $Q$, by direct substitution. To test rationality, reduce its
> integral numerator and denominator modulo $t^3-4$ and then modulo
> $11$. They are respectively $4+4t+3t^2$ and $4-3t^2$. The
> coefficient vectors have a nonzero two-column minor modulo $11$
> and hence are not proportional over $\mathbb Q$. Since $t^3-4$
> is irreducible over $\mathbb Q$, the invariant is irrational.
> In this nonreal cubic field any irrational element generates
> the field, so it cannot be real.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 prove the claimed cover and distinguish
> it from its mirror.

**⟨1⟩5.** The word (1) realizes one of the two mirror curves,
and a calibrated nonreal response exists there.

**Proof.** Normalize the two full cycles to be the first two
relatives and take $a(j)=j+1\bmod6$. The product $h$ must be a
3-cycle. If its support triangle on the hexagon has two equal cyclic
gaps, a reflection preserves the support and reverses the 3-cycle
as well as $a$. Such a map has a mirror-symmetric source, excluded
by ⟨1⟩4. The only possible distinct gaps are $1,2,3$.
Up to rotation the supports are $\{0,1,3\}$ and $\{0,1,4\}$.
In either case $a^{-1}h$ must be a 6-cycle, excluding $h(0)=1$.
This leaves $(0\,3\,1)$ and $(0\,4\,1)$, interchanged by mirror
reflection followed by $j\mapsto1-j$. Both occur by reflecting
the constructed cover. P3-BOSON at genus one and rank two gives
linear independence of the two source amplitudes as functions
of target parameters. As they are complex conjugate, one cannot
always be real. The response can be chosen with positive real part
too, by restricting to a small open neighbourhood of a positive
zero-two-form value, using the positive Gaussian sum after Poisson
summation in P3-BOSON (2) and the ordinary torus oscillator factor.

**⟨1⟩QED.** Steps ⟨1⟩1–2 and ⟨1⟩3–5 give the two different
thresholds. Under a common real positive conversion, the sign of
the imaginary part at (1) survives conversion whenever the limiting
value is nonreal.

## Scope

This is the first **possible** orientation signal over the indicated
classes of theories and states. At a fixed already asymmetric theory,
a given small torus can still be real. The six-sheet example needs
nonuniform junction lengths and calibrated access to its cover.
It does not come from an unramified square lift. Knowing that one
sample is nonreal need not identify a general spectrum on its own.
