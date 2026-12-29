# P7-UB · A uniform estimate through the second collision at the free point

**Standing.** Proposed. This estimate treats the regime
$\Delta\ell=O(1)$ as well as $\Delta^2\ell=O(1)$, including
$\Delta=0$. Expanding the normalized scattering factors at nonzero
fixed crossover strength as in [P7-SAD](saddle.md) would introduce
uncontrolled inverse powers at the free point. Here the leading
small-anisotropy determinant cancels by an exact Cauchy identity.

**Inputs.** Let $\ell\to\infty$, $u=1/\ell$, $\rho=2\Delta\ell\ge0$,
$\lambda=\rho^2u$, and $0\le\nu\le1$. In this lemma the letter
$u$ is a small scalar. Take complex vertical coordinates
$\Re a_i=1,\Re b_i=2$ for $1\le i\le k$ and
$R=1+\max_i(|a_i|,|b_i|)$. Restrict imaginary parts to
$[-(\log\ell)^2,(\log\ell)^2]$. Put
$$
\begin{aligned}
 E(c)&=(1-e^{-uc})/u,\qquad c_{ij}=a_i+b_j,\\
 P_{ij}&=\rho e^{-u c_{ij}}+i(e^{-ub_j}-e^{-ua_i})/u,\\
 A_{ij}&=E(a_i+a_j)-i\rho e^{-u a_i},\quad
 B_{ij}=E(b_i+b_j)+i\rho e^{-u b_i},\\
 M_{ij}&=\nu(1-\nu)/E(c_{ij})
         +\nu^2/(E(c_{ij})+u\rho P_{ij}),\\
 T_k&=\frac{\prod_{i,j}P_{ij}}{\prod_{i<j}A_{ij}B_{ij}}
                 \det[M_{ij}/P_{ij}].
\end{aligned}
\tag{1}
$$
In products $i$ as a scalar multiplier denotes the imaginary unit.
These are the rescaled amplitude $\ell^{-k}\mathcal W_k$ of
[P7-STAT](static.md) at $w_i=i e^{-u a_i}, z_i=-i e^{-u b_i}$
and its independent comparison $\det M$. Use the removable
interpretation at $u=0$. Use Gaussian integration over the windows
with measure
$dG_k=\prod_i e^{-c[(\Im a_i)^2+(\Im b_i)^2]}\,d\Im a_i\,d\Im b_i$
for any fixed $c>0$.

**Output.** Set
$$
 L=\begin{cases}
 \lfloor(\log\ell)^{3/4}\rfloor,&\rho\le(\log\ell)^8,\\
 \lfloor\log\ell\rfloor,&\rho>(\log\ell)^8.
 \end{cases}
$$
For $1\le k\le L+1$, uniformly in the input parameters,
$$
 \int |T_k-\det M|\,dG_k\le u C^k k^{k/2},\qquad
 \int |T_k|\,dG_k\le
 \begin{cases}
 C^k e^{-c_1 k^{3/2}},&\rho\le(\log\ell)^8,\\
 C^k k^{k/2},&\rho>(\log\ell)^8 .
 \end{cases}
 \tag{2}
$$
Here $c_1>0$, $C<\infty$ can depend on the Gaussian constant.
In particular $(2^k/k!)\int |T_k|\,dG_k$ at $k=L+1$ decays
faster than every power of $\ell^{-1}$. These are spectral estimates.
The moving-contour justification for a bounded physical $\Delta$
is given in [P7-SECT](rare-sectors.md) ⟨1⟩1.

## Proof

**⟨1⟩1.** At $u=0$ and each fixed $\rho$ the expression in (1)
is exactly $\det[\nu/(a_i+b_j)]$.

