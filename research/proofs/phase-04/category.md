# P4-CATEGORY · Which tensor order and which category are recovered?

**Inputs.** Let $\mathcal E$ be the oriented braided fusion category
identified on the observable side, with braiding $c_{X,Y}$. Take
the represented algebra $Q$ of [P4-CHANNEL](channels.md) from its
complex product measurements or by computing (45) inside an identified
inclusion. Test that it is connected, braided commutative and separable.
This means $\operatorname{Hom}(1,Q)=\mathbb C u$, $m c_{Q,Q}=m$
and $m$ has a $Q$-bimodule splitting. Work over $\mathbb C$ in the
finite semisimple setting. Suppress unitary coherence maps. The
convention is the minus choice of [P4-DMNO](../../glossary.md#p4-dmno)
(16), as in [P4-PR8](../../glossary.md#p4-pr8) D4–D5.

For identification with a particular target $\mathcal C$, require a
dominant strong central tensor functor $F:\mathcal E\to\mathcal C$
whose lift to the centre is braided. Thus $FX$ has half-braiding
$e^X_T:FX\otimes T\to T\otimes FX$ with every object of $\mathcal C$,
natural also for arrows of $\mathcal C$, and
$F(c_{X,Y})=e^X_{FY}$. Dominance means every simple is a summand
of some $FX$. Require a natural identification
$$
 \gamma_X:\mathcal F(X)\longrightarrow
              \operatorname{Hom}_{\mathcal C}(FX,1)              \tag{54}
$$
that preserves the measured **unit and ordered product**, with the
ordinary tensor of arrows on the right. It suffices to check this on
the simple bases, unit and resolving arrows of (46)–(48). This is
the substantive extra identification when the desired target is a
microscopic category. Equality of spectra or abstract centres does
not supply it.

**Output.** The reconstructed target is the category $\mathcal E_Q$
of right modules with left action on a right module $M$ given by
$r_M c_{M,Q}^{-1}$, with this tensor order. Its monoidal equivalence
class is determined by the marked inclusion up to oriented braided
identification. Under (54) it is monoidally equivalent to
$\mathcal C$ in the **original** order. Without (54) the module
construction still specifies the category of the measured algebra,
without an identification with an arbitrary proposed input.

**⟨1⟩1.** There is an arrow $\epsilon:FQ\to1$ giving natural
bijections
$$
 \operatorname{Hom}_{\mathcal E}(X,Q)
       \longrightarrow\operatorname{Hom}_{\mathcal C}(FX,1),
          \qquad f\longmapsto\epsilon F(f)
$$
and $\epsilon F(u)=1$, $\epsilon F(m)=\epsilon\otimes\epsilon$.

**Proof.** Compose the inverse representing isomorphism of P4-CHANNEL
⟨1⟩4 with (54) and evaluate it on $1_Q$ to obtain $\epsilon$.
Naturality gives the displayed formula. Apply preservation of the
unit and product to $u$ and to the pair $1_Q,1_Q$. Conversely
identification on simple input bases extends using the finite
isometry resolutions in P4-CHANNEL ⟨1⟩3. This explains why the
tensor comparison in (54) cannot be dropped.

**⟨1⟩2.** On free right modules define $XQ\mapsto FX$ and for a
module map with restriction $a:X\to YQ$ to the generators, use
$\widehat a=(1_{FY}\otimes\epsilon)F(a)$. This is a fully faithful
functor.

**Proof.** A right-module map is recovered from $a$ by applying
$m$ to the last two factors after $a\otimes1_Q$. The successive
bijections on arrow spaces are
$$
 \operatorname{Hom}(X,YQ)\simeq
 \operatorname{Hom}(Y^\vee X,Q)\simeq
 \operatorname{Hom}(F(Y^\vee)FX,1)\simeq
 \operatorname{Hom}(FX,FY).
$$
Use rigid evaluation, ⟨1⟩1, and rigidity downstairs. The composites
of bends cancel by the conjugate equations and give exactly
$\widehat a$. On composing two free maps a single multiplication is
inserted between their $Q$ outputs. Applying $\epsilon F(m)$ to
that multiplication gives the two separate $\epsilon$'s by ⟨1⟩1,
hence ordinary composition. The unit identity there gives preservation
of identities.

**⟨1⟩3.** This functor is monoidal on free modules, with no reversal.

**Proof.** The canonical isomorphism from $XQ\otimes_Q^-YQ$
to $XYQ$ is induced by
$$
     (1_{XY}\otimes m)(1_X\otimes c_{Y,Q}^{-1}\otimes1_Q).
$$
Indeed the prescribed left action on $YQ$ has this form after using
the hexagon and $m c_{Q,Q}^{-1}=m$. The map is balanced by associativity,
and inserting $u$ at the first free $Q$ gives the inverse on the
quotient by balancing. Coherence follows on generators with inserted
units, which generate the free right modules. For arrows
$a:X\to X'Q,\ b:Y\to Y'Q$, tensoring their free extensions on generators
first crosses the $Q$ of $a$ past $Y'$ and then multiplies the two
$Q$'s. After applying $F$ and $\epsilon$, use
$$
 (1_{FY'}\otimes\epsilon)\,F(c_{Y',Q}^{-1})
       =\epsilon\otimes1_{FY'} .
$$
This is naturality of the **inverse** half-braiding at the possibly
noncentral downward arrow $\epsilon$. Together with ⟨1⟩1 this
gives $\widehat a\otimes\widehat b$ in that order. Simply using
naturality of the braiding in $\mathcal E$ at $\epsilon$ would be
unjustified, since $\epsilon$ lives in $\mathcal C$.

**⟨1⟩4.** Passing to summands gives the asserted equivalence.

**Proof.** Let $s:Q\to QQ$ split $m$ as a bimodule map.
For a right module the action $r_M:MQ\to M$ has the module section
$(r_M\otimes1_Q)(1_M\otimes su)$. Its right-linearity uses
$(m\otimes1)(1\otimes su)=(1\otimes m)(su\otimes1)$, a consequence
of bimodularity. Its composite with the action is identity by
$m s=1$. Thus every module is a retract of a free one. The target
is idempotent complete and every simple is in the summand closure
of the image by dominance. Extend the equivalence on free modules
to their additive idempotent completions by splitting the transported
idempotents. Tensor products of the splittings transport by ⟨1⟩3.
The inverse construction and uniqueness up to monoidal isomorphism
follow by restricting the inverse arrow bijections to the corners.

**⟨1⟩QED.** The measurements of P4-CHANNEL fix the algebra in its
oriented category. A braided equivalence transporting that algebra
transports right actions and the displayed balancing, hence also the
module category. Steps ⟨1⟩1–4 prove the target identification under
(54). The orientation enters in ⟨1⟩3. The output claimed here is
monoidal equivalence. There is no assertion of a preferred tensorator,
a concrete site or a physical boundary fixed point.
