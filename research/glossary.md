# Notation, definitions and sources

Generated from [notation](db/notation.toml), [definitions](db/definitions.toml)
and [sources](db/sources.toml). See [claims and dependencies](dag.md).

## Symbols

| ID | Symbol | Meaning |
|---|---|---|
| `airy` | $K_s$ | Positive trace-class Airy compression on $L^2([s,\infty))$ for real $s$ |
| `level` | $\epsilon_j(s)$ | Real single-particle entanglement energy at a scaled cut |
| `painleve` | $q_E$ | Meromorphic solution of Painlevé II at real threshold $E$ |
| `state` | $\psi_N$ | Unit vector in the finite spin Hilbert space of a ring of $N$ sites |
| `arcs` | $A,B,C$ | Three consecutive nonempty arcs partitioning that ring |
| `copies` | $n$ | Positive integer number of replicas |
| `moment` | $m$ | Positive integer moment order, with $n=4m$ in the rectangular experiment |
| `permutations` | $\sigma_A,\sigma_B,\sigma_C$ | Independent permutations of the $n$ copies |
| `overlap` | $W$ | Complex scalar obtained by contracting the permuted copies |
| `transpose` | $X$ | Hermitian operator on the tensor product of arcs $A$ and $C$ |
| `realignment` | $F$ | Matrix with paired $A$ indices on rows and paired $C$ indices on columns |
| `density` | $\Omega_N$ | Positive matrix of trace one on the doubled $C$ index space |
| `torus` | $Z(\tau)$ | Torus partition function, with dependence on $\bar\tau$ implicit |
| `hamiltonian` | $H$ | Self-adjoint generator of dimensionless cylinder time in the continuum |
| `thermal` | $\omega$ | Positive trace-class thermal density operator on the continuum Hilbert space |
| `determinant` | $D_N(z)$ | Entire scalar determinant in the dimensionless complex variable $z$ |
| `resolvent` | $\mathcal F_N(z)$ | Meromorphic logarithmic derivative, written $F_N$ on page 5 of the snapshot |
| `dimension` | $\Delta_\alpha$ | Distinct total scaling dimension, including descendants |
| `multiplicity` | $g_\alpha$ | Finite positive integer multiplicity at a distinct dimension |
| `charged` | $Z_n(\zeta)$ | Charged moment with complex fugacity $\zeta$, distinct from the torus partition function |
| `P2-weights` | $h,\bar h$ | Nonnegative eigenvalues of the two chiral zero modes on a circle state |
| `P2-spin` | $s$ | Signed conformal spin $h-\bar h$, integral for the bosonic scalar trace |
| `P2-joint` | $g_{\alpha,s}$ | Number of states at dimension $\Delta_\alpha$ and signed spin $s$, including descendants |
| `P2-offsets` | $\kappa,\lambda$ | Real vacuum shifts in energy and momentum, respectively $(c_L+c_R)/24$ and $(c_L-c_R)/24$ in the conformal cylinder convention |
| `P2-base` | $Z_\square$ | Positive square trace $Z(i)$ in the same cylinder normalization as the measured tori |
| `P3-monodromy` | $a,b,c$ | Ordered relative permutations on bra labels at $AB,BC,CA$ respectively |
| `P5-tau` | $\mathcal T$ | Nonzero meromorphic tau section in given local frames, or its scalar in a specified global frame |
| `P4-scalar` | $\mathcal Z$ | Complex amplitude of a compact oriented closed smooth metric surface, with one on the empty surface |
| `P4-weyl` | $L_h(u)$ | Real logarithmic Weyl multiplier for a smooth surface metric $h$ and a real smooth exponent $u$ |
| `P7-state` | $R(K)$ | Gauge-invariant fermionic independent occupation density operator with one-particle covariance $K$ |
| `P1-end` | $J_{p,\ell}$ | Scaled operator on the $\ell$th tensor power of an auxiliary Hilbert space at the junction $p$ |
| `P1-scale` | $L_w$ | Positive product of local normalizations for the word $w$, using the common microscopic cutoff |
| `P3-lattice` | $L$ | Full finite-index sublattice of a specified oriented period lattice |
| `P5-spectralMeasure` | $\mu_{\rm Ai}$ | Locally finite complex spectral measure on the real shift line, with finite exponentially tilted variation |
| `P5-operator` | $L_{\mu,s}$ | Trace-class bilinear weighted Airy kernel in translated half-line coordinates |
| `P5-det` | $\mathcal D_\mu(s,a)$ | Ordinary determinant with cut $s$ and coupling $a$, both complex after continuation |
| `P4-kernel` | $G_{ij}$ | Entry of the Hermitian matrix of closed amplitudes obtained by reflecting one filling and gluing to another |
| `P4-cylinder` | $C_t$ | Standard oriented Euclidean cylinder of circumference $2\pi$ and length $t>0$, with labelled incoming and outgoing circles |
| `P7-chain` | $H_\Delta$ | Spin-$1/2$ XXZ generator with Pauli-matrix bond normalization and anisotropy $\Delta$ |
| `P7-germ` | $\mathcal W_k$ | Static mixed reservoir correlation as a germ in $k$ bra and $k$ ket spectral variables |
| `P1-vacuum` | $\mathcal V_w(R)$ | Complex normalized exterior amplitude at a fixed word and three positive local coordinate radii |
| `P1-geometry` | $G_w(R)$ | Positive conversion from a sphere-normalized smooth scalar to the vacuum exterior amplitude |
| `P1-weight` | $x_\ell$ | Total twist dimension $c(\ell-1/\ell)/12$ of a cycle of length $\ell$ |
| `P8-eigenlist` | $p_j$ | Ordered nonincreasing weights with repetitions, padded by zeros, of a positive operator of trace at most one. Index $j=1$ is the largest. |
| `P8-sums` | $s_k$ | Power sum of order $k\ge1$ of the ordered weights, including repetitions |
| `P8-radius` | $\epsilon_k$ | Nonnegative absolute error bound on a power sum, including all specified sources of error |
| `P5-tail` | $R_s(x,y)$ | Resolvent kernel of a trace-class compression to the right of a moving endpoint, in unshifted coordinates |
| `P6-pair` | $M_p(a,b)$ | Grade-resolved scalar two-insertion vacuum kernel with the first label reflected |
| `P6-triple` | $N^x_{pq}(a,b)$ | Three-insertion vacuum coefficient with independent joint grades on the two intermediate cylinders |
| `P3-teich` | $d_{\rm T}$ | Teichmüller distance of oriented conformal surfaces with specified markings |
| `P4-energy` | $E,d_E$ | Cylinder eigenvalue and its finite integer multiplicity before identification with a CFT energy |
| `P4-filter` | $P_E$ | Cylinder insertion projecting a single oriented seam onto energy $E$ in a closed contraction |
| `P2-generators` | $L_j,\bar L_j$ | Two commuting families of Virasoro generators on the algebraic finite-energy space, indexed by all integers |
| `P7-length` | $\ell_t$ | XXZ front length $(2t)^{1/3}$ in lattice units |
| `P4-tensor` | $T_v$ | Complex tensor at a labelled vertex with ordered positive and dual finite-dimensional ports |
| `P4-basis` | $K_{\rm bas}$ | Product of unitary basis groups, one group per specified colour, with the dual action on negative ports |
| `P4-space` | $\mathcal H_b$ | Reconstructed separable Hilbert space of a connected boundary type $b$ with its chosen positive cylinder lengths |
| `P5-poles` | $\mathcal P$ | Locally finite set of distinct complex pole sites in a fixed deformation coordinate |
| `P5-hamiltonians` | $H_{\rm I},H_{\rm II},H_{\rm IV}$ | Scalar logarithmic derivatives in the indicated Painlevé coordinates, distinguished from the cylinder Hamiltonian |
| `P4-shift` | $D$ | Dimensionless generator $H+c/12$ on the geometric circle, before testing positivity and vacuum simplicity |
| `P4-momentum` | $S$ | Signed generator of spatial rotations $e^{i\theta S}$ on the geometric circle |
| `P4-reflection` | $J$ | Antiunitary involution obtained by bending a positive-length cylinder, preserving energy and spin |
| `P4-unit` | $\Omega$ | Unit vector in the direction of a smooth outgoing circular cap, distinct from the finite matrix $\Omega_N$ |
| `P4-correlator` | $A_{X,h}$ | Multilinear amplitude of separated geometric insertions on an oriented smooth metric surface, with holomorphic local embeddings |
| `P5-stokes` | $S_j$ | Constant right transition between two ordered canonically normalized spectral frames |
| `P5-filtration` | $\mathcal L_t$ | Subspace of the continued solution coordinates with regular singular exponents at least $t$ in the same integer congruence class |
| `P4-product` | $Y(u,z)v$ | Geometric two-state product on a punctured coordinate disc, in the product of energy spaces with strictly separated outer sewings |
| `P7-kdvQ` | $Q_\sigma$ | Normalized Airy Fredholm determinant in wave space and time for a lower-bounded spectral measure |
| `P7-kdvU` | $U_\sigma$ | Meromorphic KdV potential with linear background $x/(2\tau)$ and positive wave time $\tau$ |
| `P8-orbitMetric` | $\operatorname{dist}_K$ | Minimum Euclidean distance after a single simultaneous graded unitary change of bases on two finite tensor families with the same labelled ports |
| `P3-connected` | $\mathcal T_m$ | Linear connected unramified degree-$m$ cover sum before replica normalization |
| `P3-gauged` | $\mathcal A_G$ | Euler-normalized permutation-group cover sum on a connected base |
| `P6-category` | $\mathcal C$ | Unitary fusion category with standard spherical trace and a fixed set of simple representatives |
| `P6-dim` | $d_a$ | Positive spherical dimension of the simple object $a$ |
| `P6-global` | $\mathcal D$ | Global dimension of the fusion category, the sum of squared simple dimensions |
| `P6-right` | $P(X)_{ab}$ | Path Hilbert space for an interval word $X$ with initial and final heights $a,b$ |
| `P6-left` | $Q(x)_{ab}$ | Multiplicity space for the left action of a spectator object $x$ |
| `P2-transfer` | $T_{N,d}$ | Positive transfer of one row of width $d$ on paired arc indices, divided by $W_4^d$ |
| `P2-cyclic` | $U_d$ | Cyclic right shift of the $d$ paired indices in a row |
| `P2-overlaps` | $R_N(d,a,b)$ | Finite complex overlap for the marked square lift, divided by $W_4^{ad}$ |
| `P2-residues` | $\nu=(\nu_d)_{d\ge1}$ | Compatible residues in the profinite integers, labelling the character of rational twists at every width |
| `P7-ports` | $V_{\partial}$ | Completed projective tensor product of input duals and output spaces at the ordered boundary, with its scalar line |
| `P5-hankelOperator` | $H_{f,s}$ | Additive Hankel operator on the positive half-line with entire scalar profile and cut $s$ |
| `P5-jump` | $h(b+ik)$ | Scalar Laplace density on the upward line of real part $b>0$ used in a reflected pair of triangular jumps |
| `P4-subnet` | $N(I)\subset B(I)$ | Oriented inclusion of a represented neutral von Neumann algebra in a local enlarged algebra on the enlarged vacuum space |
| `P4-jones` | $e_A$ | Orthogonal projection onto the common closed neutral vacuum orbit inside the enlarged vacuum Hilbert space |
| `P7-relative` | $D_\epsilon$ | Matrix one-form of the difference of the rescaled and limiting auxiliary connections expressed in the limiting horizontal frame |
| `P6-puncture` | $K_p(W)$ | Puncture space for a central object $p$ and a finite word $W$ |
| `P4-smeared` | $\Phi(v,f)$ | Cylinder field smeared in both time and angle, for a finite-energy state and a smooth compactly supported test function |
| `P5-phase` | $P_{2n+1}$ | Odd higher Airy spectral polynomial of fixed leading normalization and vanishing linear term |
| `P4-graphAlgebra` | $\mathcal A_{\rm gr}(O)$ | Von Neumann algebra generated by the four entries of each closed smeared-field graph projection with test support compactly inside the open region $O$ |
| `P4-quasi` | $\mathfrak A$ | Quasilocal algebra of a specified vacuum net on a directed line or Minkowski patch with a fixed exterior relation |
| `P5-gapPolynomial` | $Q_{\mathbf t}$ | Real polynomial with central binomial coefficients, fixing the large positive saddle in a higher Airy gap |
| `P7-airyFrame` | $\Psi_w$ | Rank-two weighted Airy frame in the spectral variable, with a fixed determinant-one bare frame |
| `P4-coupons` | $\mathcal F(x)$ | Local charged intertwiner space for a specified neutral endomorphism $x$ in a represented extension |
| `P4-algebra` | $Q_{\rm ext}$ | Algebra object representing the charged field functor with the measured unit and ordered multiplication |
| `P3-shortscale` | $\mathscr L(X,P)$ | Topological complexity plus reciprocal lengths of simultaneous short geodesics on a punctured target |
| `P8-vertex` | $F_{\rm sq}$ | Four-holed sphere with two incoming and two outgoing logarithmic cylindrical ends for the rational function $(z^2-1)/(z^2+1)$ |
| `P6-chiralnet` | $\mathcal A(I)$ | Von Neumann algebra of a chiral vacuum net on a nonempty nondense open interval of the oriented circle |
| `P5-schResidue` | $A_i(t)$ | Residue matrix of a Fuchsian system at a moving labelled point in a fixed trivialization |
| `P5-schTrace` | $G_{ij},C_{ijk}$ | Trace pairing and alternating triple trace of ordered Fuchsian residues |
| `P2-ordered` | $w_{s,k}$ | Unshifted weights $e^{-2\pi\Delta}$ in decreasing order within each signed spin, including repeats and padded by zeros |

