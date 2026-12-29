# P5-SPARSE · How many divisor errors can a decaying tail correct?

[Register](../../dag.md) · [Calibration](divisor.md) · Proposed

**Inputs.** Let $f_1,f_2$ be nonzero entire functions of finite order
in a common global frame. Assume $f_j(x)\to1$ as real $x\to+\infty$
and, for some $\alpha,\beta>0$,
$$
 \limsup_{x\to+\infty} x^{-\alpha}
 \log |f_1'(x)/f_1(x)-f_2'(x)/f_2(x)|\le-\beta .
 \tag{1}
$$
Use $\log 0=-\infty$. A sufficient condition is this decay bound for
each $f_j'$ separately. Let $N(r)$ count the **distinct sites**
$|z|\le r$ at which zero orders disagree, regardless of the size of
the order error. Put $\delta=\limsup_{r\to\infty}r^{-\alpha}N(r)$.
Import [P5-DIV](divisor.md) ⟨1⟩2–3. The direction, growth class and
normalizations are given before comparing divisors.

**Output.** For any integer $m>\alpha$,
$$
 2\pi\delta<\beta\sin(\pi\alpha/m)
 \quad\Longrightarrow\quad f_1=f_2 .
 \tag{2}
$$
In particular $o(r^\alpha)$ arbitrary site errors are correctable in
the uniqueness sense. Equal data off a prescribed exceptional set use
its count directly. Two candidates each corrupting a received table
on a set of upper density $\delta_0$ use $\delta\le2\delta_0$.
This is an exact-data result, with no stability or efficient decoder
assumption. The strict constants are sufficient bounds.

**⟨1⟩1.** There is an entire $W$ vanishing at all discrepancy sites,
with
$$
 \limsup_{r\to\infty}r^{-\alpha}\log^+ \max_{|z|\le r}|W(z)|
 \le \tau=\frac{\pi\delta}{\sin(\pi\alpha/m)} .
 \tag{3}
$$

**Proof.** Translate by a fixed real number so that the new origin
is regular and nonzero for both functions. This does not change the
limsup bounds, by comparing $r$ with $r\pm O(1)$. Assume $\delta$
finite. Use
$W(z)=\prod_a(1-(z/a)^m)$, with one factor per discrepancy site.
Convergence is locally uniform by dyadic summation since $m>\alpha$.
Integrating the sum of $\log(1+(r/|a|)^m)$ by parts gives
$$
 m r^m\int_0^\infty \frac{N(t)}{t(t^m+r^m)}\,dt .
$$
Below any fixed positive cutoff this is $O(1)$ as there are no sites
near zero. Beyond a sufficiently large cutoff use
$N(t)\le(\delta+\epsilon)t^\alpha$. Changing variables $t=ru$ and
using the beta integral
$m\int_0^\infty u^{\alpha-1}/(1+u^m)\,du=\pi/\sin(\pi\alpha/m)$
gives (3) after $\epsilon\downarrow0$.

**⟨1⟩2.** The function
$G=W(f_1'/f_1-f_2'/f_2)$ is entire and satisfies (3) with the same
upper bound $\tau$.

**Proof.** Logarithmic poles are simple even at multiple zeros.
Choose a common integer $d$ larger than both orders plus one.
Differentiating (2) of P5-DIV logarithmically and cancelling common
terms leaves
$$
 G(z)=W(z)P'(z)+z^d\sum_a \frac{n_a}{a^d}\frac{W(z)}{z-a},
 \tag{4}
$$
where $n_a$ is the signed order difference and $P$ a polynomial of
degree at most $d$. The chosen $d$ ensures $\sum_a|n_a||a|^{-d}$
is finite by P5-DIV ⟨1⟩2 with growth exponent $d-1$. For $|z|\le r$
the last quotient is bounded by the maximum of $|W|$ on $|w|\le r+2$.
For $|z-a|\ge1$ this is immediate. Otherwise use the maximum principle
on the unit disc about $a$. Thus (4) converges locally uniformly and
has the asserted growth. In particular no multiplicity bound is needed
in (3).

**⟨1⟩3.** A nonzero entire $G$ satisfying (3) cannot have
$\limsup_{x\to+\infty}x^{-\alpha}\log|G(x)|<-\tau$.

> **⟨2⟩1.** If the strict decay holds, choose $l>\tau$ with
> $G(x)=O(e^{-l x^\alpha})$ on the positive axis. Then
> $J(t)=\int_0^\infty e^{-t x^\alpha}G(x)\,dx$ is analytic on
> $\operatorname{Re}t>-l$.
>
> **Proof.** Use dominated differentiation on compact subsets.
>
> **⟨2⟩2.** For $G(z)=\sum_{n\ge0}g_n z^n$ put
> $B(w)=\sum_{n\ge0}g_n\Gamma((n+1)/\alpha)w^{n+1}/\alpha$.
> It converges for $|w|<\tau^{-1/\alpha}$, with infinite radius when
> $\tau=0$. On $t>\tau$ one has $J(t)=B(t^{-1/\alpha})$.
>
> **Proof.** For each $q>\tau$, Cauchy's inequality at
> $r=(n/(\alpha q))^{1/\alpha}$ for large $n$ gives
> $|g_n|\le(e\alpha q/n)^{n/\alpha}$. Stirling's formula bounds
> the limsup of the $n$th roots of the coefficients of $B$ by
> $q^{1/\alpha}$. Let $q\downarrow\tau$. For real $t>\tau$
> this proves absolute integrability term by term and the identity
> follows by substitution.
>
> **⟨2⟩3.** Every coefficient of $B$ vanishes.
>
> **Proof.** Fix $\tau<\rho<l$. Continue the identity of ⟨2⟩2 along
> the circle $t=\rho e^{i\theta}$ for all real $\theta$, using the
> lifted branch on the right. Then
> $$
> J(\rho e^{i\theta})=B(\rho^{-1/\alpha}e^{-i\theta/\alpha}).
> $$
> The Taylor expansion at zero on the left has nonnegative integer
> frequencies. The right has strictly negative frequencies
> $-(n+1)/\alpha$. Both are absolutely uniformly convergent. Multiply
> by $e^{i(n+1)\theta/\alpha}$ and average on $[0,T]$, then send
> $T\to\infty$. Each nonconstant frequency averages to zero, so the
> indicated coefficient vanishes, also for irrational $\alpha$.
>
> **⟨2⟩QED.** The gamma factors in ⟨2⟩2 are nonzero. Step ⟨2⟩3 forces
> $G=0$, proving the claim by contradiction.

**⟨1⟩4.** Condition (2) implies $G=0$.

**Proof.** By (1) and ⟨1⟩1 the positive-ray limsup for $G$ is at
most $\tau-\beta<-\tau$. Apply ⟨1⟩2–3.

**⟨1⟩QED.** Since $W(0)=1$, the logarithmic derivatives agree by
⟨1⟩4 and the identity theorem. The quotient is constant, and the
right normalization makes it one. This proves (2) and the assertions
on exceptional sets by union bounds.

## Sharpness of the power

For $\alpha=1$ the pair $1$ and $1+e^{-\beta z}$ obeys (1) and has
$N(r)=\beta r/\pi+O(1)$. Thus unrestricted $O(r)$ errors can erase
the information. The choice $m=2$ in (2) gives the sufficient threshold
$\beta/(2\pi)$, leaving a factor of two here. The counting power
$3/2$ for the Airy problem is tested within that kernel class separately.
