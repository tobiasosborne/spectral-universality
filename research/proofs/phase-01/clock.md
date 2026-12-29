# P1-CLOCK · A local ground state with a prescribed terminal spin computation

[Register](../../dag.md#p1-clock) · Proposed finite lemma

**Inputs.** An $N$-site line, $N\ge2$, viewed as a ring with one
distinguished inactive link, carries $d$ data qubits per site for a
fixed integer $d\ge1$. There is one extra mobile memory qubit. Fix
a finite instruction alphabet, a finite alphabet of site types and
the following local unitary rules, independent of $N$. An instruction
executes a right-to-left traversal. At each step $p\to p-1$ it
can apply a prescribed unitary to the memory and data at $p,p-1$,
determined by the instruction and types there. At $p=1$ it can
apply a unitary on the memory and site one. Each site has a specified
initial computational basis word and the memory starts in zero.

Supply a spatially programmed string $\mu_1,\dots,\mu_N$ of
instructions. $\mu_1=*$ is a special identity used only there.
The last instruction is an ordinary identity and the desired
computation returns the memory to zero on the specified input.
Pad shorter lists by ordinary identities. The output data vector
is $\Phi$. Program symbols and site types specify the interaction
terms, not free input registers. No result IDs are imported.
The history method is related to
[P1-AGIK](../../glossary.md#p1-agik), §§2–4, and the geometric
bias to [P1-CLN](../../glossary.md#p1-cln), §2.4. The complete
local rules and uniqueness proof for this application follow.

**Output.** There is a fixed finite on-site dimension and a
**finite library** of one-site and nearest-neighbour orthogonal
projectors such that the sum of a bounded number per site has
a unique normalized zero-energy state $\Psi_N$ up to phase.
For every $1\le b\le N$ there exists a normalized clock state
$\chi_b$ with
$$
 \|\Psi_N-\Phi\otimes\chi_b\|\le 2^{1-b}.                        \tag{1}
$$
This state of the extra registers is product outside the final
$b$ sites and has Schmidt rank at most two across a single cut
of that segment. Nevertheless at least $2^{dN}$ levels counted
with multiplicity, including the ground state, lie below
$C N\,4^{-(N-1)(2N+1)}$ for an absolute $C$ depending on the local
rule set. Thus this construction does not preserve a prescribed
low-energy spectrum.

### Local rules

At each site add an independent progress register labelled $D,F,P$
and a second register whose symbols are $l,r$ or a head with phase
$A,B,C$, instruction $\mu$ and the memory qubit. The latter register
is a direct sum of two one-dimensional spaces and one two-dimensional
space per phase and instruction. Use the following diagonal penalties,
one projector per forbidden local pattern.

* The progress string must be $D^{t-1}FP^{N-t}$, $1\le t\le N$.
  Allow only $DD,DF,FP,PP$ and exclude $P$ at the first site
  and $D$ at the last.
* The other string must be $l^{p-1}\text{head}\,r^{N-p}$.
  Allow $ll,l\,\text{head},\text{head}\,r,rr$ and exclude $r$
  at the first site and $l$ at the last.
* At a head site disallow phase $A$ on $D$ and $C$ on $P$.
  On $F$ require its instruction to be the instruction of that
  site, $\mu_t$. Do **not** condition local propagation on this
  last test, except for the explicit advance rule below.
* When the head has label $B,*$, require the data at that site to
  be the specified initial data and the memory to be zero.

For every local forward rule $x\to y$ with unitary $U$ on data and
the moving memory, add the projector with quadratic form
$$
                  \|v_y-2U v_x\|^2/5 .                        \tag{2}
$$
Here $x,y$ specify distinct local clock patterns, with their memory
spaces identified by moving the head. All other clock patterns are
in its kernel. The local matrix $(-2U,I)$ times its adjoint is $5I$,
so this is an orthogonal projector. Its condition on vector
coefficients holds for each exterior configuration. Use identity
on the data and memory unless the rule specifies the programmed
gate. Each move of the head to the right replaces
$(\text{head},r)$ by $(l,\text{head})$ and a move left uses the
reverse filler change. Preserve the instruction and progress string
except at advance.

| Rule | Forward change |
|---|---|
| A move | Move $A$ one site right with progress pair $FP$ or $PP$ |
| Right turn | At $N$ replace $A$ by $B$ |
| B move | Move $B$ one site left on **every** progress pair, applying its programmed unitary |
| Left turn | At one replace $B$ by $C$, applying the last one-site unitary |
| C move | Move $C$ one site right with progress pair $DD$ or $DF$ |
| Advance | On $FP$ at $t,t+1$ move $C,\mu_t$ right to $A,\mu_{t+1}$, replacing $FP$ by $DF$ |

Phase changes at a turn leave the head in place. All motion
rules include both directions through the single projector (2).
For the B move and left turn with label $*$ the gates are identity,
regardless of site. The initial data penalties are separate
projectors, never a restriction on (2).

**⟨1⟩1.** Clock support in any common zero vector lies on one
ordered path with $N(2N+1)$ vertices.

> **⟨2⟩1.** The two string checks force unique $p,t$. A head
> with mismatched instruction $\mu\ne\mu_t$ has zero coefficient
> at any $p$, even away from the frontier.
>
> **Proof.** The adjacent pairs and end restrictions force the
> stated string forms. Fix $t$ and a mismatched instruction.
> For phase $A$ the sites $t,\ldots,N$ are connected by A moves,
> for $B$ all sites are connected and for $C$ the sites
> $1,\ldots,t$ are connected. In each phase the coefficient
> at $p=t$ vanishes by the diagonal penalty. Equation (2) along
> the indicated positions propagates zero in either direction
> by invertibility. It applies also to the edge touching the
> forbidden position. The other positions were already excluded.
>
> **⟨2⟩2.** On the remaining clocks the path at each $t$ is
> $A:t\to N$, then $B:N\to1$, then $C:1\to t$, followed if
> possible by advance to the next $t$.
>
> **Proof.** The movement intervals are exactly those in step 1.
> The end turns connect their endpoints. Only $C$ at $F$ can
> advance, and only $A$ at $F$ with $t>1$ can undo the advance.
> The symbols at both involved sites specify the required
> instructions uniquely. At every vertex the rule list therefore
> joins it only to its path neighbours, with no transition to an
> excluded clock. The count at a fixed $t$ is $(N-t+1)+N+t$.
>
> **⟨2⟩QED.** The two steps establish the path and its size.

**⟨1⟩2.** There is exactly one common ground line, and every
interaction is a member of a fixed finite library.

**Proof.** Index the path by $s=0,\ldots,T$ with
$T=N(2N+1)-1$. Identifying the data plus memory space at each
vertex, its coefficient must be $2^s U_{[s]}v$ with $U_{[s]}$
the product of unitaries up to $s$. All initial $B,*$ visits
have identity evolution, so their penalties force $v$ to be
the specified product of initial data and zero memory, up to
scale. Conversely, these coefficients with zero elsewhere satisfy
every projector since no propagation connects a path vertex to
another clock outside the path. Normalize by
$(\sum_{s=0}^T4^s)^{-1/2}$ for unit $v$. The finite alphabets and
gate table, finite choices of input words and two endpoint types
give a bounded number of fixed projectors per site, independently
of $N$. Positivity and the common kernel prove uniqueness and
frustration freeness.

**⟨1⟩3.** Truncating to the last $b$ path vertices gives (1).

**Proof.** They are all in phase $C$ of the last instruction,
so the data are the fixed output and the memory is zero. The
discarded probability $(4^{T+1-b}-1)/(4^{T+1}-1)$ is at most
$4^{-b}$. The normalized projection changes the vector by at
most $\sqrt2\,2^{-b}$. The frontier is fixed at $N$, and the
head position varies only in the final $b$ sites. To the left
of the head every filler is $l$, and to its right every filler
is $r$. At a cut of this segment, split the sum according to
the side containing the head. In each summand group the opposite
side is a fixed product vector. This gives Schmidt rank at most
two and proves the assertion.

**⟨1⟩4.** There is a $2^{dN}$-dimensional low-energy trial space.

**Proof.** In step 2 allow arbitrary initial data with memory
zero. The normalized history assignment is an isometry, since
each path component is a fixed scalar times a unitary on the
same input space and different clocks are orthogonal. All terms
except initial data checks vanish on the image. Every such check
acts only during the first instruction. Its total history
probability is bounded by
$$
 \frac{4^{2N+1}-1}{4^{N(2N+1)}-1}\le
                  4^{-(N-1)(2N+1)}.
$$
The sum of norms of the data checks is at most a fixed multiple
of $N$. Apply min–max to the whole trial space and enlarge the
constant strictly for the stated upper endpoint.

**⟨1⟩QED.** Steps 1–2 establish locality, existence and uniqueness.
Steps 3–4 quantify approximation and the independent spectral
failure. The near-zero levels come from the cost of checking the
input far from the preferred endpoint. No assertion about a gap
of the unrestricted computation follows from the gap of a
single biased walk.

## Geometry and use

One can include a nonzero interaction across the distinguished
link without changing the construction. For example forbid a pair
of endpoint symbols already individually ruled out by the first
and last diagonal tests. This changes neither the exact histories
nor the trial space. There is no one-site translation invariance
or size-independent spatial program. The result is a lemma about
a class of bounded-range spin Hamiltonians, not an emergence
theorem for their time evolution.