## edge

**Airy edge** · $K_s$, $\epsilon_j(s)$, $q_E$

The kernel is $\int_0^\infty \operatorname{Ai}(x+r)\operatorname{Ai}(y+r)\,dr$. For a nontrivial occupation $\lambda_j(s)$ put $\epsilon_j(s)=\log((1-\lambda_j)/\lambda_j)$. Use $q_E''=xq_E+2q_E^3$ with $q_E(x)\sim\sqrt{1+e^E}\operatorname{Ai}(x)$ at positive infinity.

## replica

**Replica overlap** · $\psi_N$, $A,B,C$, $n$, $\sigma_A,\sigma_B,\sigma_C$, $W$

Sum over every repeated site-block index in $\prod_{j=1}^n \psi_{a_j b_j c_j}\overline{\psi_{a_{\sigma_A(j)} b_{\sigma_B(j)} c_{\sigma_C(j)}}}$. Each permutation specifies the ket indices appearing in bra copy $j$. Products of permutations act rightmost first.

## rectangle

**Rectangular experiment** · $m$, $\sigma_A,\sigma_B,\sigma_C$, $W$

Label copies by $(j,k)\in\mathbb Z/m\times\mathbb Z/4$. Leave $A$ fixed, set $\sigma_B(j,k)=(j,k+1)$ and $\sigma_C(j,k)=(j+\delta_k,k+2)$ for $\delta=(1,0,-1,0)$. Write $W_{4m}$ for the overlap. In the skew diagnostic replace $\delta$ by $(1,b,-1,-b)$ at $b=1$.

## operator

**Three-arc operator** · $\psi_N$, $A,B,C$, $X$, $F$, $\Omega_N$

Take $\rho_{AC}=\operatorname{Tr}_B(\psi_N\psi_N^\dagger)$ and the ordinary spin partial transpose $X=\rho_{AC}^{T_A}$. Realign its square by $F_{hu,vw}=(X^2)_{hv,uw}$. Then $\Omega_N=F^\dagger F/\operatorname{Tr}(F^\dagger F)$.

## circle

**Continuum convention** · $Z(\tau)$, $H$, $\omega$, $\Delta_\alpha$, $g_\alpha$

Use a unitary bosonic two-dimensional CFT with $c_L=c_R=c$, unique vacuum, discrete spectrum of finite multiplicities and finite heat traces at all positive times. Take $H=L_0+\bar L_0-c/12$, $Z(iy)=\operatorname{Tr}e^{-2\pi yH}$ for $y>0$ and $\omega=e^{-2\pi H}/Z(i)$. The vacuum has $\Delta_0=0$.

## moments

**Thermal moment hypothesis** · $m$, $\Omega_N$, $\omega$, $Z(\tau)$

For every fixed integer $m\ge1$ and fixed positive arc fractions, $\operatorname{Tr}\Omega_N^m$ tends to $\operatorname{Tr}\omega^m=Z(im)/Z(i)^m$ as $N\to\infty$ along the chosen sequence. No uniformity in $m$ or entropy convergence is assumed.

## pole

**Spectral determinant** · $\Omega_N$, $D_N(z)$, $\mathcal F_N(z)$, $\omega$

Set $D_N(z)=\det(I+z\Omega_N)$ and $\mathcal F_N=D_N'/D_N$. Use $D$ and $\mathcal F$ for the Fredholm determinant of $I+z\omega$ and its logarithmic derivative.

## charge

**Charged moment** · $Z_n(\zeta)$

For a number-conserving density matrix $\rho_A$ on a right tail with number operator $N_A$, use $Z_n(\zeta)=\operatorname{Tr}(\rho_A^n\zeta^{N_A})$ with no division by the purity. For the XXZ proposal fix $\kappa>0$ and send $t\to\infty$ with anisotropy $\kappa(2t)^{-1/6}$ at cut $\lfloor4t+s(2t)^{1/3}\rfloor$.

## P2-trace

**Oriented circle trace** · $h,\bar h$, $s$, $\Delta_\alpha$, $g_\alpha$, $g_{\alpha,s}$, $\kappa,\lambda$, $Z(\tau)$, $Z_\square$

Take a finite or countable multiset of nonnegative weight pairs, with $g_0\ge1$ copies of $(0,0)$ and $\sum_\alpha g_\alpha e^{-2\pi y\Delta_\alpha}<\infty$ at every $y>0$. Group by $\Delta_\alpha=h+\bar h$ and $s=h-\bar h$, so $g_\alpha=\sum_s g_{\alpha,s}$. Use $Z(x+iy)=\sum_{\alpha,s}g_{\alpha,s}e^{-2\pi y(\Delta_\alpha-\kappa)}e^{2\pi i x(s-\lambda)}$ for real $x$, $y>0$. The ordinary bosonic specialization has integral spins, $g_0=1$, $\kappa=c/12$, $\lambda=0$. Other shifts and real spins require marked real twists in a fixed frame. This trace class alone imposes no sewing or modular law.

## P2-sample

**Normalized marked torus sample** · $A,B,C$, $n$, $W$, $Z(\tau)$, $Z_\square$

At index $m\ge1$ with specified real twist $x$ and height $y>0$, the datum is $Z(x+iy)/Z_\square^m$. A vacuum realization requires $\lim_{N\to\infty}W/W_4^m$ equal to this value for the specified word on $n=4m$ copies at fixed positive arc fractions, with orientation and multiplier fixed. Each limit precedes all variation of the word.

## P3-relative

**Oriented replica cover** · $A,B,C$, $n$, $\sigma_A,\sigma_B,\sigma_C$, $a,b,c$

Put the ket above the real line, the bra below, with $A=(-\infty,0)$, $B=(0,1)$, $C=(1,\infty)$. Positive loops from the bra give $a=\sigma_A^{-1}\sigma_B$, $b=\sigma_B^{-1}\sigma_C$, $c=\sigma_C^{-1}\sigma_A$ at $0,1,\infty$. The ordered passport is the list of their three cycle partitions, including fixed points. Keep the map to this sphere unless a quotient is specified.

## P5-section

**Calibrated tau section** · $\mathcal T$

Specify the line, frames, scalar transition ratios, analytic continuation paths and normalization. The Cartier divisor remembers local zeros and poles with orders modulo holomorphic units. A scalar connection ratio compares limits after division by specified asymptotic models on two marked ends.

## P4-frame

**Sphere-normalized closed amplitude** · $\mathcal Z$, $L_h(u)$, $Z(\tau)$

Use unit round sphere value one, flat unit-area torus and curvature $-1$ in genus at least two. Remove the Euler factor $Z(S^2,h_0)^{1-g}$ at genus $g$ with $h_0$ unit round and $Z(S^2,h_0)>0$. For closed smooth metrics impose $\mathcal Z(e^{2u}h)=e^{L_h(u)}\mathcal Z(h)$ with $L_h(u)=(c/24\pi)\int(|du|_h^2+R_h u)\,dA_h$, scalar curvature $R_h$ and $c_L=c_R=c$. No area term or gravitational anomaly.

## P7-product

**Independent occupation state** · $R(K)$, $Z_n(\zeta)$