**Proof.** Write $x_i=a_i-i\rho/2$, $y_j=b_j+i\rho/2$.
The zero-order $P,A,B$ become $i(x_i-y_j)$, $x_i+x_j$,
$y_i+y_j$. The entries of the remaining determinant are
$\nu/[i(x_i^2-y_j^2)]$. Apply the Cauchy determinant identity
to the squares. The signs from $i^{k(k-1)}$ and the differences
instead of sums cancel. Factoring the Vandermondes of the squares
and cancelling the prefactor gives the Cauchy determinant on
$x_i+y_j=a_i+b_j$. For completeness the Cauchy identity on
$a_i+b_j$ follows by clearing all denominators, factoring the two
Vandermondes by alternation, and evaluating the remaining constant
one by taking the last residue and inducting. The same cancellation
applies on any equal-sized sublists. The distinct real parts ensure
$|P_{ij}(0)|\ge1$ throughout.

**⟨1⟩2.** There is a large-$\rho$ estimate valid pointwise whenever
$\rho\ge C_0(k+1)^2 R^2$ for a sufficiently large absolute $C_0$:
$$
 |T_k|+|\det M|\le C^k k^{k/2},\qquad
 |T_k-\det M|\le u C^k k^{k/2}(k+1)^4 R^4 .
 \tag{3}
$$

> **⟨2⟩1.** Normalize $P,A,B$ by $\rho,-i\rho,i\rho$ respectively,
> put $\sigma=1/\rho$ and treat $u,\sigma,\lambda$ as independent.
>
> **Proof.** Write the normalized factors $\widetilde P,\widetilde A,
> \widetilde B$ by dividing in (1), and use $E+\lambda\widetilde P$
> as the second denominator of $M$. The normalization cancels in
> $T_k$. For $|u|,|\sigma|\le r_*=c_0/((k+1)^2 R^2)$ with small
> absolute $c_0$, the normalized factors are within
> $C c_0/(k+1)^2$ of one. Also $E(c_{ij})=c_{ij}+O(c_0)$.
> For real $\lambda\ge0$ the two denominators have real parts
> bounded below respectively by $2$ and $2+\lambda/2$. For
> complex $|\lambda|\le1$ both are also separated from zero.
> Thus the scalar prefactor is bounded and Hadamard gives the first
> estimate on these polydiscs.
>
> **⟨2⟩2.** At $u=0$ the difference is divisible by $\sigma^2$
> and vanishes at $\lambda=0$.
>
> **Proof.** At $\sigma=0$ the extra prefactor in each matching
> is one. Its log derivative also vanishes, by cancellation of
> $\sum_{i,j\ne\pi(i)}i(a_i-b_j)$ against
> $\sum_{i<j}i(a_i+a_j-b_i-b_j)$ as in P7-EDGE ⟨1⟩2.
> The $\lambda=0$ assertion is ⟨1⟩1, continued in $\sigma$.
>
> **⟨2⟩QED.** On the half-discs the difference is bounded by
> $C^k k^{k/2}(|u|/r_*+|\sigma/r_*|^2\min(\lambda,1))$ by
> Cauchy's estimate, using the $\lambda$ disc for $\lambda\le1/2$.
> The physical relation $\sigma^2\lambda=u$ gives (3).
> The $u$ half-disc condition holds for large $\ell$ on all the
> stated windows. For $\rho>(\log\ell)^8$ the large-$\rho$
> condition holds there as well, since $k=O(\log\ell)$ and
> $R=O((\log\ell)^2)$.

**⟨1⟩3.** For $\rho\le(\log\ell)^8$ there is a second analytic
bound on a smaller disc that recovers rapid order decay.

