# P8-MESH · What is the optimal recovery error on a cap grid?

[Register](../../dag.md#p8-mesh) · [Interpolation](interpolation.md)

**Inputs.** In [P8-NET](interpolation.md) fix $s\ge1$ independent
cap positions, a known $c>0$ and a common bound $B>0$ on the
exterior functional. Let $u(\mathbf A)=\bigotimes_i f(A_i)$
in the Hilbert space of the kernel (3) there, for $|A_i|\le1/8$.
In this module the unknown is **any** complex linear functional
$T$ of norm $\le B$ on this span, completed if needed. A probe
at $\mathbf A$ returns $T u(\mathbf A)$ with arbitrary additive
modulus error $\le e_{\mathbf A}$. There is no requirement that
$T$ come from a CFT exterior. Geometric realization of the grid
uses the common lattice, passport and frame of P8-NET. For mesh
and sampling lower bounds permit exact noiseless replies.

**Output.** For each finite menu the exact minimax worst-case
absolute error at a specified target $u_*$ is (1). For a single
prescribed lattice mesh $M$ with a nonaligned coordinate, the
error at zero cannot fall faster than $\exp(-C M r)$ times $B$
in the model of step 2. Thus the log-squared degree of P8-NET
is sharp in that model. For exact probes for **simultaneous**
prediction throughout a fixed smaller cap box, the optimal number
of probes is
$\Theta_{s,c}((1+\log(B/\epsilon))^{2s})$ as $\epsilon/B\to0$.
This last claim allows arbitrary displacement choices in the
larger box, even adaptive deterministic sampling.

**⟨1⟩1.** If the menu vectors are $u_i$ with error radii $e_i$,
the exact worst-case error is
$$
 \inf_{w_i\in\mathbb C}
     \left[B\left\|u_*-\sum_i w_i u_i\right\|
                                  +\sum_i e_i |w_i|\right].    \tag{1}
$$
This is a finite convex problem computable from
$\langle u(\mathbf B),u(\mathbf A)\rangle
=\prod_i|1-A_i\bar B_i|^{-c/4}$, even with dependent vectors.

**Proof.** Applying the weights to the data gives the upper bound.
On the finite span of the target and menu define a seminorm at $u$
by the same infimum with $u$ in place of $u_*$. It is subadditive
and absolutely homogeneous. By complex Hahn–Banach, after quotienting
by its zero space there is a norming linear functional attaining
the value at the target, dominated by this seminorm. It has norm
$\le B$ for the original Hilbert norm and takes values of modulus
$\le e_i$ at the menu vectors. Extend by zero on the orthogonal
complement. Both signs can give all-zero replies, proving the
reverse bound. The same proof on the all-zero branch of a finite
deterministic decision rule proves that adaptation cannot improve
the best fixed sublist for one target and a hard cost cap. For
rational or real algebraic Gram and error data the optimization
threshold can be decided by [P8-DEG](degree.md) step 1 with
real and imaginary coordinates. With uncertain data each explicit
weighted sum still gives a certificate by upper bounding its norm
from the Gram box.

**⟨1⟩2.** Suppose every probe at one disc uses real coordinate
$(j-v)/(Mr)$ for integers $j$, $1/4\le v\le3/4$, $Mr\ge8$,
where $r$ is its flat certificate radius. Then the error at
$\mathbf A=0$ is at least $B\exp(-C_c M r)$ for an explicit
constant depending only on $c$.

**Proof.** In the feature space of P8-NET step 5 a polynomial
$\sum a_{kl}A^k\bar A^l$ of total degree $\le p$ can be read by
a functional of norm at most
$\sum|a_{kl}|\,\tau^{-p/2}$, $\tau=\min(1,c/8)>0$.
Indeed $b_j\ge\tau^j$ by the coefficient ratios. On each unused
disc use the constant coordinate. At the selected disc take
$$
 P(A)=\prod_{|j-v|\le Mr/8}
           \left(\operatorname{Re}A-\frac{j-v}{Mr}\right).
$$
It annihilates the entire mesh, and $p=\deg P$ lies between
$Mr/8$ and $Mr/4+1$. Its coefficient sum in $A,\bar A$ is
at most $(9/8)^p$. The $k$th smallest distance $|j-v|$ is
$\ge k/4$ since the first is $\ge1/4$ and $k$ distinct integers
occupy length at least $k-1$. Thus
$|P(0)|\ge p!/(4Mr)^p\ge(1/(32\exp(1)))^p$.
Normalize the functional to the bound $B$ and use both signs.
For example $C_c=\log(36\exp(1)/\sqrt\tau)$ suffices since
$p\le Mr$. A fixed mesh has degree $d M^2$, and the matching
upper follows by taking $m$ proportional to $Mr$ in P8-NET.
This lower bound is for one chosen lattice coset and a prescribed
mesh, with the indicated fractional offset. Other meshes,
aligned centres or specialized exterior laws need not obey it.

**⟨1⟩3.** To approximate all $T u(\mathbf A)$ simultaneously for
$\max_i(|\operatorname{Re} A_i|,|\operatorname{Im} A_i|)\le h$
with $h=1/32$, $O_{s,c}((1+\log(B/\epsilon))^{2s})$ probes suffice.

**Proof.** Choose the even mesh parameter with $64m\le Mr\le64m+2r$
and at least four, increasing to the next even integer as necessary.
At each target coordinate use its central $2m$ consecutive nodes
as in P8-NET step 4, drawn from one common grid covering the box
with this extra margin. For large $m$ all resulting displacements
have modulus $\le\sqrt2(h+1/64)<1/8$. There are $O(m)$ grid
coordinates per real direction once $m\ge r$. Lagrange interpolation
is exact on the low-degree feature coordinates at the target itself.
The target and the stencil each have the tail bound of P8-NET
step 5. Thus the single-disc error is
$\le(1+L_m^2)16^{-m}(4/3)^{c/8}$ and all target norms are
$\le (1-1/64)^{-c/8}$. Telescope the $s$ factors. Taking
$m=O_{s,c}(1+\log(B/\epsilon))$ suffices for fixed geometry in
the small-error regime. Alternatively choose freely spaced nodes
of step $1/(64m)$ in $A$ for the pure functional model. The same
count holds with bounded errors whose joint amplification by
$L_m^{2s}$ is at most half the requested tolerance.

**⟨1⟩4.** Fewer than $\binom{p+2s}{2s}$ exact probes leave
simultaneous error at least
$$
 B\left[\sqrt\tau\left(\frac{h}{\exp(1)(1+h)}\right)^{2s}\right]^p
                                                               \tag{2}
$$
for every integer $p\ge1$.

**Proof.** Along the zero transcript choose a nonzero polynomial
of total degree at most $p$ in the $2s$ real coordinates, vanishing
at all queried points, by the dimension of that polynomial space.
Normalize its maximum modulus on the target box to one. The
coefficient absolute sum is at most
$[\exp(1)(1+h)/h]^{2sp}$. Indeed interpolate each real variable
at $p+1$ equally spaced points in $[-h,h]$. The sum of coefficient
norms of its Lagrange polynomials is at most
$$
 (1+h)^p(p/(2h))^p\sum_{j=0}^p\frac1{j!(p-j)!}
 \le[\exp(1)(1+h)/h]^p .
$$
Take products. Substitution of $(A+\bar A)/2$ and
$(A-\bar A)/(2i)$ does not increase coefficient sums. The
multidisc version of step 2 bounds the representing functional
norm by this sum times $\tau^{-p/2}$. Normalize to $B$ and
take opposite signs at a maximizing target. The two transcripts
coincide, proving (2). Take $p$ a sufficiently small fixed
multiple of $\log(B/\epsilon)$ for the query lower bound.

**⟨1⟩QED.** Step 1 gives the exact minimax formula. Step 2 and
P8-NET address a single mesh. Steps 3–4 give the optimal number
of readings for a whole local family. The minimax statements are
for the norm-bounded Hilbert model. In particular a finite collection
of fixed calibrated CFTs may have much smaller complexity.
