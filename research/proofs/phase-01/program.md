# P1-PROGRAM · Can a fixed instruction set prepare sparse spins and prescribe their cut powers?

[Register](../../dag.md#p1-program) · Proposed finite and asymptotic lemmas

**Inputs.** Use the right-to-left instruction traversal and the
memory of [P1-CLOCK](clock.md). An active set of sites and its
rightmost member can be marked by finitely many site types.
Use one data qubit per site on a spatially specified set of
$s\ge2$ payload sites whose first two members are adjacent.
Other registers consist of three qubits per site, named $A',B',M'$,
disjoint from the payload. This use of primes is independent of
the arcs in [replica](../../glossary.md#replica).

Let $N\to\infty$ be the number of sites. Give any normalized
$s$-qubit target, with $s=o(\log N)$ and desired norm error
$\eta_N>0$ with $\log(1/\eta_N)=o(\log N)$ and $\eta_N\to0$.
Separately give any real numbers $D_N>0$ with
$D_N/\log N\to d_*>0$. For fixed $k\ge1$ put
$y_k=k-1/k$, so $x_k=cy_k/12$ in
[P1-exterior](../../glossary.md#p1-exterior).
No conformal or statistical assumption is made.

**Output.** One finite instruction alphabet and finitely many
site types suffice, with $N^{o(1)}$ non-padding instructions.
On the prescribed product input, the terminal data are a tensor
product of the following factors with zero mobile memory.

* An approximation to the target within $\eta_N$ up to global
  phase, on exactly the desired sites.
* A tensor product of independent bipartite qubit states on $A',B'$
  with a deterministic product marker register. At **every**
  triple of cuts with minimum arc fraction at least any fixed
  positive number, its spin overlap is
  $$
     \prod_{p,\gamma} \exp\big(-D_N y_{|\gamma|}
                       +O_{|\gamma|,d_*}(1/\log N)\big).        \tag{1}
  $$
  This holds simultaneously at each fixed word. The individual
  exponents at fixed points are exactly zero.

Every other data register is a product factor. The program can
depend on the target and $D_N$. The matrices in its instruction
alphabet do not. This is an existence statement, without an
efficient classical synthesis claim.

**⟨1⟩1.** Two instructions implement a cyclic left shift on any
specified track of qubits on an active set, returning the memory
to zero.

**Proof.** From zero memory, swap the memory successively with
each active bit on the first right-to-left traversal. The bit
at the rightmost active position becomes zero, every other
active position takes the old bit of its successor, and the
memory holds the old leftmost bit. On the second traversal
swap just at the rightmost active position. The instructions
act at the site being left and use the final turn for site one.
All other clock moves simply transport the memory. This basis
calculation implements the unitary on arbitrary quantum data.
Separate active-set flags for the finitely many tracks need
only finitely many types.

**⟨1⟩2.** A fixed pair of inverse rotations suffices to approximate
every rotation about a specified Pauli axis to operator norm
$\eta\in(0,1)$ using $O(\eta^{-2})$ repetitions.

**Proof.** For the Pauli matrix $P$ take $e^{\pm 2\pi i\sqrt2 P}$.
Partition the unit interval into $Q$ equal pieces and compare
fractional parts of $j\sqrt2$ for $0\le j\le Q$. There exist
$1\le k\le Q$ and an integer $a$ with
$0<|k\sqrt2-a|\le1/Q$. For $Q\ge2$ the same distance is at least
$1/(4Q)$ by taking the norm $|2k^2-a^2|\ge1$ and dividing by
$k\sqrt2+|a|$. Choose the rotation direction to give this positive
step modulo one. At most $4Q+1$ such steps approximate any angle
in turns to $1/Q$. Each step uses at most $Q$ repetitions and the
operator norm error is at most $2\pi/Q$. Take $Q\ge2\pi/\eta$
by rounding up.

**⟨1⟩3.** A target on $s$ payload qubits can be approximated,
with the other registers unchanged, in at most
$\exp(O(s+\log(1/\eta_N)))$ instructions.

> **⟨2⟩1.** It suffices to implement Pauli-string rotations.
>
> **Proof.** Extend the target unit vector to the first column
> of a unitary $U$. Write $U=e^{iH}$ for a Hermitian logarithm
> with $\|H\|\le\pi$. Expand $H$ in Pauli strings with real
> coefficients of magnitude at most $\pi$ by the trace pairing.
> Their absolute sum is bounded by $L=\pi4^s$. For an integer
> $r\ge L$, replace $e^{iH/r}$ by the product of exponentials
> of the individual summands divided by $r$. Both expansions
> have the same terms through degree one. Each higher-order
> tail is bounded by $e^{L/r}(L/r)^2$ by the scalar exponential
> series. Telescoping $r$ unitary products costs at most
> $2e L^2/r$. Take $r$ large enough by rounding up
> $4e L^2/\eta_N$. The identity-string rotation is a global phase.
>
> **⟨2⟩2.** Each required Pauli-string rotation is a conjugate of
> a one-site rotation by a circuit of polynomial length in $s$.
>
> **Proof.** Hadamard and phase gates and their inverses take
> each nonidentity Pauli to $Z$ up to sign. Controlled-NOT gates
> from the other nonidentity slots to a chosen slot compute their
> joint parity there. Rotate about $Z$ and undo the gates. Arbitrary
> pairs can be made adjacent by swaps, undone afterwards. An
> operation on any consecutive payload pair is implemented at the
> marked first pair after a cyclic shift by step 1 and followed
> by the inverse shift, using positive powers alone for the latter.
> The first two payload sites are physical neighbours, so the
> programmed two-site operation is allowed. Single-qubit operations
> are handled the same way. All these moves have polynomial cost.
>
> **⟨2⟩QED.** Approximate the at most $r4^s$ distinct rotation
> occurrences to error $\eta_N/(2r4^s)$ each by step 2 of the
> main proof. The total error is at most $\eta_N$ by telescoping
> and the displayed instruction count follows. Return the memory
> to zero before the next operation.

**⟨1⟩4.** A periodic list of
$L_N=\lceil(\log N)^2\rceil$ qubit Schmidt laws can satisfy the
required cycle factors for all fixed orders at once.

**Proof.** Write $f(t)=\log(1+e^{-t})$ and
$I=\int_0^\infty f(t)\,dt\in(0,\infty)$. Use step size
$h=I/D_N$ and parameters $t_j=(j+\tfrac12)h$,
$0\le j<L_N$. A two-qubit pure state with probabilities
$(1,e^{-t})/(1+e^{-t})$ has log power sum $f(kt)-k f(t)$.
The integral of this difference from zero to infinity is
$-I y_k$. The midpoint sum over $t_j$ is thus
$$
 \sum_{j=0}^{L_N-1}\big(f(kt_j)-k f(t_j)\big)
                   =-D_Ny_k+O_{k,d_*}(1/\log N).
$$
Indeed the integrated error on a step interval is bounded by
$h^2$ times the integral of the absolute second derivative there,
by subtracting the tangent line at the midpoint. The second derivative
is integrable at each fixed $k$. After division by $h$ the error
is $O_k(h)$ plus a tail $O_k(e^{-L_N h}/h)$, of the indicated
order. Use the same grid for every $k$.

**⟨1⟩5.** The corresponding pair states can be made on an independent
track by a polynomial in $\log N$ number of instructions with the
accuracy needed in (1).

**Proof.** Mark as active the first
$N'=L_N\lfloor N/L_N\rfloor$ sites of this track and mark its
rightmost member. Initially all $A',B'$ are zero. The initial
$M'$ bits have a one in the first position of each period of
$L_N$ active sites, zero elsewhere. For each of the $L_N$ classes
rotate $A'$ on all sites where $M'$ is one, from zero to
$\cos\theta_j|0\rangle+\sin\theta_j|1\rangle$ with
$\tan\theta_j=e^{-t_j/2}$. Implement the real rotation about the
$Y$ axis to angle accuracy $(\log N)^{-4}$ by step 2, using the
same control at every visited site. The marker is a basis string
throughout. Shift the markers one place between classes by step 1,
indexing the classes in their visited cyclic order. Next perform
a controlled-NOT from $A'$ to $B'$ at every active site. Shift
$B'$ by $L_N$ places on this cyclic active set by step 1.
All rotations are on separate registers from the payload.

There are now pairs from one active position to the position
$L_N$ places earlier. The log power sum at an angle $\theta$
is $\log(\cos^{2k}\theta+\sin^{2k}\theta)$, with bounded
derivative for fixed $k$ since the argument is at least $2^{1-k}$.
Thus the **per period** error of the rotations is
$O_k(L_N(\log N)^{-4})$. There is no need to approximate the
global product in norm. The actual prepared pairs have this
log-weight bound. The instruction count is
$O(L_N(1+(\log N)^8))$, for a fixed alphabet of controlled
rotations, controlled-NOTs and shifts.

**⟨1⟩6.** The pairs supply (1).

**Proof.** At any macroscopic separated cut, for large $N$ each
arc contains more than $L_N$ active positions, even allowing the
unused remainder shorter than $L_N$ at the end. Exactly $L_N$
pairs cross a given cut, one in each class, since their later
endpoints are the next $L_N$ active positions in cyclic order.
None crosses two cuts. Pairs on one arc contribute one. Each
crossing pair gives one power sum of its Schmidt probabilities
per relative cycle by direct summation in the Schmidt bases.
Steps 4–5 now give (1).

**⟨1⟩QED.** Steps 1–3 synthesize the sparse output in $N^{o(1)}$
instructions, and steps 4–6 give the independent local factors.
The two computations share only a memory returned in zero and
hence factor exactly at the end. There is room for the first
dummy instruction and final identity in P1-CLOCK at all sufficiently
large sizes.

## Scope of the power adjustment

A set of mesoscopic pairs can change **all** raw cycle exponents
in the conformal proportion $k-1/k$, while every unbranched
quotient cancels their contribution exactly. This is a property of
spin contractions. The pairs are not a physical derivation of a
Weyl response or of a circle heat trace.
