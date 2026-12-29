# P2-T · Is every square-lift word a positive transfer trace at finite size?

**Inputs.** An arbitrary normalized pure spin vector $\psi_N$ on the
three finite arc Hilbert spaces, in the [replica](../../glossary.md#replica)
convention. Use the square [P3-periods](../../glossary.md#p3-periods)
word at $L=\langle d,b+ai\rangle$, $d,a\ge1$, $b\in\mathbb Z$.
Imports are [R1](../replicas.md) and [P3-TORUS](../phase-03/torus.md)
(1), ⟨1⟩4,6–7. Only the finite word and its sheet labelling are needed.
There is no continuum hypothesis, time evolution or limit.

**Output.** On $d$ copies of the space of paired $C$ indices there
is a **positive** operator $T_{N,d}$ independent of height and twist,
commuting with the cyclic right shift $U_d$. The normalized overlap is
$$
 R_N(d,a,b)=\frac{W_N(L)}{W_4^{ad}}
       =\operatorname{Tr}(T_{N,d}^{\,a} U_d^{\,b}).
 \tag{1}
$$
With $M_{N,k}=\operatorname{Tr}\Omega_N^k$,
$$
 \operatorname{Tr}T_{N,d}=M_{N,d},\qquad
 |R_N(d,a,b)|\le R_N(d,a,0)=R_N(a,d,0)
 \le\min(M_{N,d}^a,M_{N,a}^d)\le1 .
 \tag{2}
$$
The Fourier coefficients in $b$ are positive power sums of actual
eigenvalue sublists, including their first moments. Consequently all
orders at one width probe **one** joint finite spectrum. The operator
$T_{N,1}$ has the nonzero spectrum of $\Omega_N$.

**⟨1⟩1.** Each lattice cell is a four-matrix trace on $B$.

**Proof.** Write $r\in\mathbb Z[i]/L$ and $k\in\mathbb Z/4$.
Set
$$
 (R_{xy})_{ij}=\sum_\alpha\psi_{\alpha i x}
                           \overline{\psi_{\alpha j y}},
 \qquad R_{yx}=R_{xy}^\dagger .
$$
Here $x,y$ index $C$, $i,j$ index $B$ and $\alpha$ indexes $A$.
The letter $R_{xy}$ denotes a local matrix, distinct from the scalar
$R_N(d,a,b)$. At $(r,k)$ the $A$ index is shared while the bra uses
the $B$ index from $(r,k+1)$ and the $C$ index from $(r+i^k,k+2)$,
where $i$ in $i^k$ is the imaginary unit. Pair the $C$ labels on
the east link as $(c_{r,0},c_{r+1,2})$ and on the north link as
$(c_{r,1},c_{r+i,3})$. Denote these by $e,n$, and the east and
north pairs of the western and southern neighbours by $w,s$.
Summing the four cyclic $B$ indices at $r$ gives
$$
 \operatorname{tr}_B(R_e R_n R_w^\dagger R_s^\dagger).
 \tag{3}
$$
Each original $C$ label appears in exactly one link pair, also on
a loop with identical endpoint cells. This reindexing retains both
slots even on a self-loop.

**⟨1⟩2.** Horizontal contraction gives a positive local kernel on
paired $B$ indices.

**Proof.** Expand (3) as
$$
 \sum_{i,j,k,l} R_e[i,j]\,R_n[j,k]\,
       \overline{R_w[l,k]}\,\overline{R_s[i,l]} .
$$
The east link of position $x$ is the west link of $x+1$. Its sum
couples row indices $(i_x,l_{x+1})$ to column indices $(j_x,k_{x+1})$
by the matrix
$$
 K_{il,jk}=\sum_{u,v} R_{uv}[i,j]\overline{R_{uv}[l,k]}
     =(V V^\dagger)_{il,jk},\qquad
 V_{il,\alpha\beta}=\sum_u\psi_{\alpha i u}
                                     \overline{\psi_{\beta l u}} .
 \tag{4}
$$
For the last equality insert the definition of $R$ and group
the sums over $u$ and $v$ separately. In particular positivity is
for the displayed pairing of indices, which matters in this step.

**⟨1⟩3.** A row with bottom labels $\mathbf s$ and top labels
$\mathbf n$ has matrix $W_4^d T_{N,d}$, where
$$
 F_{ij,uv}^{\rm row}=R_{uv}[i,j],\qquad
 T_{N,d}=W_4^{-d}(F^{\rm row\,\otimes d})^\dagger
       P^\dagger K^{\otimes d}P F^{\rm row\,\otimes d}.
 \tag{5}
$$
Here $F^{\rm row\,\otimes d}$ denotes $(F^{\rm row})^{\otimes d}$
and $P$ sends the basis configuration $((j_x,k_x))_x$ to
$((j_x,k_{x+1}))_x$, indices modulo $d$.

**Proof.** The top factors in ⟨1⟩2 form the columns of the tensor
power of $F^{\rm row}$, the bottom factors its adjoint, and (4)
gives the intervening product after the indicated permutation.
Thus (5) is positive since $W_4>0$ by R1. All tensor powers
intertwine simultaneous cyclic shifts, and $P$ commutes with them.
This proves $[T_{N,d},U_d]=0$. The finite matrix $F^{\rm row}$
in (5) is defined here from the unsquared reduction on $BC$.

**⟨1⟩4.** Vertical closure gives exactly the **positive** exponent
$b$ of $U_d$ in (1).

**Proof.** A top link in column $x$ of the last row reaches column
$x-b$ of the first row since $b+ai\in L$. Thus the final top
configuration equals $(s_{x-b})_x$ if the initial bottom one is
$(s_x)_x$. This is $U_d^b|\mathbf s\rangle$ for
$U_d|\mathbf s\rangle=|(s_{x-1})_x\rangle$. Sum the matrix entries
of the product of $a$ rows between these endpoints, including for
$a=1$. The sum is the trace in (1), with $W_4^{ad}$ restored before
normalization.

**⟨1⟩5.** Equation (2) and the spectrum at width one follow.

**Proof.** The basis $(d,i)$ gives precisely the R1 rectangle at
order $d$, so (1) at $a=1,b=0$ gives the first identity. Rotation
by $i$ exchanges the two axes of an unskewed sublattice. The sheet
bijection $(r,k)\mapsto(ir,k+1)$ intertwines all three permutations,
so $R_N(d,a,0)=R_N(a,d,0)$ without a modular-trace assumption.
Diagonalize the positive row simultaneously with the unitary shift.
The triangle inequality and
$\sum_j t_j^a\le(\sum_j t_j)^a$ for $t_j\ge0$ give the rest.
At $d=1$ all positive power sums equal those of $\Omega_N$.
Largest eigenvalue extraction by roots, followed by multiplicity
extraction and removal, identifies all nonzero eigenvalues.

**⟨1⟩6.** The projections
$\Pi_{d,r}=d^{-1}\sum_{b=0}^{d-1}e^{-2\pi i br/d}U_d^b$
onto the cyclic characters satisfy
$$
 \frac1d\sum_{b=0}^{d-1}e^{-2\pi i br/d} R_N(d,a,b)
 =\operatorname{Tr}(\Pi_{d,r}T_{N,d}^a)
 =\sum_{j\in I_{N,d,r}} t_j^a\ \ge0 .
 \tag{6}
$$

**Proof.** Apply finite geometric summation in a joint eigenbasis.
The index sublist $I_{N,d,r}$ consists of the shift eigenvalue
$e^{2\pi i r/d}$ and $t_j$ are the corresponding row eigenvalues.
Each lies in $[0,1]$ by (2). Therefore these data also obey every
positive moment and determinant test for a sublist of trace at most
one. The individual twisted traces can be complex.

**⟨1⟩QED.** The local factorization ⟨1⟩1–3 and closure ⟨1⟩4
prove (1). Steps ⟨1⟩5–6 give (2) and the Fourier assertion.

## Scope

A cyclic row character is a finite residue label. Identifying residues
at different widths with the spin of one circle state requires a
relation across widths. No such physical relation was used to prove
(1)–(6). In particular $T_{N,d}$ for $d>1$ generally has trace
strictly below one.