For a positive trace-class contraction $K$ take the density operator diagonal in its exterior occupation basis with independent Bernoulli probabilities given by the eigenvalues of $K$. Use total particle number as charge, including the empty occupation of charge zero.

## P1-cycle

**Junction cycle test** · $J_{p,\ell}$, $L_w$, $\sigma_A,\sigma_B,\sigma_C$, $W$

At the ordered junction $p$ let $E_p$ map an auxiliary leg into the two adjacent ends of the previous and next arcs. For each cycle of length $\ell$ of $\sigma_{\rm prev}^{-1}\sigma_{\rm next}$ use $J_{p,\ell}=(E_p^{\otimes\ell})^*P_\ell E_p^{\otimes\ell}/\lambda_{p,\ell}$, with positive $\lambda$ and next-arc output $t$ reading input $t+1$ cyclically. The product over junctions and cycles of $\lambda_{p,\ell}/\lambda_{p,1}^{\ell}$ is $L_w$.

## P3-periods

**Marked sublattice word** · $L$, $n$, $\sigma_A,\sigma_B,\sigma_C$

In the square case write $L=\langle d,b+ai\rangle\le\mathbb Z[i]$, $a,d>0$ integral and $b\in\mathbb Z$ in the period notation. With $n=4ad$ use labels $(u,k)\in(\mathbb Z[i]/L)\times\mathbb Z/4$ and arc images $(u,k),(u,k+1),(u+i^k,k+2)$ in order. Retain the period basis in the stated order for the twist $(b+ai)/d$.

## P5-weight

**Weighted Airy spectral problem** · $\mu_{\rm Ai}$, $L_{\mu,s}$, $\mathcal D_\mu(s,a)$, $K_s$

Write $\mu=\mu_{\rm Ai}$. Assume $\int e^{-br}\,d|\mu|(r)<\infty$ for some $b>0$. Use $L_{\mu,s}(u,v)=\int\operatorname{Ai}(s+u+r)\operatorname{Ai}(s+v+r)\,d\mu(r)$ on $L^2(\mathbb R_+)$ and $\mathcal D_\mu(s,a)=\det(I-aL_{\mu,s})$. Lebesgue measure on $[0,\infty)$ recovers the translated Airy compression. The counting convention is $a=1-\zeta$.

## P8-readout

**Replica sign experiment** · $\psi_N$, $n$, $W$, $\sigma_A,\sigma_B,\sigma_C$

A query chooses one word, one size and one real or imaginary quadrature. A shot consumes $n$ fresh preparations of $\psi_N$ and returns a sign with conditional mean the chosen quadrature of $W$. Count simultaneous copies, total preparations, largest $N$ and the sum of $nN$ over shots separately. Coherent calls to a preparation map and direct normalized readout are separate models.

## P4-positive

**Reflection positivity on collared surfaces** · $\mathcal Z$, $G_{ij}$, $C_t$

Use standard collars $dt^2+d\theta^2$, $\theta$ of period $2\pi$. For every finite union of parametrized circles and every finite list of fillings $M_i$ of that same boundary, including disconnected fillings, require $G_{ij}=\mathcal Z(M_i^\dagger\circ M_j)$ positive semidefinite. Reflection conjugates orientation and reverses the time direction. Use complex coefficients and conjugate linearity in the first slot.

## P7-wall

**XXZ wall and ordered removals** · $H_\Delta$, $\mathcal W_k$, $Z_n(\zeta)$

On $\mathbb Z$ use bond $\sigma^1\otimes\sigma^1+\sigma^2\otimes\sigma^2+\Delta\sigma^3\otimes\sigma^3$ and Schrödinger evolution $e^{-itH_\Delta}$. Initially sites $j<0$ have independent up-spin probability $\nu$ and $j\ge0$ are down. The pure wall has $\nu=1$. At cut $x$ take sites $j\ge x$ and order their up-spin positions decreasingly. The static germ is the mixed product in P7-REM (5) with the right endpoint at $-1$.

## P1-exterior

**Cylindrical exterior** · $\mathcal V_w(R)$, $G_w(R)$, $x_\ell$, $\mathcal Z$, $L_h(u)$, $H$

In target coordinates $z_p$ take metric $|dz_p|^2/|z_p|^2$ near the removed discs of radii $R_p$. Lift the exterior and insert the unit vacuum with phase of a smooth radial cap on every circle. Divide by the $n$th power of the one-sheet value. Then $\mathcal V_w(R)=G_w(R)\mathcal Z(X,h_X)$ under P1-FRAME, using its equation (1) for the smooth cap and double Weyl integrals.

## P8-box

**Spectral box** · $p_j$, $s_k$, $\epsilon_k$, $\omega$, $\Omega_N$

For order $M$ and real observations $y_k$ require $|y_k-s_k|\le\epsilon_k$ for $1\le k\le M$, where $s_k=\sum_j p_j^k$ and $\sum_j p_j\le1$. In the trace-one specialization, including $\omega$ or $\Omega_N$, use $s_1=1$ exactly. A known missing trace at zero in a weak limit must be removed from the first moment before using these power sums.

## P5-moving

**Moving endpoint resolvent** · $R_s(x,y)$

For a scalar complex symmetric kernel $F$ let $F_s$ be its compression to $L^2([s,\infty))$ and $R_s=F_s(I-F_s)^{-1}$ wherever defined. The triangular kernel is $K(x,y)=R_x(x,y)$ for $y\ge x$.

## P6-cylinder

**Polarized cylinder data** · $M_p(a,b)$, $N^x_{pq}(a,b)$, $\Delta_\alpha$, $s$, $g_{\alpha,s}$, $\kappa,\lambda$

Use a countable adjoint- and rational-rotation-labelled set of contractive insertions with compact diamond supports on the cylinder of circumference $2\pi$. A grade $p=(\Delta_\alpha,s)$ has multiplicity $g_{\alpha,s}$. Each intervening collar gives the factor $e^{-t\Delta_\alpha+i\theta s}$ after vacuum subtraction. The first label in a kernel is reflected and conjugate linear. The pair and triple numbers are prospective coefficients before any local representation is given.

## P3-distance

**Marked conformal distance** · $d_{\rm T}$

For two conformal structures on one oriented compact topological surface with the same finite ordered set of distinct points, take $d_{\rm T}=\tfrac12\inf_F\log K(F)$ over orientation-preserving quasiconformal homeomorphisms in the given marking class relative to the points. $K$ is the essential supremum of the ratio of larger to smaller infinitesimal stretch. Forgetting the marking takes the infimum over admissible changes of marking.

## P4-cycles

**Closed cylinder test** · $\mathcal Z$, $C_t$, $E,d_E$

Set $q(t)=\mathcal Z(\operatorname{cl} C_t)$, finite and continuous at $t>0$. In trace pairings of parallel unions of cylinders allow all relabellings of outputs. Each cycle gives $q$ of the total length and disjoint cycles multiply. Require the matrices of all such pairings to be positive semidefinite.

## P4-collared

**Collared scalar datum** · $\mathcal Z$, $C_t$, $G_{ij}$, $E,d_E$, $P_E$

Finite lists of typed input and output circles admit all like-type output-to-input gluings, relabelling, reflection, finite disjoint union and positive self-adjoint cylinders of additive length. Each leg can expose a positive collar while leaving a genuine piece. Closed values are unital, multiplicative, independent of gluing order, conjugate under reflection and continuous on positive cylinder loops. Require positive trace Gram matrices for all finite families of parallel diagrams. See P4-PROJECT for the exact operations.

## P2-modes

**Unitary Virasoro pair on the graded domain** · $L_j,\bar L_j$, $h,\bar h$, $g_{\alpha,s}$

On the algebraic sum of the finite joint weight spaces require $[L_j,L_k]=(j-k)L_{j+k}+c_L(j^3-j)\delta_{j+k,0}I/12$ and $L_j^*=L_{-j}$ as a pairing identity there. Require the barred relations with $c_R$ and all cross commutators zero. The zero modes act by $h,\bar h$ respectively. A simultaneous primary is a joint weight vector killed by every strictly positive mode of both families.

## P7-front

**Weakly interacting front** · $H_\Delta$, $\ell_t$, $L_{\mu,s}$, $\mu_{\rm Ai}$

For the XXZ wall take $\ell=\ell_t$, $h=\ell^{-1/2}$, $\kappa>0$, $\Delta=\kappa h$ and cut $x=\lfloor4t+s\ell\rfloor$. On the translated continuous half-line put $K=L_{\mu,s}$ with $d\mu(r)=1_{r\ge0}[\nu(1-\nu)+\nu^2e^{-4\kappa^2 r}]\,dr$. The real variable $s$ here denotes the cut coordinate.

## P4-diagrams

**Complete coloured contractions** · $T_v$, $K_{\rm bas}$

Match any positive and negative ports of the same colour, including self-gluings and all permutations, of finitely many labelled tensors and their formal reflections. Evaluation pairs vectors with duals and uses the prescribed positive integer dimension on a bare loop. Reflected closures of open diagrams pair all like-labelled free ports. Equivalence is by one simultaneous element of the product of basis groups.

## P4-representation

**Unitary sewing representation** · $\mathcal H_b$, $C_t$, $T_v$, $E,d_E$

Assign Hilbert tensor products to ordered boundary lists and trace-class maps to actual collared pieces. Preserve adjoints, disjoint products, permutations and all allowed partial and closed matchings, including self-gluing by ordinary trace. Positive cylinders converge strongly to identity at zero. Equivalence uses one unitary per type, its tensor products on lists and identity on the empty list, intertwining every piece.

## P5-polarData

**Unlabelled pole data** · $\mathcal P$

Record each finite pole site once in the fixed complex coordinate. Residues, higher Laurent coefficients, Stokes sectors and parameters are not included. Pole orders and principal parts must follow from a stated equation or be independently supplied.

## P5-painleveData

**Painlevé pole and Hamiltonian convention** · $\mathcal P$, $H_{\rm I},H_{\rm II},H_{\rm IV}$, $\mathcal T$

Use the scalar equations (I), (II), (IV) of P5-STEIN, with $+z$ in I and $+\alpha$ in II. The scalar log derivative is $H=-W$ for the corresponding first integral in (1) of that source. Thus $-H'$ is $y$, $q^2$ or $w^2+2zw$ respectively. Normalize the resulting entire scalar to one at a specified regular basepoint.

## P4-radial

**Geometric circle and cap convention** · $\mathcal H_b$, $H$, $D$, $S$, $J$, $\Omega$

