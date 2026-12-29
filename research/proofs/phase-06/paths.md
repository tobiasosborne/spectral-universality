# P6-PATH · Which spin marginal represents a neutral fusion path?

**Inputs.** An arbitrary unitary fusion category $\mathcal C$ with its
standard positive spherical trace. Use representatives $a,b,i,\ldots$
of simples, dimensions $d_a$ and $\mathcal D=\sum_a d_a^2$.
Use standard duality arrows $R_i:1\to\bar i\,i$ and
$\bar R_i:1\to i\,\bar i$ with squared norms $d_i$ and the conjugate
equations. Suppress unitary associators by coherence. For a simple
domain the inner product in a multiplicity space is $f^*g$ read as
a scalar. All subsequent Hilbert-space traces are ordinary.

Use the orientation of the pinned
[annulus conventions, §1](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/annulus-lattice.md#L9-L24)
and [L3, §§1–2](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/tube-paths.md#L9-L37).
We prove the neutral formula directly. No puncture theorem or choice of
critical interaction is imported.

A Hilbert matrix has Hilbert spaces as entries indexed by two simple
labels, and product $(P Q)_{ac}=\bigoplus_b P_{ab}\otimes Q_{bc}$.
Write
$$
  P(X)_{ab}=\operatorname{Hom}(b,a X),\qquad
  Q(x)_{ab}=\operatorname{Hom}(b,x a).
$$
A word of site objects has a physical path basis, with a spin at each
site storing the edge $(a,b,\gamma)$ for an orthonormal basis element
$\gamma\in P(Y)_{ab}$ at that site $Y$. The legal subspace has consecutive
heights matching, including the last to the first. Fix a unit vector
$f:1\to XZ$ on a ring cut into two nonempty words $X,Z$. Use this
**neutral** embedding at the starting seam in path coordinates:
$$
     \Psi(f)_a=\frac{d_a}{\sqrt{\mathcal D}}\,(1_a\otimes f)
                 \ \in P(XZ)_{aa}.                              \tag{17}
$$
This coefficient uses the ordinary orthonormal path basis. With
categorical trace norm on the simple source $a$ the prefactor instead
reads $\sqrt{d_a/\mathcal D}$.

**Output.** The state is isometric and has the same form at every cut
with the cyclically bent neutral vector. For an orthogonal decomposition
$$
 f=\sum_{i,k}\sqrt{t_{ik}}\,(u_{ik}\otimes v_{ik})
             \frac{\bar R_i}{\sqrt{d_i}},\qquad
 \sum_{i,k}t_{ik}=1,\quad t_{ik}>0,                               \tag{18}
$$
where $u_{ik}:i\to X,\ v_{ik}:\bar i\to Z$ are isometric orthonormal
families, its ordinary $X$ marginal is block diagonal and
$$
 \rho^X_{ab}=\frac{d_a d_b}{\mathcal D}\,P(B_X)_{ab},\qquad
 B_X=\sum_{i,k}\frac{t_{ik}}{d_i}u_{ik}u_{ik}^* .                 \tag{19}
$$
Here $P$ acts on morphisms by postcomposition after the left identity.
In particular the height at every cut has probabilities $d_a^2/\mathcal D$.
The scaled marginal in (19) intertwines **all** left recouplings. This
last feature retains the associator as well as fusion multiplicities.

**⟨1⟩1.** There are natural unitary identifications
$$
 P(X)P(Z)=P(XZ),\quad Q(x)Q(y)=Q(yx),\quad
 S^X_x:P(X)Q(x)\longrightarrow Q(x)P(X).
 \tag{20}
$$

**Proof.** For the first take $g:b\to a X$ and $h:c\to b Z$ to
$(g\otimes1_Z)h$. Orthogonality follows by adjoints. Completeness
follows by resolving $1_{aX}$ into simple isometries. For the second,
compose into $y x a$ by the same rule with multiplication on the left.
For the third both decompositions are the space
$\operatorname{Hom}(c,x a X)$, via $(1_x\otimes g)h$ on the first
side and $(g'\otimes1_X)h'$ on the second. Changing between the two
decompositions is unitary. In particular
$$
 S^{XZ}_x=(S^X_x\,1_{P(Z)})(1_{P(X)} S^Z_x),\qquad
 S^X_{yx}=(1_{Q(x)}S^X_y)(S^X_x\,1_{Q(y)}).                     \tag{21}
$$
Juxtaposition inside each parenthesis denotes Hilbert matrix product
of maps. Both sides merely reassociate and resolve the same simple
isometries in $\operatorname{Hom}(c,x a X Z)$ and
$\operatorname{Hom}(c,y x a X)$ respectively. This proof includes
the tensorators in (20) for nonskeletal choices. Thus $Q$ is a
unitary tensor functor on the category with tensor order reversed.

**⟨1⟩2.** Formula (17) is isometric and (18) always exists.

**Proof.** The sector $a$ contributes squared norm $d_a^2/\mathcal D$.
To get (18) resolve both words into simples. The unit occurs in
$i j$ precisely for $j$ dual to $i$, with the indicated normalized
vector. Take a singular value decomposition in the two multiplicity
spaces for each $i$, absorbing the right conjugation into $v_{ik}$.

**⟨1⟩3.** For an orthonormal basis of $\gamma:b\to a i$, the arrows
$$
  \gamma^\natural=\sqrt{d_a/d_b}\,(\gamma^*\otimes1_{\bar i})
                                     (1_a\otimes\bar R_i)
       :a\to b\bar i
$$
are an orthonormal basis, conjugate linear in the original arrows.

**Proof.** The spherical trace of
$(\gamma^\natural)^*{\gamma'}^\natural$ is $d_a/d_b$ times
the trace of $\gamma{\gamma'}^*$ on $a i$ by the partial trace rule.
This equals $d_a$ times the scalar $(\gamma')^*\gamma$.
Divide by $d_a$ for the Hilbert inner product. The inverse bends with
$R_i$ and the reciprocal square root. The conjugate equations cancel
the bends. This uses the dual pair as chosen and does not identify
the two cups on a self-dual simple.

**⟨1⟩4.** In the tensor product of the two words, (17) has Schmidt
pairs, indexed by $a,b,i,k,\gamma$,
$$
  (1_a\otimes u_{ik})\gamma\quad\text{and}\quad
  (1_b\otimes v_{ik})\gamma^\natural,\qquad
  \text{weight }\frac{d_a d_b t_{ik}}{\mathcal D d_i}.            \tag{22}
$$

**Proof.** Expand (18) in (17) and resolve $1_{a i}$ by all $\gamma$.
The recoupling in ⟨1⟩1 gives the displayed pair with coefficient
$(d_a/\sqrt{\mathcal D})\sqrt{t_{ik}/d_i}\sqrt{d_b/d_a}$.
Each side is orthonormal by ⟨1⟩2–3 and endpoint orthogonality.
Exchanging the words uses $(v_{ik}\otimes u_{ik})R_i/\sqrt{d_i}$
in (18). The inverse bend of ⟨1⟩3 exchanges the two basis arrows, so
the same physical vector has (17) at the new cut. The exchanged
neutral vector also has norm one. The argument works at any cut.

**⟨1⟩5.** Equation (19) holds, and
$$
        S^X_x\,(P(B_X)\,1_{Q(x)})
         =(1_{Q(x)}P(B_X))\,S^X_x .                             \tag{23}
$$

**Proof.** Trace out the second word in (22). Resolving the sum over
$\gamma$ gives the orthogonal projection onto the copy of $i$ inside
$X$ selected by $u_{ik}$, with the displayed weight. This is (19).
Equation (23) is naturality of (20) for the morphism $B_X$.

**⟨1⟩QED.** The identities and cut law follow from ⟨1⟩1–5. The first
height law in ⟨1⟩2 holds at every seam by ⟨1⟩4.

## Replica convention for these paths

With this explicit spin embedding, [replica](../../glossary.md#replica)
applies before restricting any observable. At a junction $JK$ let
$a_i$ be the common ket height in copy $i$. Bra legality requires
$a_{g_J(j)}=a_{g_K(j)}$ for every $j$. Thus the heights are summed
once per orbit of $g_K g_J^{-1}$ on ket indices, and all internal
edge indices use the usual contraction. This follows by applying the
definition to the embedded vector, whose illegal coefficients are zero.
There is no independent choice of a height on each side of a cut.
Independent basis changes in the one-edge multiplicity spaces are
on-site unitaries and preserve this experiment. Choosing another
embedding that adds entangled boundary states would require a new
comparison.
