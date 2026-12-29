# P6-SPIN · Can one fixed local spin interaction implement the constrained path ring?

**Inputs.** An arbitrary [regular path](paths.md) system of P6-PATH.
Use a fixed nonzero site $Y$ containing the tensor unit and generating
$\mathcal C$ by tensor powers. The spin dimension is
$q=\sum_{a,b}\dim P(Y)_{ab}$. Fix a Hermitian $k$-edge matrix $h$
on legal $k$-paths preserving both outer heights, of norm at most $J$.
A word interaction in $\operatorname{End}(Y^k)$ acting through $P$ is
allowed. General height matrices are also allowed. Use one cyclic sum
$S_n$ of its translates on legal closed paths of length $n$, with
$e_n=\min\operatorname{spec} S_n$. This minimum is on **all** closed
paths. It need not agree with the minimum in the unit puncture
unless specified separately.

Fix $L\ge1$ such that there is a path of every length $\ge L$ between
every ordered pair of heights. Such an $L$ exists by ⟨1⟩1. Use
$n>\max(k,L)$, and choose one real
$$
          M>2J k L,\qquad \delta=M-2J k L .
$$
For comparison with a different penalty construction see the pinned
[PR44, §2](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/reconstruction/annular-controls.md#L49-L102).
Here the comparison stays at the same size, with a finite auxiliary
multiplicity. Only (20) of P6-PATH is used.

**Output.** There is an explicit fixed translation-invariant spin
interaction of range at most $\max(k,2)$ on the unconstrained tensor
product. Its cyclic sum $\widetilde S_n$ restricts to $S_n$, the legal
space reduces it, and every illegal sector with $r$ broken seams has
energy at least $e_n+\delta r$. In particular the ground space is
unchanged. For every $t>0$, with $Z_n(t)=\operatorname{Tr}_{\rm legal}
 e^{-tn(S_n-e_n)}$,
$$
 1\le\frac{\operatorname{Tr}_{\rm spin}e^{-tn(\widetilde S_n-e_n)}}
                  {Z_n(t)}
    \le (1+q^L e^{-tn\delta})^n.                                \tag{24}
$$
This preserves fixed-positive-time scaled heat limits and polynomial
upper bounds on their logarithms at small times. The observable
compression on a proper interval has exactly the full endpoint-preserving
height range. This does not make the word subalgebra the whole spin
algebra.

**⟨1⟩1.** There is a uniform finite connector length.

**Proof.** By rigidity some simple $i$ has $b\subset a i$, for instance
take a constituent of $\bar a b$ by reciprocity. It occurs in a power
of $Y$, and hence in every subsequent power since $1\subset Y$.
Take a maximum over the finite list of pairs. Use (20) to read
nonzero multiplicity as existence of a legal edge sequence.

**⟨1⟩2.** Extend each translate of $h$ by zero on paths with any
internal mismatch. Add $M$ times the diagonal projection onto a mismatch
at each adjacent seam. All mismatch projections commute with this
Hamiltonian.

**Proof.** An internal mismatch kills the extended term, which acts
within the orthogonal legal segment. At an outer seam both endpoint
heights are preserved. Other seams have disjoint support. Thus a subset
$F$ of broken seams labels a reducing sector, with exact cost $M|F|$.
The empty sector gives $S_n$.

**⟨1⟩3.** For $r=|F|>0$ the sector has an isometry $V_F$ into legal
paths of the **same** length tensored with a memory of dimension at
most $q^{Lr}$. It intertwines every translated term away from at most
$kLr$ starts.

> **⟨2⟩1.** Mark the $L$ consecutive edges immediately after each
> broken seam. Store the original marked edge symbols in the memory.
> Replace each connected run of marked edges by one fixed legal
> connector between the two exposed heights of the untouched neighbours.
> If the entire ring is marked use any fixed legal closed path.
>
> **Proof.** Every run has length at least $L$. Every broken seam
> meets a marked edge. The other unmarked joins are legal. The untouched
> symbols and the stored ones recover the original basis vector, so
> this basis rule extends to an isometry. The all-marked case uses
> the same injectivity in the memory alone.
>
> **⟨2⟩2.** Any term wholly in unmarked edges is exactly intertwined.
>
> **Proof.** The repairs use only the endpoint heights adjacent to a
> marked run. Any unmarked term incident to that run preserves the
> relevant height. Its matrix entries are therefore identical before
> and after the repair, including on coherent superpositions. Each marked
> edge belongs to at most $k$ starts. There are at most $Lr$ marked edges.
>
> **⟨2⟩QED.** The estimates follow from ⟨2⟩1–2.

**⟨1⟩4.** On sector $F$,
$$
   \widetilde S_n|_F\ \ge\
       V_F^*(S_n\otimes1)V_F+\delta r\,1 .
$$

**Proof.** For each omitted start the two compressed Hermitian terms
can differ by at most $2J$ in norm. Use ⟨1⟩2–3. This also proves the
claimed energy lower bound.

**⟨1⟩5.** Equation (24) holds with
$\log(\operatorname{Tr}_{\rm spin} e^{-tn(\widetilde S_n-e_n)}/Z_n(t))
\le q^L/(e\delta t)$ uniformly in size.

**Proof.** By the min–max principle the ascending eigenvalues at
each index present in $F$ dominate those of $S_n\otimes1$ at the same
index plus $\delta r$. The heat contribution is thus at most
$q^{Lr}e^{-tn\delta r} Z_n(t)$. Sum over the at most $\binom nr$
sectors and include the legal one. Use $\log(1+x)\le x$ and
$\sup_{u>0}u e^{-\delta t u}=1/(e\delta t)$. At fixed $t>0$ the
sharper bound $n q^L e^{-tn\delta}$ tends to zero locally uniformly
in $t$. If $Z_n(t)$ is bounded, the illegal part vanishes even in
trace norm by positivity. No matrix monotonicity of the exponential
is needed.

**⟨1⟩6.** On any proper interval of edges the compression of the spin
unit ball to the legal ring is exactly the represented unit ball of
the height algebra $\bigoplus_{a,b}\operatorname{End}P(X)_{ab}$.

**Proof.** Freeze a complementary path. Both outer heights are now
fixed. Matrix entries of a local spin observable between legal states
are precisely those of its diagonal endpoint blocks on legal segments.
Their norms are bounded by the initial norm and they are independent
of the complementary path. Conversely choose these blocks arbitrarily,
zero on unrepresented ones, and extend by zero on illegal segments.
This preserves the unit ball, reduces the legal space, and realizes
the chosen operation. Products and adjoints of these reducing lifts
compress exactly, including with physical time evolution.

**⟨1⟩QED.** Steps ⟨1⟩1–4 prove the construction and spectral separation,
⟨1⟩5 proves the heat claims and ⟨1⟩6 the local statement. In particular
a fixed bounded interaction with unique uniformly gapped legal ground
has a spin version with gap at least the minimum of the two gap bounds.

## What the penalty does not implement

Products of arbitrary spin lifts can leave the legal sector between
insertions. For two lifts of norm at most one separated by
$e^{-tn(\widetilde S_n-e_n)}$, the omitted intermediate illegal part
costs at most $e^{-tn\delta}$ in norm by ⟨1⟩4. There is no such
suppression at time zero. Even the whole regular ring need not contain
every puncture of the neutral word theory. Claiming the complete
puncture criterion from this spin heat bound would change its domain.
