# P6-NORMAL · What state does the common cut functor see?

**Inputs.** Use [P6-ALIGN](align.md) on a neutral sequence (17) of
[P6-PATH](paths.md), with the convergent embeddings and strong
recouplings on supports of [P6-CUT](cut.md). Use [P6-FIBER](fiber.md)
to reverse the tensor order on the supplied Hilbert functor by the
ordinary flip. Denote the resulting functor on $\mathcal C$ by $F$,
with values $F(x)=F_x$. On the special site of
[P6-GAPPED](pair-model.md) write
$$
     Y_*=\bigoplus_a a^{\oplus d_a},\quad
     u:1\to Y_*,\quad \Delta=m^*/\sqrt{\mathcal D}:Y_*\to Y_*Y_*
$$
for that construction using $F$. These are finite objects even if the
limiting Schmidt supports are infinite. Set
$f_*=(\Delta\otimes\Delta)\Delta u:1\to Y_*^4$.
Use $X_{i,n}$ for the four consecutive words in the original sequence
and $f_n:1\to X_{1,n}\cdots X_{4,n}$ for its neutral vectors with the
cut immediately before word 1.

**Output.** After isometric embeddings of **individual** spin blocks
$F(X_{i,n})$ into fixed separable spaces, the ordinary spin vectors
$F(f_n)$ converge in norm to
$$
          F(f_*)\otimes\zeta_1\otimes\zeta_2\otimes\zeta_3\otimes\zeta_4,
                                                               \tag{34}
$$
where each unit pair $\zeta_i$ belongs to ancillary factors of words
$i,i+1$ cyclically. Tensor factors in (34) are reordered to the four
words. Here and below a unitary identification of the **limiting**
support can be extended after padding the ambient spaces by unused
dimensions. No unitary choice depending on two physical words
simultaneously is needed.

**⟨1⟩1.** With height-preserving changes of bases the entries of each
column and row of P6-ALIGN have the forms
$$
          U_{i,a}=H_i^-\otimes F(a),\qquad
          V_{i,b}=F(b)^*\otimes H_i^+ ,
          \quad H_i^-=U_{i,1},\quad H_i^+=V_{i,1}.               \tag{35}
$$
The spaces $H_i^\pm$ are spectators in both transport maps. With them
suppressed the column and row maps at $x$ are
$$
 \begin{split}
 L^0_{x,a}: F(a)\otimes F(x)&\to
          \bigoplus_c\operatorname{Hom}(c,x a)\otimes F(c),\\
 R^0_{x,d}: \bigoplus_b F(b)^*\otimes\operatorname{Hom}(d,x b)
       &\to F(x)\otimes F(d)^*,\\
 R^0_{x,d}(\ell\otimes g)&=
        \sqrt{d_b/d_d}\,(1\otimes\ell)F(g).                     \tag{36}
 \end{split}
$$
The first map flips to $F(x)\otimes F(a)$ and takes the inverse of
the decomposition by simple isometries of $x a$. In the second,
a linear map $F(d)\to F(x)$ is identified with a tensor in
$F(x)\otimes F(d)^*$. Use the unitary tensorators of $F$ throughout.