Use $e^{t+ix}$ with period $2\pi$ in $x$, a cylinder output at spatial coordinate $x-\theta$ and trace modulus $(\theta+it)/(2\pi)$. Turning an end reverses its angular parameter. Pair two inputs by $\langle Jv,w\rangle$. A smooth radial disc flat in logarithmic coordinates near its boundary fixes the unit cap vector $\Omega$. Denote the shifted energy by $D=H+c/12$.

## P4-insertion

**Geometric state insertion** · $A_{X,h}$, $\Omega$, $D$, $L_h(u)$

For a finite-energy state $v$ and a holomorphic disc embedding $f$ centred at its insertion, remove a small coordinate disc of radius $r$. Contract $r^{-D}v$ at the logarithmic input collar, multiply by the norm of the chosen radial cap and remove the Weyl factor of the metric filled with that cap. Use a single filled metric for the full list as in P4-FIELD (9).

## P5-sectorData

**Marked spectral Stokes data** · $S_j$

Fix a spectral coordinate, ordered exponential factors, reference sector, paths and local frames or their explicit equivalences. Continue counterclockwise at infinity with $Y_{j+1}=Y_j S_{j+1}$. For a polynomial exponential with trivial formal monodromy the ordered product is the inverse of counterclockwise continuation of the first frame.

## P5-regularData

**Marked regular singular data** · $\mathcal L_t$

Record the actual residue exponents with their integer shifts, right monodromy on a prescribed positive loop, and decreasing invariant flags in its generalized eigenspaces. Use the fixed local parameter and chosen paths to express all flags in common solution coordinates.

## P4-expansion

**Geometric product coefficients** · $Y(u,z)v$, $A_{X,h}$, $D$, $S$, $J$

For finite-energy states insert $u$ at $z$ and $v$ at zero in translation charts. Pair the output with $w$ by inserting $Jw$ in the inverse chart at infinity, dividing the resulting sphere amplitude by its empty value. Use the same graded basis in every product. For an enclosing disc of radius $R>|z|$, $R^{-D}Y(u,z)v$ is a Hilbert vector.

## P7-wave

**Normalized Airy wave** · $Q_\sigma$, $U_\sigma$, $\mathcal D_\mu(s,a)$

For a lower-bounded complex measure $\sigma$ of finite exponentially tilted variation use $s=-x\tau^{-1/3}$ and $\mu_\tau=\tau^{2/3}(r\mapsto\tau^{2/3}r)_*\sigma$. Set $Q_\sigma(x,\tau)=\mathcal D_{\mu_\tau}(s,-1)$ with left-end value one and $U_\sigma=x/(2\tau)+\partial_x^2\log Q_\sigma$. The time $\tau>0$ is independent of spin-chain time.

## P8-orbitBall

**Graded tensor orbit ball** · $T_v$, $K_{\rm bas}$, $\operatorname{dist}_K$

Take a finite labelled family $X=(T_v)_v$ with fixed finite positive integer colour dimensions and ordered vector or dual ports. The squared norm is the sum of the squared Hilbert–Schmidt norms. Require $\|X\|\le1$ after any stated common scaling. For the product $K$ of unitary basis groups, $\operatorname{dist}_K(X,Y)=\min_{k\in K}\|kX-Y\|$ uses the same $k$ at every occurrence of each colour.

## P3-sums

**Unramified transfer conventions** · $\mathcal T_m$, $\mathcal A_G$, $\mathcal Z$

On a connected genus-$g$ surface $X$, sum a scalar of the lifted surface over connected degree-$m$ projections with reciprocal deck order to get $\mathcal T_m$. For $G\le S_m$ sum over all homomorphisms $\pi_1(X)\to G$ with weight $|G|^{-g}$ to get $\mathcal A_G$, multiplying the scalar over components. The replica versions divide each sum by the $m$th power of the base scalar when nonzero.

## P6-paths

**Regular fusion paths** · $\mathcal C$, $d_a$, $\mathcal D$, $P(X)_{ab}$, $Q(x)_{ab}$

Use $P(X)_{ab}=\operatorname{Hom}(b,a X)$ and $Q(x)_{ab}=\operatorname{Hom}(b,x a)$, inner product $f^*g$ as a scalar for simple domain. Multiply matrices by summing Hilbert tensor products over matching heights. A spin stores both heights and an orthonormal edge index. On a closed word $X$, the neutral vector $f:1\to X$ has component $(d_a/\sqrt{\mathcal D})(1_a\otimes f)$ at the initial height $a$.

## P2-row

**Square-lift row data** · $T_{N,d}$, $U_d$, $R_N(d,a,b)$, $L$, $W$

For $L=\langle d,b+ai\rangle$, $a,d\ge1$ integral and $b\in\mathbb Z$, take $R_N(d,a,b)=W_N(L)/W_4^{ad}$. Use paired $C$ labels on vertical edges, with $U_d|(s_x)_x\rangle=|(s_{x-1})_x\rangle$ and $T_{N,d}$ the horizontal row contraction with lower indices on rows and upper indices on columns, normalized by $W_4^d$ as in P2-T (5).

## P2-width

**Width consistency of square lifts** · $R_N(d,a,b)$, $T_{N,d}$, $U_d$, $\nu=(\nu_d)_{d\ge1}$, $E,d_E$

Take fixed-word limits $R(d,a,b)$ of the normalized rows, initially at an unbounded set of heights $a\ge2$ per width for all twists modulo $d$. Complete the higher moments as in P2-P. Require $R(2,2,0)>0$, put $B=R(2,2,0)^{-1/3}$ and require $B^{ad}R(d,a,b)$ unchanged under $(d,a,b)\mapsto(ld,la,lb)$ for positive integers $l$. Only integer dilations are imposed.

## P6-functor

**Unitary fiber functor** · $\mathcal C$

A faithful complex-linear star functor from $\mathcal C$ to finite-dimensional Hilbert spaces, with unitary tensor and unit isomorphisms satisfying the associativity and unit diagrams. No braiding is required.

## P7-marked

**Marked analytic probe** · $V_{\partial}$, $\mathcal T$

A physical tensor on a maximal real-analytic totally real slice with projective-norm continuation in fixed charts along marked paths, allowing scalar denominators. Keep all port types, scalar frames, normalization, labels, adjoints, and prescribed end models. Use simultaneous unitary changes per type on the whole collection.

## P5-hankelData

**Additive Hankel square determinant** · $H_{f,s}$

Use kernel $f(s+x+y)$, with $|f(z+t)|\le C\exp(C(1+|z|)^p-ct)$ for all complex $z$, real $t\ge0$ and some $p\ge1$, $c,C>0$. The ordinary determinant is $\det(I-H_{f,s}^2)$ with a bilinear square. Its two signed factors are $\det(I\pm H_{f,s})$.

## P5-twoLines

**Reflected two-line jump normalization** · $h(b+ik)$, $H_{f,s}$

Use upward lines of real parts $b,-b$ with plus to the left, and $f(x)=(2\pi i)^{-1}\int_{b+i\mathbb R} h(u)e^{-ux}\,du$. After removal of the cut phase, jumps are upper with entry $-h(\lambda)$ on the right and lower with entry $h(-\lambda)$ on the left. The normalized matrix tends to identity before the phase is restored.

## P4-expected

**Vacuum-preserving marked inclusion** · $N(I)\subset B(I)$, $e_A$

On the specified oriented regions the enlarged vacuum separates $B(I)$, every $N(I)$ has one common closed vacuum orbit, and each inclusion admits a normal conditional expectation preserving the vacuum state. Mark the projection onto that common orbit in the enlarged representation. Equivalence intertwines both nets, the vacuum and the given spacetime action.

## P7-confluent

**Controlled confluence on marked paths** · $D_\epsilon$

Transport the finite system to common charts by the stated pullback and left gauge. In a reference fundamental matrix $Y_0$ set $D_\epsilon=Y_0^{-1}(B_\epsilon-A_0)Y_0$. On a path require bounded integrated norm, a uniformly vanishing primitive and independently matched endpoint bases. Keep the chosen ordering and continuation of every sector.

## P6-joint

**Joint central puncture Hamiltonian** · $\mathcal C$, $K_p(W)$

For a simple central object $p$ let $K_p(W)=\operatorname{Hom}(F_0p,W)$ with the spherical trace inner product and $F_0$ forgetting the half-braiding. Use the direct sum over simple central objects once. The same Hermitian word acts by postcomposition and its translates use the half-braided cyclic bend (30) of P6-SECT. All labels have one common energy subtraction.

## P4-testfield

**Geometric cylinder smearing** · $\Phi(v,f)$, $Y(u,z)v$, $D$, $S$, $J$

Use the embedding $\xi\mapsto \exp(\tau+i\theta+\xi)$, continue each finite-grade entry to $\tau=it$, integrate linearly against $f(t,\theta)\,dt\,d\theta/(2\pi)$ and take the closure from the finite-energy core when forming a closed operator. The state involution for the adjoint on that core is $e^{i\pi S}J$.

## P5-higher

**Higher Airy hierarchy convention** · $P_{2n+1}$, $H_{f,s}$, $h(b+ik)$

For $n\ge1$, $\delta=(-1)^{n+1}$ and $\tau_n=1$, take $P_{2n+1}(\lambda)=\delta\sum_{j=1}^n\tau_j\lambda^{2j+1}/(2j+1)$, $h=\kappa\exp(P_{2n+1})$ and $\rho=\kappa^2$. The hierarchy coordinate is $\delta s$ for cut $s$.

## P4-local

**Geometric graph net** · $\Phi(v,f)$, $\mathcal A_{\rm gr}(O)$, $\Omega$, $D$, $S$

On the real-time cylinder take all finite-energy state labels and smooth spacetime smears, closing from the indicated core. The graph algebras form the smallest isotonic assignment affiliating those closures. Locality requires commutation of the graph entries at spacelike separation as tested in P4-GRAPH (41).

## P4-localized

**Oriented local charge data** · $\mathfrak A$, $N(I)\subset B(I)$

Use locally normal representations equivalent to the vacuum on the exterior of each selected region, or transportable localized endomorphisms under the requisite duality hypotheses. Choose the side of exchange before computing the braiding. For defects retain a represented inclusion, cut, restriction class and order of one-sided composition.

## P5-gap

**Unit-amplitude higher Airy gap** · $Q_{\mathbf t}$, $H_{f,s}$, $h(b+ik)$

