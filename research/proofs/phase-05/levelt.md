# P5-LEVELT · What is missing from ordinary local monodromy?

[Register](../../dag.md) · Proposed

**Inputs.** In rank $r\ge1$ fix a local parameter $z$, a branch on a
slit disc about zero, an ordered multiset of residue eigenvalues with
their **actual** integer shifts and a continued solution basis. Consider
a fundamental matrix $Y$ for
$$
 zY'=(R+\sum_{j\ge1}A_jz^j)Y ,
$$
with convergent coefficient series and arbitrary complex residue $R$.
Compare frames modulo **left** multiplication by a single-valued
holomorphic invertible germ through zero. Use right monodromy $Y\mapsto
YM$ about a positive turn. For the classical Levelt form and equivalent
connection data see [P5-DM](../../glossary.md). A derivation in the
present conventions follows. No other result ID is used.

**Output.** The exact local class is given by the exponent multiset,
$M$ and, on each generalized eigenspace for $e^{2\pi i d}$, an
$M$-invariant decreasing filtration indexed by the exponents
$d+\mathbb Z$. The graded dimensions are their given multiplicities.
Equivalently retain a finite nilpotent factor and a connection matrix
with the gauge below. Without two distinct exponents congruent modulo
$\mathbb Z$ no filtration choice is needed.

**⟨1⟩1.** There are a holomorphic invertible $P(z)$, a diagonal
$D=\operatorname{diag}(d_i)$ listing the exponents, a constant
invertible $C$ and a nilpotent $N$ such that
$$
 Y=P(z)z^D z^N C,\qquad
 N=\sum_{m\ge0}N_m,\qquad [D,N_m]=mN_m .
 \tag{1}
$$
In a Jordan basis for $R$ one may take $P(0)=I$,
$R=D+N_0$.

> **⟨2⟩1.** In that basis the coefficients of $P=I+\sum P_jz^j$
> and of the $N_m$ can be solved successively.
>
> **Proof.** Write $P_0=I$. At index $j>0$ the equation for
> $P$ reads
> $$
> (j-\operatorname{ad}R)P_j=
> \sum_{l=1}^j A_lP_{j-l}
> -\sum_{m=1}^{j-1} P_{j-m}N_m-N_j .
> $$
> Decompose matrices according to eigenvalues of $\operatorname{ad}D$.
> Choose $N_j$ to be the component of the preceding two sums
> (with signs) of weight $j$ and set that component of $P_j$ to
> zero. The remaining operator is invertible, since
> $\operatorname{ad}N_0$ is nilpotent and preserves the weights.
> There are only finitely many positive integer weight spaces.
>
> **⟨2⟩2.** This construction converges.
>
> **Proof.** For large $j$ the inverse is bounded by $2/j$ in any
> fixed induced operator norm, by the geometric series. Take small
> $t>0$ inside the coefficient radius and set
> $B=\sum_{l\ge1}(\|A_l\|+\|N_l\|)t^l$. For all sufficiently
> large $j$, $t^j\|P_j\|\le (2B/j)\max_{k<j}t^k\|P_k\|$.
> Thus these terms stay bounded and $P$ converges on $|z|<t$.
> The bound is uniform for common initial bounds, $B$ and a common
> inverse bound beyond a fixed index.
>
> **⟨2⟩QED.** The positive weights raise exponents by integers,
> and the weight-zero part is nilpotent in each equal-exponent
> block. Ordering each congruence class makes the sum block triangular,
> hence nilpotent. Since $z^DNz^{-D}=\sum z^m N_m$, direct
> differentiation proves (1), with $C$ the constant right connection
> to the chosen solution basis. Undo any preliminary left basis change.

**⟨1⟩2.** The data of the output are
$$
 M=C^{-1}e^{2\pi iD}e^{2\pi iN}C,\qquad
 \mathcal L_t=C^{-1}\operatorname{span}\{e_i:d_i-t\in\mathbb Z_{\ge0}\}
 \tag{2}
$$
for $t$ in each congruence class.

**Proof.** The two constant monodromy factors commute, since the
weights in (1) are integers. This proves the first formula and
invariance of the indicated filtration. If two frames with the
same ordered $D$ have equal $M$, put $T=C_2 C_1^{-1}$. Uniqueness
of the semisimple and unipotent parts of a complex invertible matrix,
and the finite logarithm on unipotents, give
$$
 [T,e^{2\pi iD}]=0,\qquad N_2T=TN_1 .
$$
Thus the ratio of the two frames is
$P_2 z^D T z^{-D}P_1^{-1}$. It extends holomorphically and invertibly
exactly when
$$
 T_{ij}=0\quad\text{unless}\quad d_i-d_j\in\mathbb Z_{\ge0}.
 \tag{3}
$$
Indeed, the surviving entries before multiplication by the $P$'s
are integral powers and the determinant is the nonzero constant
$\det T$. Condition (3) is precisely equality of the filtrations in
(2). Conversely a holomorphic invertible left ratio forces equal
monodromies and conjugate residues. After ordering exponents the
same argument applies. This proves both the gauge criterion and
independence of choices in ⟨1⟩1.

**⟨1⟩3.** All filtrations of the stated kind are locally realizable.

**Proof.** Given the exponents and $M$ with matching generalized
eigenspace dimensions, choose coordinates $C$ taking the filtrations
to the flags on the right of (2). The semisimple part of $CMC^{-1}$
is $e^{2\pi iD}$. Its unipotent part has logarithm $2\pi iN$
preserving the flags and congruence blocks. Thus $N$ has only the
nonnegative integer weights in (1). Set $P=I$ there. Its coefficient
is $(D+\sum z^m N_m)/z$, a regular singular system with the required
exponents and data. A separately specified residue conjugacy class
would also have to agree with $D+N_0$.

**⟨1⟩4.** In rank two with distinct exponents separated by a positive
integer, the only possible extra datum is the line of larger exponent.

**Proof.** Formula (2) reduces to that line. A nonscalar Jordan
monodromy has a unique invariant line. Scalar monodromy preserves
every line. For instance $D=\operatorname{diag}(1,0)$ and $N=0$
give identity monodromy for every $C$, but changing $C^{-1}\mathbb C e_1$
changes the class by ⟨1⟩2. Coincident exponents have no intermediate
step in the filtration.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the finite local description in any
rank. Step ⟨1⟩4 records the precise rank-two exception. Allowing a
constant right change of the continued global solution basis
conjugates every $M$ and transports every filtration by the inverse
basis matrix, simultaneously. This is separate from changing local
Levelt representatives. Local realizability gives no global
Riemann–Hilbert existence statement.
