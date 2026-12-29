# P7-FR · Which poles can occur in the static XXZ product?

**Standing.** Proposed. This and P7-STAT give a derivation of the static
ingredient of the front proof, following Krajnik's freezing and residue
method [P7-KRF](../../glossary.md#p7-krf). The identity is due to the
preprint. No result on the time-dependent scaling limit is used here.

**Inputs.** Use the local auxiliary spin basis, $V(z)$, $d(z)$, $g(z)$,
$G_b(z)$ and $\mathcal W_k$ of [P7-REM](removal.md) ⟨1⟩2 and (5).
Write $\varrho=\operatorname{diag}(\nu,1-\nu)$, $0\le\nu\le1$,
$\Delta>0$ generic, $k\ge1$ fixed. The variables $w_1,\ldots,w_k$ are
bra variables, $z_1,\ldots,z_k$ ket variables, analytically independent.
Use the polynomials of [P7-KRS](../../glossary.md#p7-krs),
$$
 p(a,b)=2\Delta ab-a-b,\quad f(a,b)=1-2\Delta a+ab,\quad
 d_0(a,b)=1-ab,\quad d_1(a,b)=d_0(a,b)+2\Delta p(a,b).
$$
For a list $z$ let $D(z)=\prod_{i<j}f(z_i,z_j)$,
$V_{\rm alt}(z)=\prod_{i<j}(z_j-z_i)$. A generic identity here is
an identity on a nonempty Zariski open set in the rational variables
after removing square roots. The original germ uses $g(0)=-1$.

**Output.** The function
$$
 \frac{D(w)D(z)\mathcal W_k(w,z)}
      {V_{\rm alt}(w)V_{\rm alt}(z)}
 \tag{1}
$$
is separately symmetric, rational, vanishes at infinity in each
individual variable with the others generic, and has possible poles
only on $d_0(w_i,z_j)=0$ and $d_1(w_i,z_j)=0$, simple in each
divisor. The finite construction below also isolates any selected
bra–ket pair before taking its residue.

## Proof

**⟨1⟩1.** There is a commuting family of shifted transfer maps with
a common normalized fixed matrix near the origin.

> **⟨2⟩1.** The unshifted map computes the germ.
>
> **Proof.** On $k$ auxiliary pairs put $U(z)=V^{(k)}(z_k)\cdots
> V^{(1)}(z_1)$, all factors sharing a physical spin $x$.
> For a matrix $X$ with bra rows and ket columns define
> $$
> \mathsf T_{w,z}(X)=\operatorname{tr}_x\!
>   \left[\varrho_x U(w)^T (X\otimes I_x)U(z)\right]
> $$
> with full transpose. Let $S=|s\rangle^{\otimes k}$,
> $M=|-\rangle^{\otimes k}$. The all-singlet entry $S^T X S$ is
> unchanged by singlet transparency. At the origin every factor has
> only singlet output, so the restriction to $S^T X S=0$ vanishes.
> Near the origin that restriction has norm less than one for fixed
> $k$. Iteration starting from $SS^T$ converges to the unique fixed
> matrix $X_k$ with $S^T X_k S=1$. Contracting the finite products
> in P7-REM one physical site at a time from the left gives
> $$
> \mathcal W_k=\frac{M^T X_k M}{\prod_j 2g(w_j)g(z_j)}.
> \tag{2}
> $$
> The limit equals the norm-convergent generating product there.
>
> **⟨2⟩2.** Shifting every ket rapidity by $\xi$ and every bra rapidity
> by $-\xi$ gives commuting transfer maps for all such shifts.
>
> **Proof.** Temporarily take $\Delta=\cosh\eta$, $\sinh\eta\ne0$,
> $z=\sinh(\lambda+\eta)/\sinh\lambda$ and
> $g=\sinh\eta/\sinh\lambda$ near $\lambda=-\eta$.
> With $L$ as in P7-REM, set
> $R(u)=L(\sinh(u+\eta),\sinh u,\sinh\eta)$. Then
> $V=R_{\alpha x}(\lambda+\eta)R_{\beta x}(\lambda)/
> [\sinh\lambda\,\sinh(\lambda+2\eta)]$.
> The two identities needed are
> $$
> R_{12}(u-v)R_{13}(u)R_{23}(v)
> =R_{23}(v)R_{13}(u)R_{12}(u-v),\quad
> R_{\alpha x}(u)^{T_x}=-\sigma^2_\alpha
> R_{\alpha x}(-u-\eta)\sigma^2_\alpha .
> $$
> The second is immediate from the corner and middle entries of $L$.
> For the first the extreme charges are scalar and two-up follows by
> spin flip from one-up. In the one-up basis ordered by the up position,
> $R_{ij}(v)$ is the symmetric middle block on positions $i,j$ and
> $\sinh(v+\eta)$ on the remaining position. Multiplication gives
> equality by $\sinh(a+\eta)\sinh b-\sinh a\sinh(b+\eta)
> =\sinh\eta\sinh(b-a)$ and the addition formula.
>
> In the paired matrix indices the transpose of the linear map is
> $\operatorname{tr}_x[\varrho_x U(w)^{T_x}U(z)]$ on independent
> auxiliary legs. Indeed the coefficient of $X_{ab}$ in output $ij$
> is the spin trace of $U(w)_{ai}^{T_x}U(z)_{bj}$ against $\varrho$.
> Physical transposition reverses the order on the bra leg because
> different auxiliary spins commute. Crossing now replaces every
> bra $R(\lambda_w-\xi+\delta)$ by
> $R(\xi-\lambda_w-\delta-\eta)$ up to a fixed conjugation by
> $\sigma^2$ on that auxiliary spin and a sign. There are $2k$ such
> factors. Thus, up to scalar denominators and a common conjugation,
> the transpose is $\operatorname{tr}_x[\varrho_x M_x(\xi)]$ with
> $M_x$ an ordered product of $R_{jx}(\xi+c_j)$ on distinct legs.
> For two physical spins, use the first identity on each common leg
> to move $R_{xx'}(\xi-\xi')$ through $M_x(\xi)M_{x'}(\xi')$,
> reversing their order. The intertwiner is generically invertible
> and commutes with $\varrho_x\varrho_{x'}$ by charge conservation.
> Tracing both spins proves commutation, extended to regular shifts
> by continuation.
>
> **⟨2⟩QED.** Every regular shifted map preserves the singlet entry.
> Its image of $X_k$ is fixed by the unshifted map by ⟨2⟩2 and
> therefore equals $X_k$ by uniqueness in ⟨2⟩1.

**⟨1⟩2.** The fixed matrix is recovered by exactly $2k$ shifted
columns in any order, and any chosen pair of opposite branches can
be isolated.

**Proof.** Use one shift per variable to send its rapidity to $-\eta$,
thus its spectral argument to zero. Call this operation freezing.
For a subset $I$ let $A_I$ be the product of its freezing maps and
$\Pi_I$ the projection of those indices onto singlets, acting on
rows for bra and columns for ket. Since $V(0)$ has only singlet output,
its map reads only the projected input for that index. Commuting
each such map to act first gives $A_I=A_I\Pi_I$. It follows that
$X_k=A_{\rm all}(SS^T)$ by ⟨1⟩1. At every intermediate cut one may
project the still-to-be-frozen indices onto singlets. Their earlier
vertices drop out by transparency. Thus a column contains only its
freezing vertex and vertices already frozen. For a selected bra and
ket put their columns first. The remaining maps then act on the
tensor product of the two-index fixed matrix $X_1$ with the spectator
singlet projector. The spectator maps involve no other vertex whose
argument depends simultaneously on the selected two parameters.
These statements initially hold at small generic variables, so they
are available for continuation from that domain.

**⟨1⟩3.** The germ $\mathcal W_k$ is rational with at most simple
poles on $d_0,d_1$ for opposite pairs or on either orientation of
$f$ for same-branch pairs. It is $O(1/a)$ as an individual variable
$a$ tends to infinity with the others generic.

**Proof.** For a variable $a$ already frozen and a variable $b$ frozen
now, the active argument $a'$ is given by the addition formulas
$$
\begin{array}{c|ccc}
 &a'&d(a')& g(a')\\ \hline
 \text{same}& (a-b)/f(b,a)&-f(a,b)/f(b,a)&-g(a)g(b)/f(b,a)\\
 \text{opposite}&-p(a,b)/d_0(a,b)&-d_1(a,b)/d_0(a,b)&
                       -g(a)g(b)/d_0(a,b).
\end{array}
$$
Each unordered pair occurs just once by ⟨1⟩2. The entries of $V$
have at most a simple pole at $d(a')=0$ and grow at most linearly
at infinity for generic $\Delta\ne0$. Indeed the numerator in its
two-$L$ formula has degree at most two in $a',g(a')$. Only a physical
spin flip contributes odd degree in $g(a')$. Each line connects
$-$ and $s$ and hence has odd flip parity by charge conservation.
Each column closes with a diagonal spin weight so has even parity.
For each variable the total exponent of its $g$ in the numerator
has parity the sum of its line and column parities. The freezing vertex
itself is counted twice in that sum and has constant argument. Thus
each exponent is odd and positive. Division in (2) leaves nonnegative
even powers, proving rationality and excluding extra denominators.
For $a\to\infty$ the active arguments and their square roots stay
bounded away from poles for generic other variables. The factor
$1/g(a)$ then gives the stated decay.

**⟨1⟩4.** $D(z)\mathcal W_k$ is alternating in $z$ and the analogous
claim holds in $w$.

**Proof.** For adjacent ket pairs with auxiliary spins $\alpha,\beta$
and $\chi,\delta$, put $u=\lambda_1-\lambda_2$. The intertwiner
$$
 \mathscr R=R_{\alpha\delta}(u+\eta)R_{\beta\delta}(u)
             R_{\alpha\chi}(u)R_{\beta\chi}(u-\eta)
$$
satisfies $\mathscr R V^{(1)} V^{(2)}=V^{(2)}V^{(1)}\mathscr R$
by four applications of the three-spin identity in ⟨1⟩1. Its eigenvalue
on $|-,-\rangle$ is
$\sinh(u+2\eta)\sinh^2(u+\eta)\sinh u$.
Its $s,s$ diagonal entry is
$\sinh(u+2\eta)\sinh(u+\eta)\sinh u\,\sinh(u-\eta)$,
by multiplication on the four terms of the two singlets.
The ratio of the latter to the former is
$-f(z_2,z_1)/f(z_1,z_2)$ by the rapidity substitution.

Apply the intertwining identity along the finite chain and take the
outgoing $s,s$ row. Any other row component on the side where
$\mathscr R$ exits at that end requires a triplet propagated on at
least one line for the full length, because singlet input cannot
produce triplet output. Such terms vanish coefficientwise as the left
endpoint recedes by the $O(z)$ triplet block. One may equivalently
use norm convergence at sufficiently small generic arguments.
The incoming $-,-$ column on the other side is an eigenvector.
Division by its generic eigenvalue gives
$f(z_1,z_2)G(z_2)G(z_1)=-f(z_2,z_1)G(z_1)G(z_2)$
with $G=G_{-1}$. This proves alternation after multiplying by $D$,
and transposition proves it in the bra variables.

**⟨1⟩QED.** By ⟨1⟩3–4 multiplying by $D$ removes a possible pole
in one orientation of each same-branch pair. Alternation excludes
the reversed pole as well, and gives divisibility by the Vandermonde
in the rational numerator after the mixed denominators are cleared.
The ratio of $D$ to the Vandermonde has finite generic limit at
infinity in each variable. This proves (1) with the pair isolation
of ⟨1⟩2. These are pole restrictions on the auxiliary spectral
variables, distinct from singularities of a counting determinant.