Use $s=-x$, $x>0$, $h(\lambda)=\exp(\sum_{j=1}^n(-1)^{j+1}t_j\lambda^{2j+1}/(2j+1))$ with highest nonzero real coefficient $t_j>0$. Put $Q_{\mathbf t}(v)=\sum_{j=1}^n{2j\choose j}t_j v^j$, $Q_{\mathbf t}(y)=x$ on the large positive branch and $T=x\sqrt y$. For the monic hierarchy $t_j=(-1)^{n-j}\tau_j$.

## P7-jumpData

**Weighted Airy jump data** · $\Psi_w$, $L_{\mu,s}$, $\mathcal D_\mu(s,a)$

For a bounded profile $w$ of bounded variation supported on the positive half-line, put $d\mu=w(r)dr$. In P7-JUMP use $D=\mathcal D_{\mu}(s,-a)$ and the continued Airy frame with upper-to-lower relation $\Psi_{w,+}=\Psi_{w,-}(I-2\pi i a w E_{12})$ on smooth pieces. The normalized determinant tends to one as $s\to+\infty$.

## P4-mixed

**Charged channel measurement** · $N(I)\subset B(I)$, $\mathfrak A$, $\mathcal F(x)$, $Q_{\rm ext}$

Use $b\pi(x(a))=\pi(a)b$ for $b\in\mathcal F(x)$ and every neutral $a$. With normalized charged lists measure $b_{yj}b_{xi}\pi(t)b_{zk}^*$ for each resolving arrow $t:z\to xy$, using the common vacuum state and retaining the complex phase. The ordered product of the fields for $x,y$ is $b_{yj}b_{xi}$.

## P3-size

**Short geodesic cost** · $\mathscr L(X,P)$, $d_{\rm T}$, $n$

On a compact genus-$g$ curve with $k$ distinct marks $P$, if $2g-2+k>0$, set $\mathscr L=2g-2+k+\sum_{\ell<1/400}1/\ell$ in the complete hyperbolic metric on the complement, each primitive unoriented geodesic once. On an unmarked unit-area flat torus take $1+\operatorname{sys}^{-2}$ and on spheres with at most two marks take one. Marks cost vertices over the replica junctions.

## P8-squareDiagram

**Square-tiled four-point diagram** · $F_{\rm sq}$, $T_v$, $C_t$, $L$, $n$

Restrict $q=(z^2-1)/(z^2+1)$ to $|\log|q||\le2\pi a$ at integer $a\ge1$. Use input holes at $1,-1$ and outputs at $i,-i$, with angle $\arg q$. Match outputs to inputs on copies of this piece and its adjoint by cylinders of lengths $2\pi k_e$ and twists $2\pi b_e/D$ for integral $k_e\ge0,b_e$ and fixed even $D\ge2$. Smooth each simple critical disc by the same profile in its power coordinate.

## P6-chiraldata

**Chiral scalar realization data** · $\mathcal A(I)$, $L_j,\bar L_j$

Use a nontrivial separable chiral conformal net with positive integral rotation grading including a simple vacuum at zero, a true Möbius action and a strongly continuous projective action of orientation-preserving smooth diffeomorphisms fixing the algebras of pointwise fixed arcs. Its scalar tests may use countably many compact supports and dense group elements as in P6-CHIRAL. Finite heat traces are an extra condition.

## P5-schlesinger

**Schlesinger scalar and trace invariants** · $A_i(t)$, $G_{ij},C_{ijk}$, $\mathcal T$

On ordered independent finite positions put $\eta_{ij}=d\log(t_i-t_j)$, $dA_i=-\sum_{j\ne i}[A_i,A_j]\eta_{ij}$, $G_{ij}=\operatorname{tr}(A_i A_j)$ and $C_{ijk}=\operatorname{tr}([A_i,A_j]A_k)$. In the stated trace convention normalize $d\log\mathcal T=\sum_{i<j}G_{ij}\eta_{ij}$ by value one at a regular basepoint.

## P2-distance

**Distance of ordered spin spectra** · $w_{s,k}$, $\kappa,\lambda$, $Z_\square$

For ordinary integer-spin data at zero momentum shift, use the maximum of the absolute errors in $2\pi\kappa$ and $\log Z_\square$ and the supremum of the entrywise errors in the ordered lists $w_{s,k}$. This allows levels to coalesce and split.

## ER