> **⟨2⟩1.** The maps in (36) are unitary and coherent.
>
> **Proof.** The column uses an orthogonal decomposition. For the row,
> taking the Hilbert–Schmidt inner product uses the partial trace over
> $x$ of $g(g')^*$. It is zero between different simple $b$'s and for
> equal $b$ gives $d_d/d_b$ times the scalar $(g')^*g$ on the identity.
> Use P6-GAPPED ⟨1⟩1. Thus the row is isometric and onto since
> $\sum_b d_b\dim\operatorname{Hom}(d,x b)=d_xd_d$ by duality.
> Both maps are natural by postcomposition. For $x\star y=yx$ the
> successive column expansions resolve $y x a$ through $x a$.
> In the row expansion a path $c\to x b$, $d\to y c$ contributes the
> product $\sqrt{d_b/d_c}\sqrt{d_c/d_d}=\sqrt{d_b/d_d}$ and the map
> into $y x b$ composed through $c$. The flip from the reverse functor
> orders the two exposed Hilbert factors as $F(x),F(y)$ before applying
> its tensorator. These are precisely the two-step laws of P6-FIBER.
>
> **⟨2⟩2.** Any column of P6-ALIGN is equivalent to the first form.
>
> **Proof.** Evaluate $L_{i,a}$ at initial height $1$ for each simple
> object $a$. The only summand of $Q(a)$ out of $1$ has final height
> $a$ and multiplicity vector $1_a$. This identifies $U_{i,a}$ as in
> (35). The maps now agree at height $1$ for arbitrary objects by
> naturality with respect to simple isometries. At that height apply
> the two-step law for $a\star x=x a$. The first step is the fixed
> identification at height $1$. The second is the whole column map
> for $x$ at height $a$, so it agrees with (36).
>
> **⟨2⟩3.** Any row of P6-ALIGN is equivalent to the second form.
>
> **Proof.** Evaluate $R_{i,\bar b}$ at final height $1$. Its only
> incoming component is $V_{i,b}\otimes\operatorname{Hom}(1,\bar b b)$.
> Use $R_b/\sqrt{d_b}$ as unit basis in this last space. Comparing
> with (36) gives (35) for the row, leaving $V_{i,1}$ unchanged
> in unit coordinates. Naturality again gives agreement at final
> height $1$ for every object. To determine the row for $x$ at final
> height $d$, append $Q(\bar d)$ using the unit cup from $d$ to $1$.
> The row law for $x\star\bar d=\bar d x$ at final height $1$ starts
> with the desired map and ends with the already fixed unitary for
> $\bar d$ at $1$. Cancel this last map. Appending the cup is isometric,
> so this determines the original component.
>
> **⟨2⟩QED.** The two transports act independently on the two factors
> of $K_i$, so these basis choices can be made together. Steps ⟨2⟩1–3
> prove the normalizations including nonsimple strand multiplicities.

**⟨1⟩2.** For $i=1,2,3$ the join state is the canonical vector (29)
tensored with a unit $\zeta_i\in H_i^+\otimes H_{i+1}^-$.

**Proof.** Use (32) at a simple $x$, keeping its component with incoming
height $1$ and outgoing height $x$ along the intermediate $Q(x)$.
On the left of (32), (36) gives the height-$1$ coefficient of
$\eta_i$ tensored with the arbitrary $z\in F(x)$. On the right the
component of $(R^0_{x,x})^*$ at incoming height $1$ evaluates
$z\otimes\ell$ to $\ell(z)/\sqrt{d_x}$ in the basis $1_x$.
Hence the height-$x$ part of $\eta_i$, read as a matrix on $F(x)$
with ancillary entries, is $\sqrt{d_x}$ times its height-$1$
coefficient times the identity. Normalizing gives exactly (29),
since the sum of the squared weights is $\mathcal D$ before division.
At the fourth join only its height-$1$ component is needed. By the
height law of P6-PATH this has norm $1/\sqrt{\mathcal D}$, so write
it as $\zeta_4/\sqrt{\mathcal D}$ with $\|\zeta_4\|=1$.

**⟨1⟩3.** In the new coordinates the individual transports are just
$S^{Y_*}_x$ of P6-PATH on the special site (28a), with the two
ancillary factors unchanged.

**Proof.** At initial height $a$, a simple tensor in $P(Y_*)Q(x)$
has $f:b\to a Y_*$ and $g:d\to x b$. On the combined arrow
$(1_x\otimes f)g$, apply $F$, contract the last factor by $\tau$
of P6-GAPPED and divide by $\sqrt{d_d}$. This gives
$\sqrt{d_b/d_d}(1\otimes M_f)F(g)$.
The row in (36) acts on the dual index of $M_f$ to give this matrix,
and the column resolves its $F(x)\otimes F(a)$ output into simple
components. The resulting matrices are exactly (28a) for the arrows
on the other side of (20). This proves the claimed transport equality.

**⟨1⟩4.** There is an isometry of each finite spin block into a fixed
space, using only the initial-height-$1$ row of the corresponding
embedded path matrix. It carries the neutral amplitude at the unit
seam to the spin tensor by a formula continuous on the limiting supports.

> **⟨2⟩1.** Use
> $$
>  F(X_{i,n})\simeq
>      \bigoplus_b P(X_{i,n})_{1b}\otimes F(b)                   \tag{37}
> $$
> through the maps $h\otimes v\mapsto F(h)v$ before embedding the
> first factors in their fixed ambient spaces.
>
> **Proof.** This is the unitary simple-object decomposition. No
> decomposition of two consecutive spin sites is used for the embedding.
>
> **⟨2⟩2.** For an individual edge vector $w:b\to a X_{i,n}$, the map
> $F(w):F(b)\to F(a)\otimes F(X_{i,n})$ in (37) is obtained from
> the inverse recoupling $(S^{X_{i,n}}_a)^*$ at initial height $1$.
>
> **Proof.** Its input is $1_a\otimes w$ in the $Q(a)P(X_{i,n})$
> decomposition. Its output is a sum of $h\otimes g$ with
> $h:l\to X_{i,n}$ and $g:b\to a l$.
> Thus $w=\sum(1_a\otimes h)g$. Replace $g$ by the fixed matrix
> $F(g)$ and put $h$ in the first factor of (37). This gives exactly
> $F(w)$ in these coordinates.
>
> **⟨2⟩3.** The linear transformation taking a four-edge path vector
> of initial and final height $1$ to the product spin tensor converges
> on the limiting support of each edge.
>
> **Proof.** Apply ⟨2⟩2 to the four edges and contract the consecutive
> height indices $F(b)$ from the right, with both outer indices equal
> to the tensor unit. Both endpoints being $1$, this is exactly
> application of $F$ to the composite morphism. The inverse recouplings
> converge strongly on the respective limiting supports by P6-CUT
> ⟨1⟩4 and the simultaneous extraction of P6-ALIGN. The remaining
> contractions involve only a fixed finite set of finite-dimensional
> spaces. Their norms are bounded independently of $n$: expand the
> contraction in finitely many height matrix indices, with identity
> on all infinite multiplicity spaces. Thus convergence holds first
> on finite sums of elementary edge tensors, then on their closure.
> Here the finite recouplings are extended by zero as in P6-CUT.
> For convergent input vectors the extra error is bounded by the same
> uniform norm bound times their norm difference.
>
> **⟨2⟩QED.** The normalized vector at the unit seam is
> $\sqrt{\mathcal D}$ times the projection of (17) to height $1$.
> It is just the path expansion of $f_n:1\to\prod_i X_{i,n}$.
> Steps ⟨2⟩1–3 therefore give the spin tensor $F(f_n)$ and its limit.
> Products of the four limiting supports contain this projected limit,
> because the endpoint projections preserve each single-block support.

**⟨1⟩5.** The limit just computed is (34).

**Proof.** By ⟨1⟩2 the three internal joins are the special pairs
(29) with the indicated ancillary vectors. The normalized unit-seam
projection at the fourth join leaves $\zeta_4$ and the scalar
height-$1$ matrix unit. By P6-GAPPED ⟨1⟩5 this is precisely the
unit-seam expansion of $f_*$, times the four ancillary vectors.
By ⟨1⟩3–4 the readout on the limiting supports uses the special-site
recouplings and identity on the ancillary factors. In particular at
height $1$, (37) identifies the limiting spin support with
$H_i^-\otimes F(Y_*)\otimes H_i^+$ up to reordering. Applying the same
formula to the special-site paths gives $F(f_*)$.

**⟨1⟩QED.** The independent embeddings in ⟨1⟩4 and identification in
⟨1⟩5 prove (34). The step at the remaining seam uses just one height
component, so no unproved cyclic trivialization of the functor has
entered the conclusion.