> **⟨2⟩1.** Put $H=C_2(k+1)(1+\rho)R$ with large $C_2$,
> and $C_{ij}=\nu/(a_i+b_j)$ in this step only.
> On $|u|\le H^{-C_3 k}$ with sufficiently large absolute $C_3$,
> both $|T_k|$ and $|\det M|$ are at most
> $$
> 2\sum_{p=0}^k H^{-k p}
>        \max_{|I|=|J|=k-p}|\det C_{I,J}|.
> \tag{4}
> $$
>
> **Proof.** On $|u|\le H^{-10}$ the absolute changes of
> $P,A,B,E,M$ and $M/P$ from their zero values are at most
> $H^6 |u|$, by the exponential series, the denominators at zero
> having modulus at least one. In particular the ratio of the
> prefactor to its value at zero is bounded by two there, by
> multiplying $O(k^2)$ factors. Expand the determinant of
> $M/P=C/P(0)+\mathcal E$ into complementary minors by the number
> $p$ of rows and columns selected for $\mathcal E$.
> Here all quotients between arrays are entrywise. Each error minor
> costs at most $p!(H^6|u|)^p$. Combine the unperturbed minor with
> exactly its own zero-order prefactor by ⟨1⟩1. The unmatched
> zero-order numerator factors are at most $H$ each, at most
> $2kp$ in number, and unmatched denominator factors are at least
> one in modulus. The $\binom{k}{p}^2$ choices and $p!$ are bounded
> by $H^{3p}$. Thus choosing for example $C_3=20$ after increasing
> $C_2$ suffices for (4). The same expansion of $M=C+(M-C)$
> needs no prefactors and gives that bound too.
>
> **⟨2⟩2.** Each Cauchy minor is at most $C^k$ in modulus. If
> at least $k/2$ of the $\Im a_i$ satisfy $|\Im a_i|\le k^{1/4}$
> then for $p\le k/4$ this improves to $C^k e^{-c_2 k^{3/2}}$.
>
> **Proof.** Use the Laplace representation as a cross Gram matrix
> of $e^{-\bar a_i r}$ and $e^{-b_j r}$ in $L^2(\mathbb R_+)$,
> and Cauchy–Schwarz on exterior products. Either Gram determinant
> is bounded by the product of squared norms. The first is that
> product times
> $$
> \prod_{i<j\ {\rm in}\ I}
> \frac{|\Im a_i-\Im a_j|^2}{4+|\Im a_i-\Im a_j|^2}
> $$
> by the Cauchy identity. At least $k/4$ selected points have
> imaginary part at most $k^{1/4}$ in absolute value. Each pair
> among them costs a factor at most $1-c/\sqrt k$.
> The estimate follows, adjusting constants at small $k$.
>
> **⟨2⟩QED.** For the remaining $p>k/4$, $H^{-kp}$ in (4)
> itself gives the rapid bound. Thus on the smaller disc both
> amplitudes are bounded by $C^k e^{-c_3 k^{3/2}}$ when the angle
> condition holds and $C^k$ everywhere. When the angle condition
> fails, at least $k/2$ angles exceed $k^{1/4}$ in modulus.
> Half of the Gaussian exponent then supplies
> $e^{-c_4 k^{3/2}}$ instead. For $k\le L+1$ in this regime
> $C_3 k\log H=o(\log\ell)$ uniformly on the windows. The
> physical $u$ is therefore inside half the smaller disc.
> Integrating proves the first case of the second bound of (2).

**⟨1⟩4.** The factor $u$ in the first estimate of (2) is uniform.

**Proof.** Integrate (3) wherever it applies. For the rest, by
⟨1⟩2 we need only $\rho\le(\log\ell)^8$, and on that part
$\rho<C_0(k+1)^2 R^2$. The difference vanishes at $u=0$ by
⟨1⟩1. Cauchy's estimate in ⟨1⟩3 costs at most $2u H^{C_3 k}$.
After retaining half the Gaussian, the other half together with
⟨1⟩3 still gives $C^k e^{-c_5 k^{3/2}}$. Here $H$ is bounded
by a fixed polynomial in $k+1,R$. The integral of $H^{C_3 k}$
against the retained Gaussian is at most $\exp(C k\log(k+1))$,
using the one-variable Gaussian moments of order $O(k)$ and
bounding the maximum by a sum. This loss is absorbed in the
order decay, after increasing the constants at bounded $k$.

**⟨1⟩QED.** Steps ⟨1⟩2–4 prove (2). At $L+1$ the small-$\rho$
decay exponent is of order $(\log\ell)^{9/8}$. In the other regime
$k^{k/2}/k!$ gives the assertion by Stirling. None of the estimates
fixes the ratio between $\Delta\ell$ and one in advance.