[Eisler and Rácz, propagating quantum front](https://arxiv.org/pdf/1211.2321#page=2) · p. 2, equations (10)–(12)

Airy correlation kernel and counting determinant in the free step-front limit.

## PE

[Peschel, reduced density matrices](https://arxiv.org/pdf/cond-mat/0212631#page=2) · p. 2, equation (12)

Entanglement Hamiltonian for the number-conserving free-fermion correlation matrix.

## TW

[Tracy and Widom, Airy kernel](https://arxiv.org/pdf/hep-th/9211141#page=5) · PDF pp. 5–6, equations (1.11)–(1.15)

Painlevé II boundary data and second log derivative on the half-line. Use the meromorphic identity across zeros.

## BE

[Bertola, poles of Painlevé II](https://arxiv.org/pdf/1203.2988#page=3) · p. 3, Proposition 2.1 and equations (2.4)–(2.6)

The Airy determinant with parameter $\kappa^2$ gives $q^2=-\partial_s^2\log D$ for the branch with leading coefficient $\kappa$.

## JI

[Jia, twist correlators on Hurwitz space](https://arxiv.org/pdf/2307.03729#page=2) · Definition 1.1 and §1, especially pp. 2–3 of the PDF

Prescribed permutation monodromies specify a covering partition function in the induced conformal frame. The microscopic matching is additional.

## GI

[Ginsparg, applied conformal field theory](https://arxiv.org/pdf/hep-th/9108028#page=49) · §7.5

Modular invariant critical Ising partition function. Used only for the continuum comparison.

## HK

[Hashimoto and Kutasov, Hecke operators](https://arxiv.org/pdf/1909.11118#page=7) · equations (21)–(22), zero deformation

Normalization of the weight-zero Hecke average over torus covers.

## SV

[Sijsling and Voight, computing Belyi maps](https://arxiv.org/pdf/1311.2529#page=1) · Introduction, pp. 1–2

Belyi's theorem for compact curves. Transitive permutation triples encode connected three-point covers.

## BR

[Bishop and Rempe, equilateral triangulations](https://arxiv.org/pdf/2103.16702#page=5) · Introduction, PDF p. 5, paragraph on approximating compact surfaces

Density in moduli. This supplies no stability estimate for numerical reconstruction.

## MW

[McNamara and Wang, reconstruction of unitary quantum field theories](https://arxiv.org/pdf/2607.01322#page=7) · Theorem 1.1, Axioms 4.1–4.5 and footnote 5

Preprint. Reconstruction up to unitary isomorphism under the specified functorial assumptions, with finite, factorizing, reflection-positive amplitudes. Gravitational anomalies are outside this statement.

## KR

[Krajnik, fluctuations at a quantum spin front](https://arxiv.org/pdf/2612.05902#page=51) · §5.3, equations (5.38)–(5.42)

Preprint. The counting limit for $|\zeta|\le1$ at filling one gives weight $e^{-4\kappa^2r}$. Higher charged moments are an extra conjecture.

## BC

[Bonsignori and Calabrese, symmetry-resolved entanglement](https://arxiv.org/pdf/2009.08508#page=7) · equation (2.19)

Factorization of charged moments for a Gaussian state. This hypothesis needs a separate test for an interacting chain.

## P2-FK

[Friedan and Keller, constraints on 2d CFT partition functions](https://arxiv.org/pdf/1307.6562#page=3) · §1, equations (1.1)–(1.3) and following discussion

Oriented torus trace and modular conventions at equal central charges. A vacuum overlap realizing the trace is extra input.

## P6-DF

[Lewin, Nam and Rougerie, Remarks on the quantum de Finetti theorem for bosonic systems](https://arxiv.org/pdf/1310.2200#page=5) · §2, Theorem 2.1, equations (2.5)–(2.6)

A density supported on finite-dimensional symmetric powers yields one coherent-state law approximating its fixed-order reductions in trace norm. Dimension enters the error.

## P5-MALG

[Bertola, The Malgrange Form and Fredholm Determinants](https://arxiv.org/pdf/1703.00046#page=3) · §1 after (1.4), §2 opening and §3.1.2

Line-bundle interpretation and dependence on local factorizations for the stated analytic jump problems. Context for normalization.

## P5-FRED

[Bornemann, On the Numerical Evaluation of Fredholm Determinants](https://arxiv.org/pdf/0804.2543#page=10) · §§2–4, especially (3.1)–(3.5) and (4.1)

Trace ideals, eigenvalue and exterior power formulas, log series, finite-rank approximation and continuity for ordinary trace-class determinants.

## P4-UNIF

[Rivière, PCMI lectures on weak immersions of surfaces](https://people.math.ethz.ch/~riviere/pdf/books/Lectures_ParkCity.pdf#page=39) · Lecture 1, Theorems 2.17 and 2.18

Compact uniformization, with a constant rescaling to fix Gaussian curvature on the sphere and in genus at least two.

## P7-Ai

[NIST DLMF, Airy functions](https://dlmf.nist.gov/9.7#E5) · §9.5 (9.5.1), (9.5.4) and §9.7 (9.7.5)–(9.7.6)

Oscillatory and contour representations and positive-axis asymptotics of the Airy function and its derivative.

## P6-OK

[Okounkov, On the representations of the infinite symmetric group](https://arxiv.org/pdf/math/9803037#page=13) · §1.1, pp. 13–14 and §§2.1–2.3, Theorems 1–2, Lemma 2

Weak limits of transpositions, spectral cycle formula and integer atom weights for a single symmetric group. Method adapted explicitly in P6-SEP.

## P6-NER

[Neretin, Infinite tri-symmetric group, multiplication of double cosets, and checker topological field theories](https://arxiv.org/pdf/0909.4739#page=9) · §§4.1–4.2, formula (4.1)

Context for tensor products with a distinguished three-factor vector and spherical functions. No completeness or local field theory inference imported.

## P2-Hell

[Hellerman, a universal inequality for CFT and quantum gravity](https://arxiv.org/pdf/0902.2790#page=10) · §2.2, PDF pp. 10–11, odd derivatives at the fixed point, and equation (2.6)

The scalar modular turn fixes the square and forces the first logarithmic-temperature derivative of the partition function to vanish. No primary-gap estimate is used.

## P5-AICON

[NIST DLMF, Airy integral representations](https://dlmf.nist.gov/9.5.E4) · §9.5(ii), (9.5.4)

Oriented cubic contour integral for the entire Airy function. The vertical-line deformation, bounds and transform identities are derived in Phase V.

## P8-EK

[Ekert et al., Direct estimations of linear and non-linear functionals of a quantum state](https://arxiv.org/pdf/quant-ph/0203016#page=1) · Fig. 1 and (1), pp. 1–2, cyclic shift in (3)–(4)

Controlled-unitary interference estimates a trace. Implementing controlled permutations and preparing fresh copies are access assumptions.

## P8-KCG

[Kaufmann, Cappé and Garivier, On the Complexity of Best-Arm Identification in Multi-Armed Bandit Models](https://jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf#page=7) · Lemma 1 and Appendix A

Adaptive change of measure at an almost surely finite stopping time for finitely many arms with mutually absolutely continuous laws. The countable sign-oracle version is proved locally.

## P7-KRV

[Krajnik, extended annihilators in the XXZ chain](https://arxiv.org/pdf/2612.05902#page=18) · §§2–3, (2.1)–(2.20), (3.1)–(3.25), (3.29)–(3.45)

Preprint. Rightmost removal, inclusion–exclusion, folded vertex and linear propagation. The spin density matrix with independent bra and ket positions requires an additional argument.

## P6-CS

[Coulhon and Sikora, Gaussian heat kernel upper bounds via Phragmén–Lindelöf theorem](https://arxiv.org/pdf/math/0609429#page=12) · §3.2, Theorem 3.4

Context for finite propagation versus Davies–Gaffney bounds in the self-adjoint cosine problem. The discrete unequal-frequency complex-measure test is proved directly.

## P1-BR2

[Brehm and Runkel, lattice models from CFT on surfaces with holes II](https://arxiv.org/pdf/2410.19938#page=14) · §§3.1–3.3, equations (3.2), (3.11), (3.19) and Appendix B, especially (B.4) and (B.23)

Continuum Weyl, cutting and cylinder conventions, with metric exponent twice ours. Formal sums and examples do not imply the Hilbert estimates, microscopic convergence or physical boundary hypothesis used here.

## P5-CCR

[Cafasso, Claeys and Ruzza, Airy kernel determinant solutions to the KdV equation and integro-differential Painlevé equations](https://arxiv.org/pdf/2010.07723#page=3) · v3, Assumptions 1.1, Theorem 1.3, (1.7)–(1.11) and Corollary 1.4

Forward KdV, wave and integro-differential identities under their hypotheses. Context for the triangular transformation, with separate scaling and sign conventions.

## P2-Nar

[Maloney and Witten, averaging over Narain moduli space](https://arxiv.org/pdf/2006.04855#page=11) · §§2.1–2.2, equations (2.3)–(2.6), (2.19), §3.1 equation (3.1), appendix (A.5)–(A.7), (A.22)–(A.24)

Free compact bosons with constant positive metric and skew two-form. Use the torus oscillator exponent $2D$ of (2.19) and the displayed momentum-winding sums. No averaging formula or convergence assumption on an ensemble.

## P4-SPEC

[Shapiro, Functional Analysis, Princeton MAT520](https://web.math.princeton.edu/~js129/PDFs/teaching/MAT520_fall_2024/MAT520_Lecture_Notes.pdf#page=121) · §§10.2–10.4, spectral measures and bounded measurable functional calculus

Spectral resolution of a bounded self-adjoint operator, including the scalar measures of vectors and strong convergence for uniformly bounded pointwise limits.

## P2-Ast

[Astashkevich, structure of Verma modules over Virasoro and Neveu–Schwarz algebras](https://arxiv.org/pdf/hep-th/9511032#page=2) · §§2.1–2.2, PDF pp. 2–5, basis and contravariant form

The ordered negative-mode basis of the induced module and the highest-coefficient pairing. Negate both the source modes and its central generator to match the ascending-weight convention. No determinant or submodule classification imported.

## P7-KRS

[Krajnik, determinant of the static reservoir correlation](https://arxiv.org/pdf/2612.05902#page=43) · §4, (4.13)–(4.14), (4.23), (4.26) and (4.40), also Appendix D (D.9)–(D.16)

Preprint. Exact rational identity for finite-order mixed bra and ket products of the extended generating functions near the origin. The moving contour analysis of the preprint treats fixed-order counting coefficients.

## P8-HER

[Lombardi, Perrucci and Roy, An elementary recursive bound for effective Positivstellensatz and Hilbert 17-th problem](https://arxiv.org/pdf/1404.2338#page=55) · §5.1, Definition 5.1.2 and Theorem 5.1.3, proof pp. 58–59

Over an ordered field with real closure, the signature of the univariate Hermite form for monic P and multiplier Q sums the signs of Q on distinct real roots of P.

## P2-Gra

[Ginsparg, Virasoro inner products and the bosonic oscillator spectrum](https://arxiv.org/pdf/hep-th/9108028#page=26) · §4.2 equations (4.4a)–(4.4b), and §8 near (8.9), PDF pp. 57–58

Level-two Gram matrix and chiral Fock grade counts. The explicit unitary example uses these conventions and checks the commutators directly.

## P4-SW

[Collins and Śniady, Integration with respect to the Haar measure on unitary, orthogonal and symplectic group](https://arxiv.org/pdf/math-ph/0402073#page=3) · §§2.1–2.2, Theorem 2.1 and Proposition 2.2

The commutant of the unitary tensor power is the span of place permutations, in all positive dimensions. Linear independence in small dimensions is not required.

## P3-RR

[Complex Analysis on Riemann Surfaces, Harvard Math 213b](https://math.berkeley.edu/~ianagol/complexriemann.pdf#page=43) · Corollaries 8.9–8.10, Theorem 9.2, §12 and Theorems 12.2, 12.4

Geometric Riemann–Roch and the smooth Abel map to the degree-zero Picard torus of a compact Riemann surface. Used for the auxiliary pencil, with no numerical conditioning assertion.

## P3-LAT

[Milnor, On Lattès maps](https://arxiv.org/pdf/math/0402147#page=11) · §§3–4, Corollary 4.5, Figures 2–4

Cyclic flat torus quotients and their cone orders. The division grid, local deformation bounds and replica passports are proved separately.

## P8-AOSS

[Anari, Oveis Gharan, Saberi and Srivastava, Approximating the Largest Root and Applications to Interlacing Families](https://arxiv.org/pdf/1704.03892#page=11) · §3, p. 11, construction around Lemma 3.8

Chebyshev perturbations for finite-degree nonnegative real roots with matching leading coefficients. Context for moment matching. The fixed-floor noisy multiscale construction is proved locally.

## P5-STEIN

[Steinmetz, A unified approach to the Painlevé Transcendents](https://arxiv.org/pdf/1601.04031#page=3) · §1 (I), (II), (IV), (1)–(2), §2 opening, Proposition 2.1, Remark 2.1 and §2.3(a)–(b)

For transcendental solutions of I, II and IV the exterior pole discs have respective radii proportional to $|p|^{-1/4},|p|^{-1/2},|p|^{-1}$ and are disjoint for small factor. Off-disc growth powers are $1/2,1/2,1$. Proximity is $O(\log r)$. Also fixes the equation and local-series conventions.

## P5-HZ

[Hone, Ragnisco and Zullo, Properties of the series solution for Painlevé I](https://arxiv.org/pdf/1210.6822#page=8) · Equations (16), (23) and discussion immediately after (23)

Prior Painlevé I partial fractions and pole sums in shifted coordinates. The contour estimate and inverse applications here are derived separately.

## P6-JP

[Jenčová and Petz, Sufficiency in quantum statistical inference](https://arxiv.org/pdf/math-ph/0412093#page=24) · §6, Theorem 8, pp. 24–25, equation (29)

Equality in strong subadditivity for faithful normal states on Hilbert tensor products with finite entropies gives a countable block decomposition of the middle factor.

## P6-HJPW

[Hayden, Jozsa, Petz and Winter, Structure of states which satisfy strong subadditivity of quantum entropy with equality](https://arxiv.org/pdf/quant-ph/0304007#page=4) · Theorem 6 and §VII

Finite-dimensional middle-system equality theorem, for comparison. An arbitrary infinite-dimensional middle factor needs a further argument.

## P3-Runge

[Fornæss, Forstnerič and Wold, Holomorphic approximation](https://users.fmf.uni-lj.si/forstneric/papers/2020Approximation.pdf#page=10) · §2, Theorem 4, PDF p. 10, citing Royden (1967), Theorem 10 for compact surfaces

Approximate a function holomorphic near a compact set of a Riemann surface uniformly there by meromorphic functions on the surface, allowing poles off the set. Used on a finite union of annuli in a compact double.

## P2-Muntz

[Borwein and Erdélyi, the full Müntz theorem in C[0,1] and L1[0,1]](https://people.tamu.edu/~terdelyi/papers-online/Fullmuntz.pdf#page=6) · Theorems 2.1–2.2 and §4, PDF p. 6, proof of Theorem 2.2

Classical density and Hilbert-space approximation for powers. The integer-exponent weighted variant and analytic uniqueness criterion are derived directly.

## P6-HAST

[Hastings, An Area Law for One Dimensional Quantum Systems](https://arxiv.org/pdf/0705.2024#page=1) · Theorem on pp. 1–2, (2)–(4)

Uniform prefix entropy bound for finite-dimensional nearest-neighbour chains with uniformly bounded interaction and a unique uniformly gapped ground state. P6-GAP folds each ring before applying the chain result.

## P6-NS

[Nachtergaele and Sims, Lieb–Robinson Bounds and the Exponential Clustering Theorem](https://arxiv.org/pdf/math-ph/0506030#page=5) · §§3.1–3.2 and Lemma 1

Method of iterated commutators and a Gaussian gap filter. The interval-uniform estimate needed for rings in P6-GAP is derived there directly.

## P7-KRF

[Krajnik, freezing and fusion of spatial transfer columns](https://arxiv.org/pdf/2612.05902#page=30) · §§4.1–4.4, (4.1)–(4.42), and Appendix C (C.1)–(C.12)

Preprint. Shifted column commutativity, freezing, exchange and residue argument for the Bernoulli reservoir. Re-derived in P7-FR and P7-STAT as input to the polarized expansion.

## P5-LW

[Liechty and Wang, Two Lax systems for the Painlevé II equation, and two related kernels in random matrix theory](https://arxiv.org/pdf/1601.01603#page=3) · §1.1, (1.5)–(1.12), Figure 1

Homogeneous Flaschka–Newell system, its cubic exponential and right jump convention. Phase V derives the additional residue term and the inverse argument separately.

## P5-DM

[Dubrovin and Mazzocco, On the Reductions and Classical Solutions of the Schlesinger Equations](https://arxiv.org/pdf/math/0610327#page=14) · §2, Levelt form (2.10), Definition 2.3, Definition 2.5 and Lemma 2.6

Classical local and global connection conventions for Fuchsian systems, including resonances. Phase V spells out the filtration quotient and the global basis used in each application.

## P2-JC

[Jia and Capel, a generic quantum Wielandt inequality](https://arxiv.org/pdf/2301.08241#page=8) · Theorem 1 and Corollaries 1–2

Context for logarithmic generic spanning length and matrix product injectivity. The two-matrix, power-of-two instance is proved directly.

## P2-PG

[Pérez-García, Verstraete, Wolf and Cirac, matrix product state representations](https://arxiv.org/pdf/quant-ph/0608197#page=16) · §3.2.4, condition C1, and §4.1, Theorem 10

Finite periodic parent uniqueness for an injective translation-invariant matrix product representation. No uniform gap for size-dependent tensors is assumed.

## P3-BNT

[Bantay, Orbifoldization, covering surfaces and uniformization theory](https://arxiv.org/pdf/hep-th/9808023#page=4) · Equations (7)–(10) and the discussion of the marked subgroup

The higher-genus permutation orbifold expression as a sum over homomorphisms weighted by inverse group order. An Euler scale must be removed for the sphere-normalized convention.

## P3-ORB

[Bantay, The orbifold transform and its applications](https://arxiv.org/pdf/0705.2323#page=5) · §§3–4, equations (22) and (27), Appendix A

Successive transforms by permutation groups, wreath products and the formal exponential sum. No discrete torsion in these formulas.

## P6-ANN

[cft-anyons, The lattice annulus of a central puncture](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/annulus-lattice.md#L9-L24) · Revision 6765e25, §1, (S), (T), (P)

Pinned spherical trace and bending conventions. No annular theorem or dynamical assumption imported.

## P6-L3

[cft-anyons, Seam paths split into punctures](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/tube-paths.md#L9-L37) · Revision 6765e25, §§1–2, path norm and embedding

Pinned orientation and normalizations for regular closed paths. The unit-puncture embedding used here is reproved in P6-PATH.

## P5-SHIM

[Shimomura, Proofs of the Painlevé property for all Painlevé equations](https://www.jstage.jst.go.jp/article/math1924/29/2/29_2_159/_pdf#page=2) · Japan. J. Math. 29 (2003), p. 160, Theorem 1.1

Global meromorphic continuation in the plane for equations I, II and IV. Other equations have the covering domains specified in that theorem.

## P5-BCG

[Bertola, Chavez-Heredia and Grava, Exactly solvable anharmonic oscillator, degenerate orthogonal polynomials and Painlevé II](https://arxiv.org/pdf/2203.16889#page=8) · §2, (2.1)–(2.10), Proposition 2.1 and §2.1 (2.15)–(2.17)

Prior Jimbo–Miwa pole reduction and Laurent convention. The radial quartic and marked line in Phase V use a different Lax system and are derived there.

## P6-PR44

[cft-anyons, Annular controls, failed joins](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/reconstruction/annular-controls.md#L49-L102) · Revision 6765e25, §2, PR44.2

Comparison only. A Morita transport construction with a penalty and longer-ring comparison. P6-SPIN works directly at the same size on the regular height space.

## P5-MAS

[Masoero, Painlevé I, Coverings of the Sphere and Belyi Functions](https://arxiv.org/pdf/1207.4361#page=7) · §3, (3.1)–(3.3), Lemma 1 and Theorems 1–3

Classical pole correspondence and Stokes data of the cubic oscillator in the convention with time term $-z$. Phase V derives an explicitly lifted frame in the $+z$ convention.

## P6-EJ

[Evans and Jones, An operator algebraic approach to fusion category symmetry on the lattice](https://arxiv.org/pdf/2507.05185#page=35) · §5, Definition 5.8 and Corollary 5.15

Context for categorical gaplessness of a pure symmetric state via its associated algebra. No assertion identifying that notion with a uniform finite-ring spectral gap is used.

## P3-Torelli

[Milne, Jacobian Varieties](https://jmilne.org/math/xnotes/JVs.pdf#page=38) · §12, Theorem 12.1(a), with the complex analytic formulation in P3-RR §12, Theorems 12.16–19

Complete smooth connected complex curves are determined up to isomorphism by their principally polarized Jacobians. Both the positive form and the signed alternating form enter the use here.

## P5-BOTH

[Bothner, A Riemann–Hilbert approach to Fredholm determinants of Hankel composition operators](https://arxiv.org/pdf/2205.15007#page=5) · §2.1, (10)–(16), Lemma 2.2 and §3

Forward second logarithmic derivative identity for additive Hankel compositions under the regularity and domination assumptions there. Phase V rederives the symmetric version in its own class.

## P2-CL

[Chang and Lin, on exotic consistent anomalies in 1+1 dimensions](https://arxiv.org/pdf/2009.07273#page=10) · §2.2, equations (2.30)–(2.36), Lesson 2.1

Flat-torus constant modular multipliers and the quantization distinction for positive square trace. No construction of an anomalous spin-chain sewing or general frame is assumed.

## P5-CCG

[Cafasso, Claeys and Girotti, Fredholm determinant solutions of the Painlevé II hierarchy](https://arxiv.org/pdf/1902.05595#page=3) · v2, (1.1)–(1.7), Theorem 1.1, (2.21)–(2.27), Propositions 2.3 and 2.5, Appendix A

Real odd phase deformations and thinning in $(0,1]$. These fix the higher Airy kernel, hierarchy conventions and constant jumps for comparison. Complex continuation and inverse claims here use independent arguments.

## P3-Bertini

[Stacks Project, Bertini theorems](https://stacks.math.columbia.edu/tag/0G4F) · Lemma 37.32.3, tag 0G4F

Geometric irreducibility of a general hyperplane section with the stated codimension hypotheses. Used for a projective embedding in dimension at least two over the algebraic closure.

## P3-DM

[Deligne and Mumford, The irreducibility of the space of curves of given genus](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1969c--IrredModCurves-Deligne-Numdam.pdf#page=5) · §1, construction of the tricanonical Hilbert scheme and universal curve, and §3, pp. 93–96

Geometric irreducibility of the parameter space for smooth tricanonically embedded curves of genus at least two in characteristic zero. Only smooth fibres are used.

## P2-BOS

[Benjamin, Ooguri, Shao and Wang, twist gap and global symmetry in two dimensions](https://arxiv.org/pdf/2003.02844#page=8) · §2, equations (2.12)–(2.17)

The compact boson in the self-dual-radius-one convention has momentum and winding charges and the stated vertex weights. Used to distinguish two markings of the same theory.

## P7-TV

[Torosov and Vitanov, evolution of superpositions through a level crossing](https://doi.org/10.1103/PhysRevA.84.063411) · §III B, equations (15)–(20), pp. 063411-3–4

Demkov–Kunike and Allen–Eberly pulse conventions, their transition probabilities, the limiting linear crossing and the role of phases. P7-PULSE specifies its own end frames.

## P7-GAUSS

[NIST DLMF, Gauss hypergeometric connection](https://dlmf.nist.gov/15.10#E21) · §15.10(ii), equations (15.10.11)–(15.10.14) and (15.10.21)

Principal branches at zero and one with nonintegral exponent differences, continued along the interior real interval.

## P7-GAMMA

[NIST DLMF, Gamma identities and sectorial asymptotics](https://dlmf.nist.gov/5.11#E13) · §5.5 (5.5.1), (5.5.3), (5.5.5) and §5.11 (5.11.1), (5.11.13)

Recurrence, reflection, duplication and shifted Gamma ratios off the negative axis.

## P6-PR1

[cft-anyons, Reconstructing a fusion category from a critical chain](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/reconstruction/principle.md#L13-L71) · Revision 6765e25, §§1–2 and §6

Pinned definitions of the joint puncture tests, common subtraction, frequency convention and regular-height inclusion. PR1 is conditional, PR0 asks for existence for every nontrivial category.

## P4-KLM

[Kawahigashi, Longo and Müger, Multi-interval subfactors and modularity of representations in CFT](https://arxiv.org/pdf/math/9903104v2#page=24) · Theorem 33, Corollaries 37 and 39, PDF pp. 24–27

Complete rationality with modular PCT in the line setting gives the index sum, braiding conclusion and sector decomposition of that paper. These assumptions are not consequences of positive cylinder traces alone.

## P3-MT

[Moser and Tardos, A constructive proof of the general Lovász local lemma](https://arxiv.org/pdf/0903.0544#page=3) · Theorem 1.2

Finite independent variables and failed tests with the dependency graph of overlapping variables. Gives existence and an expected resampling count under the local product inequalities.

## P2-Orb

[Ginsparg, orbifold projections and boundary conditions](https://arxiv.org/pdf/hep-th/9108028#page=60) · §8, equations (8.15)–(8.17) on PDF pp. 60–61

The invariant projection is a temporal average. Turning the torus exchanges the cycle labels and the full orbifold prescription includes spatial twists. A phase-free transformation is an explicit hypothesis.

## P7-BT

[Bertola and Tovbis, focusing NLS at gradient catastrophe](https://arxiv.org/pdf/1004.1828#page=43) · Definitions 2.1–2.3, (3-44), Corollary 3.2 (3-49), Theorems 4.1, 5.2 (5-19), 6.2–6.3 and (6-42)–(6-48)

Solitonless admissible scattering data and a nondegenerate catastrophe. P7-NLS states its coordinate accuracy and additive inner and outer estimates explicitly, using no relative estimate at zeros.

## P4-L75

[cft-anyons, Full conformal nets from chiral input and a local extension](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/categorical-full.md#L17-L75) · Revision 6765e25, §1 equation (1), Proposition 2.2 equation (2), proof lines 94–99

Context for the vacuum decomposition and two-interval index of a full local irreducible commutative Q-system extension over completely rational chiral inputs. Analytic high-temperature character asymptotics are a separate hypothesis.

## P4-PR8

[cft-anyons, Can the physical inclusion recover the fusion category itself?](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/reconstruction/inclusion.md#L150-L217) · Revision 6765e25, §§4–5, D4 and D5

The field-space orientation, proof under the additional D1–D3 inputs identifying the canonical algebra, and the right-module order. Abstract extensions need their own identification of the charged functor.

## P3-MCM

[McMullen, Complex Dynamics and Renormalization](https://legacy-www.math.harvard.edu/~ctm/papers/home/text/papers/real/real.pdf#page=23) · §§2.1–2.2, 2.6, 2.9 and Appendix A, Theorem A.2

Uniformization, annulus modulus, quasiconformal distortion and the collar models. A separate elementary argument fixes the small numerical threshold used here.

## P2-LMF

[LMFDB, Belyi map orbit 6T16-6_6_3.1.1.1-a](https://www.lmfdb.org/Belyi/6T16/6/6/3.1.1.1/a/) · Curve, planar model, and Map, scalar multiple of the second coordinate

Source of the degree-six example. With the square of the displayed cubic generator, normalization of the planar quadratic gives the cubic used in P2-I. The ramification and lack of mirror symmetry are checked independently of the listed embeddings.

## P5-AIMATCH

[NIST DLMF, Airy connection and asymptotic formulas](https://dlmf.nist.gov/9.7#ii) · §9.7(ii), (9.7.5)–(9.7.6), coefficients (9.7.2), and §9.2(v) (9.2.12)

Airy and derivative sector expansions away from the negative axis, and the linear identity for the three rotated solutions. Used in the local endpoint matrix.

## P6-MTW

[Morinelli, Tanimoto and Weiner, Conformal covariance and the split property](https://arxiv.org/pdf/1609.02196#page=5) · §2, axioms 1–6, consequences 7–12 and equation (1), Theorem 5.4

Möbius and diffeomorphism covariant chiral nets on the circle. Automatic split and the standard vacuum properties in this setting, with no inference for nonchiral cylinder nets.

## P4-CA1

[cft-anyons, Does a uniform joint gap make every charge locally accessible for a transfer?](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/reconstruction/charged-probes/charged-access.md#L7-L38) · Revision 6765e25, §1, CA1 equation (1) and steps 1–2

Context for a bounded doubled matrix test evaluating the normalized squared modulus of a particular charged component. Mixed operations and an overall phase reference need their own access argument.

## P6-BKLR

[Bischoff, Kawahigashi, Longo and Rehren, Tensor categories and endomorphisms of von Neumann algebras](https://arxiv.org/pdf/1407.4793#page=9) · §2.2, equations (2.2.1)–(2.2.2) and the displayed index formula on p. 9

Conjugates of normal homomorphisms of infinite factors, standard pairs and dimension squared equal to minimal index.

## P5-DIK

[Deift, Its and Krasovsky, Asymptotics of the Airy-kernel determinant](https://arxiv.org/pdf/math/0609451#page=2) · Theorem 1, (1)–(3), PDF p. 2

The ordinary determinant on $(-s,\infty)$ at unit amplitude has logarithmic constant $(\log2)/24+\zeta_{\rm R}'(-1)$ as $s\to+\infty$. The higher-order constants are not inputs.

## P4-DMNO

[Davydov, Müger, Nikshych and Ostrik, The Witt group of non-degenerate braided fusion categories](https://arxiv.org/pdf/1009.2117v2#page=9) · §§3.2–3.4, Lemma 3.5, Example 3.6, equation (16), Lemma 3.9 and Remark 3.10

Connected étale algebras, the two right-module tensor orders, and the canonical centre examples. Use the minus convention with its explicit inverse braiding.

## P4-DAV

[Davydov, Bogomolov multiplier, double class-preserving automorphisms and modular invariants](https://arxiv.org/pdf/1312.7466#page=10) · §3.1 and §4.1

Context for cocycles invisible on commuting pairs and the distinction between an underlying object and a labelled multiplication. The specific finite group and commutator calculation in P4-BLIND are given directly.

## P3-Elliptic

[Mustaţă and Horawa, Math 731 Hodge Theory](https://people.maths.ox.ac.uk/horawa/math_731_Hodge.pdf#page=55) · Theorem 5.20

The smooth image of a self-adjoint elliptic differential operator on a compact oriented manifold without boundary is the orthogonal complement of its kernel. Applied to the scalar Poisson equation and a bundle Laplacian.

## P6-MUG

[Müger, From subfactors to categories and topology II](https://arxiv.org/pdf/math/0111205#page=2) · Theorems 1.2 and 6.4, PDF pp. 2 and 44

The center of a unitary fusion category is modular. Its global dimension is the square of the input global dimension.

## P6-DHR

[Bischoff et al., DHR endomorphisms and braiding](https://arxiv.org/pdf/1407.4793#page=76) · §§5.1.2–5.1.3, equation (5.1.1)

Local transporters, conjugates and the positive exchange convention moving the first charge to the right.

## P6-KLINE

[Kawahigashi, Longo and Müger, line and circle sectors](https://arxiv.org/pdf/math/9903104v2#page=38) · Definition 8, Corollary 40 and Proposition 50

Transportable localized sectors on the line give circle sectors under strong additivity and duality. Positive-energy Möbius covariance in the completely rational conformal setting.

## P6-UR0

[cft-anyons, The realisation conjecture](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/realisation/conjecture.md#L5-L17) · Revision 6765e25, §1

Problem statements only. UR0 asks for a completely rational chiral center realization for every unitary fusion input. The action and two-dimensional statements have separate targets.

## P7-KRR

[Krajnik, rare particle hierarchy on the cubic scale](https://arxiv.org/pdf/2612.05902#page=53) · §§5.4–5.5, (5.43)–(5.58) and (5.65)–(5.68), Appendix D (D.1)–(D.5)

Preprint. Fixed-anisotropy counting coefficients, conditioned position densities, confluent Gram constants and matching by successive limits. The full postselected spin state is an additional probe.

## P4-L94

[cft-anyons, Can one lattice prescription realise both chiral and full conformal nets?](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/uniform-inverse.md#L7-L72) · Revision 6765e25, §§1–2, especially lines 11–34 and 66–72

Conditional vacuum realization from a supplied conformal net with its time-zero, covariance, finite-index, heat and specified sector inputs. No fixed-interaction or replica-regulator output.

## P4-PR9

[cft-anyons, Can the physical line defects themselves carry the input fusion category?](https://github.com/tobiasosborne/cft-anyons/blob/6765e25b8c30acb3d1fc5a60ea1613c561e79c64/research/reconstruction/seams.md#L128-L214) · Revision 6765e25, §§3–4, S-C and S-D

Composition of one-sided endomorphisms in the indicated dual-seam convention and a relative classification with prescribed restrictions to the word net. Requires the common extension and puncture inputs.

## P1-AGIK

[Aharonov, Gottesman, Irani and Kempe, the power of quantum systems on a line](https://arxiv.org/pdf/0705.4077#page=7) · §§2–4, particularly PDF pp. 7–8 and 14–16

History-state propagation and detection of illegal configurations in one dimension. Context for the separate finite sweep construction.

## P1-CLN

[Caha, Landau and Nagaj, the Feynman–Kitaev computer’s clock](https://arxiv.org/pdf/1712.07395#page=7) · §2.4, equations (18)–(20), and §2.4.2

Geometrically biased history amplitudes and the distinction between a path Hamiltonian and extra input checks. The local rule set and the near-zero trial subspace are proved separately.

## P5-KS

[Korotkin and Samtleben, Generalization of Okamoto’s Equation to Arbitrary 2 × 2 Schlesinger System](https://doi.org/10.1155/2009/461860) · §1, (1.1)–(1.5), §3, Theorem 3.1, (3.4)–(3.9) and concluding discussion

Prior expression of trace invariants via scalar derivatives and higher Okamoto equations. Phase V uses independent positions and fixes its trace and Hamiltonian convention explicitly.

## P6-BKL

[Bischoff, Kawahigashi and Longo, Characterization of 2D rational local conformal nets and its boundary conditions](https://arxiv.org/pdf/1410.8848#page=33) · §6.1 and Proposition 6.4

Chiral local finite irreducible extensions and commutative irreducible Q-systems in the localized DHR category. The finite-index comparison uses the chiral hypotheses.

## P6-QSYS

[Bischoff et al., Q-systems and extensions](https://arxiv.org/pdf/1407.4793#page=21) · §3.1, (3.1.1)–(3.1.4), §3.2, (3.2.1), Theorem 3.11, Remark 3.12 and §5.2.1

Standard conjugate normalization, extension generator, charged intertwiners and localization of the Q-system construction.

## P6-GUI

[Gui, On a Connes fusion approach to finite index extensions of conformal nets](https://binguimath.github.io/Files/2021_Extensions.pdf#page=16) · Theorems 2.6, 2.12 and 5.7

Extension construction and covariance for a finite-index local extension of an irreducible conformal base.

## P6-LONGO

[Longo, Conformal subnets and intermediate subfactors](https://arxiv.org/pdf/math/0102196) · Lemma 22 and Theorem 24

Finite-index conformal inclusions transfer complete rationality, with the smaller two-interval index equal to the larger one times squared interval index.

## P3-Tan

[Tanigawa, Holomorphic families of geodesic discs in infinite dimensional Teichmüller spaces](https://doi.org/10.1017/S0027763000004128) · §2, pp. 118–119, canonical projection and integrable quadratic differentials

The general setup for hyperbolic Riemann surfaces, including finite type. The Beltrami unit ball projects holomorphically to Teichmüller space. No infinite-dimensional rigidity assertion is used.

## P3-TMET

[Antonakoudis, Isometric disks are holomorphic](https://arxiv.org/pdf/1510.07335#page=4) · PDF pp. 3–4, Teichmüller space and Teichmüller metric

Finite-type marking and orbifold conventions, Bers coordinates, cotangent pairing with integrable quadratic differentials and the Teichmüller–Kobayashi metric. Used as classical background.

## P6-MANIN

[Davydov, Müger, Nikshych and Ostrik, Lagrangian algebras and fusion categories](https://arxiv.org/pdf/1009.2117#page=16) · §4, Corollary 4.1 and Proposition 4.4, with (16)

Correspondence between fusion categories and nondegenerate braided categories marked by a Lagrangian algebra, using right modules with minus tensor order.

## P6-REUT

[Reutter, Uniqueness of unitary structure for unitarizable fusion categories](https://arxiv.org/pdf/1906.09710#page=2) · Theorem 5

A braided monoidal equivalence between unitary braided fusion categories can be made unitary.
