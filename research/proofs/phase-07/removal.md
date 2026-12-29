# P7-REM · Can one retain both configurations in the removal expansion?

**Standing.** Proposed. This module lifts an inclusion–exclusion calculation
from probabilities to trace-class operators. It uses the elementary folded
vertex of [Krajnik](../../glossary.md#p7-krv), (3.1)–(3.21), (3.29)–(3.39).
We give the local verification and specify domains for the time evolution
below. No infinite-volume boundedness of an extended annihilator is assumed.
There are no imported result IDs.

**Inputs.** Use [P7-wall](../../glossary.md#p7-wall) with $0\le\nu\le1$,
$\Delta\ge0$, fixed $t\ge0$ and integer $x$. Charge counts up spins. First
fill $[-M,-1]$ independently with probability $\nu$ in an otherwise empty
infinite line, then take $M\to\infty$ at fixed $x,t,\Delta$. Let
$\mathcal H_q(x)$ have orthonormal basis the decreasing $q$-tuples
$X=(X_1>\cdots>X_q\ge x)$, with the empty tuple for $q=0$.
Rows below are ket indices. For $m\ge0$ append $Y=(x\le Y_1\le\cdots
\le Y_m)$ to the tuple. Write $k=q+m$, $P=(X,Y)$, $P'=(X',Y)$.

**Output.** The physical tail state exists in trace norm on
$\bigoplus_q\mathcal H_q(x)$ and is block diagonal. Its unnormalized block
$\rho_{t,q}$ has for every integer $r\ge1$ a finite expansion
$$
 \rho_{t,q}=\sum_{m=0}^{r-1}(-1)^m C_{q,m}+(-1)^r E_{q,r},
 \qquad 0\le E_{q,r}\le C_{q,r}.
 \tag{1}
$$
All $C_{q,m}$ are positive trace class. In terms of the static analytic
germ $\mathcal W_k$ specified in step ⟨1⟩5 their entries are
$$
\begin{aligned}
 C_{q,m}(X,X')&=\sum_Y \mathcal B_t(P,P'),\\
 \mathcal B_t(P,P')
 &=\oint\!\cdots\!\oint\mathcal W_k(w,z)
   \prod_{j=1}^k
     w_j^{P'_j} z_j^{P_j}
     e^{2it(w_j+w_j^{-1}-z_j-z_j^{-1})}
     \frac{dw_j\,dz_j}{(2\pi i)^2}.
\end{aligned}
\tag{2}
$$
Use small positively oriented circles centered at zero, no extra factors
$1/w_j$ or $1/z_j$. Empty products give one. No $q,m,t$-uniform estimate
or infinite alternating expansion is asserted here.

## Proof

**⟨1⟩1.** The stated tail limit exists at fixed time.

**Proof.** On finite configurations subtract the all-down bond energy
$\Delta$ from each bond of the Hamiltonian. This defines a bounded
self-adjoint Hamiltonian on each fixed particle sector. Both the absolute
row and column sums are bounded by a constant times the particle number
since only unlike neighbors contribute. Write it as $H$ here. The finite
segment Hamiltonians converge strongly on each such sector by density and
these bounds, and so do their unitaries at fixed time. For a local
observable on $d$ consecutive sites, the norm of the $j$th iterated
commutator in a finite segment is at most
$(2b)^j(d+1)\cdots(d+j)$ times its norm, where $b$ bounds one bond.
Indeed each nonzero next bond meets the current interval, extending it by
at most one site along each term of the expansion. Thus at
$2b|t|<1$ the series is uniformly convergent and each coefficient
stabilizes as segments exhaust the line. The isometric limit extends to
the norm closure of local observables. Iterating small times gives the
same norm limit at every fixed time by the isometry bound. Product-state
expectations therefore converge as $M\to\infty$ on every fixed finite
interval, in particular on all its matrix units.

For a normalized initial vector with every particle left of zero let
$Q_j$ project onto at least one particle in $[j,\infty)$. Only the hop
over the bond $(j-1,j)$ can enter this space from its complement.
Duhamel with diagonal blocks relative to $Q_j$ gives
$\|Q_j\psi(t)\|\le2\int_0^t\|Q_{j-1}\psi(u)\|\,du$ for $j\ge0$.
Hence $\|Q_j\psi(t)\|\le(2t)^{j+1}/(j+1)!$, uniformly in the initial
particle count. Replacing the tail from $j$ by vacuum after tracing it
out costs at most $2\|Q_j\psi(t)\|+2\|Q_j\psi(t)\|^2$ in trace norm,
by expanding the two orthogonal components and using contractivity on
Hermitian differences. Average the bound over the initial mixture.
Finite interval convergence and this uniform tail estimate prove the
claim. Global number conservation at every finite $M$ gives block
diagonality also in the limit.

**⟨1⟩2.** There are operators $a_p$ on finite configurations lowering
particle number by one, supported from $p$ to the right, with
$$
 \Pi_p a_p=\Pi_p\sigma^-_p,\qquad
 [H,a_p]=-2(a_{p-1}+a_{p+1}-2\Delta a_p),
 \qquad \Pi_p=1-Q_p .
 \tag{3}
$$
For each sufficiently small $0<\delta<1$ they map the space of
configurations empty above $b$ to itself with norm at most
$C_\delta\delta^{p-b}$ when $p\le b$, and vanish there for $p>b$.

> **⟨2⟩1.** Construct the finite-endpoint generating series.
>
> **Proof.** Let $L(a,b,c)$ have corner diagonal entries $a$ and middle
> block $\left(\begin{smallmatrix}b&c\\c&b\end{smallmatrix}\right)$ in
> the spin basis $\uparrow\uparrow,\uparrow\downarrow,\downarrow\uparrow,
> \downarrow\downarrow$. Put $d=2\Delta z-1$, $g=-\sqrt{1-2\Delta z+z^2}$
> with $g(0)=-1$. Use auxiliary spins $\alpha,\beta$, with basis
> $+,0,-,s$ given by up-up, symmetric mixed, down-down and
> $(\downarrow\uparrow-\uparrow\downarrow)/\sqrt2$. Set
> $V_j=L_{\alpha j}(d,z,g)L_{\beta j}(z,1,g)/d$. In this basis direct
> multiplication gives
> $$
> V_j=\begin{pmatrix}T_j&0\\
> \sqrt2g S_j+\langle0|(1-T_j)&1\end{pmatrix},\quad
> T_j=\frac z d
> \begin{pmatrix}
> 1-n_j+dn_j&\sqrt2g\sigma^-_j&0\\
> \sqrt2g\Delta\sigma^+_j&z&\sqrt2g\Delta\sigma^-_j\\
> 0&\sqrt2g\sigma^+_j&d(1-n_j)+n_j
> \end{pmatrix},
> \quad S_j=(\sigma^+_j/d,\sqrt2g n_j/d,\sigma^-_j).
> $$
> Here $n_j$ projects onto spin up. The finite product
> $\langle s|V_a\cdots V_b|-\rangle/(\sqrt2 g)$ has a norm limit
> $G_b(z)=\sum_{j\le b}S_jT_{j+1}\cdots T_b|-\rangle$ near zero.
> Indeed the extra terms telescope to
> $-\langle0|T_a\cdots T_b|-\rangle/(\sqrt2g)$ and
> $\|T_j\|\le C|z|$. This also proves a uniform norm bound for $G_b$ on
> small circles. Its Taylor coefficient $[z^{b-p}]G_b$ uses only $[p,b]$.
> It lowers charge by one by conservation through each $L$.
>
> **⟨2⟩2.** These coefficients stabilize on the stated subspaces.
>
> **Proof.** An incoming down spin at $b$ with auxiliary $-$ propagates
> through $V_b$ unchanged with scalar $z$. Consequently increasing the
> right endpoint through vacuum leaves the coefficient unchanged. Define
> $a_p$ using any endpoint beyond all particles and at least $p$.
> Cauchy's bound from ⟨2⟩1 gives the claimed norm. In the all-down output
> row, $\langle\downarrow|S_j=(0,0,\langle\uparrow|)$ and
> $\langle-|\langle\downarrow|T_j=z\langle-|\langle\downarrow|$.
> Thus only the input with one particle at $p$ gives a nonzero vacuum
> row in the coefficient on $[p,b]$, with value one. This proves the
> first identity of (3).
>
> **⟨2⟩3.** The local commutator telescopes.
>
> **Proof.** With $h$ the physical bond of P7-wall, the matrix identity
> $$
> [h_{j,j+1},V_j V_{j+1}]
> =2g^2(V'_jV_{j+1}-V_jV'_{j+1})
> $$
> follows by multiplication using $gg'=z-\Delta$. Equivalently this is
> (3.34) of P7-KRV. For a direct check on each auxiliary factor put
> $U=L(d,z,g)$ or $L(z,1,g)$ on one auxiliary spin. Both satisfy the
> same identity with $U$ replacing $V$. On the one-up space ordered by
> the up position (auxiliary, $j$, $j+1$), the two $U$ matrices for
> $U=L(a,b,g)$ are
> $\left(\begin{smallmatrix}b&g&0\\g&b&0\\0&0&a\end{smallmatrix}\right)$
> and $\left(\begin{smallmatrix}b&0&g\\0&a&0\\g&0&b\end{smallmatrix}\right)$,
> and $h$ has first entry $\Delta$ and remaining block
> $\left(\begin{smallmatrix}-\Delta&2\\2&-\Delta\end{smallmatrix}\right)$.
> Substitution gives the identity, spin flip gives two-up, and the
> extreme charges give zero. Group the two copies of each auxiliary
> factor at neighboring sites, use the product rule and commute
> disjoint factors back. The derivative of the scalar normalization
> cancels. Summing over bonds leaves only the first and last derivatives.
> The left derivative vanishes at fixed Taylor order as $a\to-\infty$,
> since it kills the singlet and requires a full string of $T$'s to
> its right. At $b$ in vacuum the derivative of the scalar $z$ replaces
> it by one. The commutator of the generating series with $H$ in the
> order $[H,G_b]$ on this input is $-2g^2G_b/z$, using an endpoint
> strictly to the right of all particles. Taking the coefficient with
> $b>p$ gives (3). Bonds outside the endpoints make no contribution
> on the chosen input at this fixed order by support and vacuum.
>
> **⟨2⟩QED.** The construction, norm estimate and both identities follow
> from ⟨2⟩1–3.

**⟨1⟩3.** Products $A_P=a_{P_k}\cdots a_{P_1}$ have the projected
propagation formula
$$
 e^{itH} A_P e^{-itH}\Pi_0
 =\oint\!\cdots\!\oint
 \left(\prod_j z_j^{P_j}e^{-2it(z_j+z_j^{-1}-2\Delta)}
                    \frac{dz_j}{2\pi i}\right)
 G_{-1}(z_k)\cdots G_{-1}(z_1)\Pi_0
 \tag{4}
$$
on every fixed finite particle sector.

**Proof.** Start on the range of $\Pi_0$. The $l$th power of $H$ can
move the rightmost particle at most $l$ sites. The product norm on such
vectors is bounded by $C_\delta^k\delta^{\sum P_j-k(l-1)}$ using ⟨1⟩2,
also when a factor vanishes. Hence the double exponential series on the
left converges absolutely for each fixed particle count, including after
applying $A_P$ termwise. One may define the product on these evolved
vectors by truncating the rightmost position since the same bound times
the factorial series tail tends to zero. Grouping by total degree gives
the iterated commutators, also valid on finite configurations for the
lowered particle sector on the output. By (3) and the product rule each
commutator acts as the sum of independent scalar difference operators
in the entries of $P$. They commute even at repeated entries. At $t=0$
(4) is coefficient extraction, since each factor preserves the initially
empty half-line and $z_j^{P_j}$ selects degree $-1-P_j$. At each higher
Taylor order, shifting $P_j$ multiplies the integrand by $z_j^{\pm1}$,
giving precisely the exponential shown. Both sides are entire in time
on these input sectors.

**⟨1⟩4.** For finite $M$, (1) holds with
$C_{q,m}(X,X')=\sum_Y\langle A_{P'}^\dagger A_P\rangle_t$ and with the
insertion of $\Pi_{Y_m}$ between the factors for $E_{q,m}$ when $m>0$.
Here brackets mean the sesquilinear form on the evolved initial mixture.

**Proof.** The product $\Pi_x a_{X_q}\cdots a_{X_1}$ is the spin map
$\lvert\emptyset\rangle\langle X\rvert$ on the tail, tensored with identity
on the left. Indeed insert successive $\Pi_{X_j}$ immediately after each
removal, starting at the left of the product. By (3) each projected
removal demands that the selected particle was rightmost, and its
right vacuum permits insertion of the next projector. This also handles
the empty tuple. Its squared form with independent rows and columns
is precisely the density matrix block. For any cut $v$,
$$
 1=\Pi_v+\sum_{y\ge v}a_y^\dagger\Pi_y a_y
$$
as forms, since the summands are the mutually orthogonal rightmost
events by (3). Iterating inside this block first with $v=x$ and then
$v=Y_m$ gives (1), including weak ordering and the alternating sign.
The form order follows by testing arbitrary finite linear combinations
of the ket removals at the same $Y$. The identities extend from finite
configurations to the evolved vectors by the truncation in ⟨1⟩3, or by
the bounded projected rightmost maps and the orthogonal sum. In particular
$C_{q,m}$ and $E_{q,m}$ are Gram matrices in the ket-row convention.

**⟨1⟩5.** The thermodynamic limit of the unprojected forms is (2) with
$$
 \mathcal W_k(w,z)=
 \big\langle G_{-1}(w_1)^T\cdots G_{-1}(w_k)^T
             G_{-1}(z_k)\cdots G_{-1}(z_1)\big\rangle_{\nu}.
 \tag{5}
$$
The expectation is in the left Bernoulli reservoir at time zero,
$T$ is spin-basis transpose, and $\mathcal W_0=1$.

**Proof.** Pair (4) with the corresponding bra. Conjugation of the
contours restores positive orientation with $dw/(2\pi i)$, and the
Taylor coefficients of $G_{-1}$ are real. The constant dispersion
phases cancel. Products on the small circles are norm limits of local
operators uniformly there by ⟨1⟩2. Thus their expectations converge
to (5) uniformly. At fixed $t,x,k,\delta$ the entries before summing
are bounded uniformly in $M$ by a constant times
$\delta^{\sum_j(P_j+P'_j)}$. This is absolutely summable in $X,X',Y$,
so the Gram operators converge in trace norm by the matrix unit
expansion. Combining ⟨1⟩1 and (1) at finite $M$ gives trace-norm
convergence of each remainder and preserves the operator inequalities.

**⟨1⟩QED.** Steps ⟨1⟩1 and ⟨1⟩4–5 establish (1)–(2) with the domain
and propagation justified in ⟨1⟩2–3. The next input is the mixed
static germ (5), which a diagonal counting limit alone does not give.
