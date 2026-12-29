# P2-C · Which unbounded sets of replica counts suffice?

**Inputs.** Let $\mathcal M\subset\mathbb N_{>0}$ be **any** unbounded
set specified independently of the unknown [P2-trace](../../glossary.md#p2-trace).
Use its integral-spin, $\lambda=0$ specialization and the following
conditional measurement law. For the selected integer $k=k(m)$ take
the [rectangle](../../glossary.md#rectangle) permutations with
$\delta=(1,-k,-1,k)$. At fixed $m,k$ assume
$$
 \lim_{N\to\infty}W/W_4^m
   = Z((k+i)/m)/Z_\square^m ,
 \tag{1}
$$
and assume the trace is invariant under $\tau\mapsto-1/\tau$ at these
arguments. Equivalently, supply [P2-sample](../../glossary.md#p2-sample)
directly in the chosen basis in ⟨1⟩3, with any required multiplier
removed. That latter input allows the full trace class of
[P2-S](sparse.md), the sole imported result. The usual spin sign is
$e^{+2\pi i x s}$ in the ket-above convention. The fixed-word limits
precede $m\to\infty$.

**Output.** One explicit word per sufficiently large $m\in\mathcal M$
and the common four-copy reference suffice for P2-S, even reading just
$\operatorname{Re}+\eta\operatorname{Im}$ of each ratio for fixed
$\eta\in\mathbb R\setminus\{0\}$. This holds for primes and for arbitrary
sparse sets. The corresponding parameters have
$y_m\sim m^{1/5}$ and $x_m\sim m^{-1/20}$. With idle copies the same
conclusion holds for any unbounded set of available copy counts.

**⟨1⟩1.** An integer $k$ can make $m/k$ lie within $O(m^{-1/10})$ of
a prescribed integer minus $\epsilon=m^{-1/20}$, while
$k\sim m^{2/5}$.

**Proof.** Set $t=\lfloor m^{1/5}\rfloor$, $r=\sqrt{m/t}$,
$f(u)=tu+m/u$ for $u>0$, and $J=\lceil 2\sqrt{mt}\rceil+2$.
Take $u\ge r$ to solve $f(u)=J-\epsilon$ and round $u$ to the nearest
integer $k$ (either choice at a tie). The solution exists uniquely on
that half-line since $f$ increases from $2\sqrt{mt}$ to infinity.
For $v=u-r$ the exact identity
$$
 f(u)-f(r)=t v^2/(r+v)
$$
puts $v=O(\sqrt{r/t})$ by solving the quadratic, since the left side is
between one and three. Thus $u\sim r$ and $k\sim r$. Between $u$ and $k$,
$|f'(w)|=t|1-r^2/w^2|=O(\sqrt{t/r})=O(m^{-1/10})$.
The mean-value theorem gives
$m/k=J-tk-\epsilon+O(m^{-1/10})$. In particular the target integer
$J-tk$ is explicit after rounding.

**⟨1⟩2.** The required small positive twist occurs after a change of
oriented basis.

**Proof.** Put $q=J-tk$. Then
$$
 x_m+i y_m=q-\frac{m}{k+i}
 =q-\frac{mk}{k^2+1}+i\frac{m}{k^2+1}.
$$
Replacing $m/k$ by $mk/(k^2+1)$ costs at most $m/k^3=O(m^{-1/5})$.
By ⟨1⟩1, $x_m=\epsilon+O(m^{-1/10})\sim\epsilon$,
$y_m\sim m^{1/5}$. Hence $0<x_m<1/2$ eventually and all four limits
of P2-S (1) hold.

**⟨1⟩3.** This change is compatible with the word and preserves the
specified scalar under the hypotheses.

**Proof.** In $\mathbb Z[i]$ the quotient by $\langle m,k+i\rangle$
is cyclic of order $m$ via $a+bi\mapsto a-kb\bmod m$. Images of
$1,i,-1,-i$ give precisely the four offsets in the input. This agrees
with the [Phase III marking](../phase-03/INTERFACE.md). The periods
$(k+i,-m+q(k+i))$ give the same oriented sublattice by a determinant-one
change. Their ratio is $\tau_m=x_m+i y_m$. In (1) use the assumed
inversion and integer-periodicity in $x$ to get $Z(\tau_m)$ in the
numerator. For direct samples in this basis no modular law is needed.

**⟨1⟩4.** Padding permits copy budgets other than multiples of four.

**Proof.** Given an available count $n$, put $m=\lfloor n/4\rfloor$.
Each idle sheet on which all three permutations act trivially contributes
the sum of squared amplitudes, one by normalization. Thus the
[replica](../../glossary.md#replica) contraction is unchanged and the
reference can also be measured with idle sheets. An unbounded set of $n$
gives an unbounded set of $m$.

**⟨1⟩QED.** Apply P2-S along increasing indices by ⟨1⟩1–3 and, where
necessary, ⟨1⟩4. The construction depends only on the count.

## Scope

This optimizes the **set of available orders** for a selectable word
under the trace law. It gives no optimal exponent for the twist, no
bounded-noise protocol and no claim that arbitrary choices of words at
those orders work. The modular change is substantive. With a framing
anomaly its unknown multiplier cannot be discarded. The arithmetic
calculation alone gives neither (1) nor a microscopic convergence rate.
