# P5-GL · Does one moving endpoint determine a two-variable kernel?

[Register](../../dag.md) · Proposed

**Inputs.** Let $S\in\mathbb R$. Supply a known continuous scalar
potential $V$ on $[S,\infty)$ with
$$
 \omega_V(D)=\sup_{x,y\ge S,\ |x-y|\le D}|V(x)-V(y)|<\infty
 \quad(0<D<\infty).
$$
Take an unknown complex **symmetric** $C^2$ kernel $F(x,y)=F(y,x)$
on that quadrant, with
$$
 F_{xx}-F_{yy}=(V(x)-V(y))F,\qquad
 |\partial^\alpha F(x,y)|\le C e^{-c(x+y)},\quad |\alpha|\le2,
 \quad c>0,\quad \gamma=\frac{C e^{-2c S}}{2c}<1 .
 \tag{1}
$$
Assume trace-class compressions $F_s$ to $[s,\infty)$ for every
$s\ge S$. Supply the single scalar function $D(s)=\det(I-F_s)$ on
that tail, or just its log derivative $h$. The smallness condition
can always be arranged by moving $S$ right under the same decay bound.
Use [P5-FRED](../../glossary.md#p5-fred) for trace-class facts.
This is a right-sided Gel'fand–Levitan calculation. See
[P5-CCR](../../glossary.md) for a related forward Airy construction.
No other registered result is imported.

**Output.** The function $h$ recovers $F$ everywhere on the quadrant.
On $y\ge x\ge S$ it recovers a triangular transformation kernel $K$
by a linear convergent iteration. For every $C^2$ solution
$f''=(V+r)f$ with $f,f'$ of at most polynomial growth on the tail,
$$
 \psi_r(x)=f(x)+\int_x^\infty K(x,y)f(y)\,dy
 \quad\text{satisfies}\quad
 \psi_r''=(V+r-2h')\psi_r .
 \tag{2}
$$
The iteration has a factorial remainder on every bounded strip of
$y-x$. This statement assumes the differential law in (1). For a
general kernel its compressed determinant need not be identifying.

**⟨1⟩1.** Put $R_s=F_s(I-F_s)^{-1}$. Its continuous kernel satisfies
$$
 h(s)=R_s(s,s),\qquad
 \partial_s R_s(x,y)=-R_s(x,s)R_s(s,y)\quad(x,y>s).
 \tag{3}
$$

> **⟨2⟩1.** The kernel of the $n$th power is bounded by
> $C e^{-c(x+y)}\gamma_s^{n-1}$, $\gamma_s=C e^{-2cs}/(2c)$.
> Its trace is the integral on the diagonal.
>
> **Proof.** Integrate the product at the $n-1$ internal vertices
> using (1). For the trace, compress first to a finite interval, then
> to piecewise constant functions on a mesh there. The diagonal-block
> averages converge in sum to the diagonal integral by continuity.
> The finite-rank compressions converge in trace norm on the interval
> and the interval compressions in trace norm on the half-line, by
> strong convergence of the projections and finite-rank approximation.
> Use the displayed integrable majorant for the diagonal.
>
> **⟨2⟩2.** The log series with terms
> $-\operatorname{Tr}(F_s^n)/n$ differentiates to $R_s(s,s)$.
>
> **Proof.** The Hilbert–Schmidt norm of $F_s$ is at most $\gamma_s$,
> hence the Neumann and log series apply, with the log tending to zero
> on the right by ⟨2⟩1. Differentiating the cyclic integral gives
> $n$ identical lower-boundary terms by cyclic relabelling. The two
> minus signs cancel. The resulting series is uniformly absolutely
> bounded by $C e^{-2cs}/(1-\gamma)$ and is the resolvent diagonal.
>
> **⟨2⟩3.** Differentiating the Neumann series in its lower endpoint
> gives the second formula of (3).
>
> **Proof.** Cutting the chain at an internal vertex fixed at $s$
> gives two nonempty chains and a minus sign. Sum over their lengths.
> The product of the two convergent majorants from ⟨2⟩1 justifies
> termwise differentiation and regrouping.
>
> **⟨2⟩QED.** Combine ⟨2⟩2–3. The same chain integrals extend to
> independent external $x,y\ge S$ even if one is less than $s$.
> Up to two derivatives in endpoints or external coordinates are
> allowed. Each lower-limit derivative fixes one variable at $s$ or
> differentiates a factor at an already fixed variable. External
> derivatives hit adjacent factors. Bounds from (1) then give a
> summable geometric series times a polynomial of degree at most two
> in chain length, with at most two integrations removed and replaced
> by endpoint factors. This proves $C^2$ regularity up to the boundary.

**⟨1⟩2.** Define $K(x,y)=R_x(x,y)$ for $y\ge x$. It and its first
two derivatives are $O(e^{-c(x+y)})$, it has diagonal $h(x)$ and
$$
 K_{xx}-K_{yy}=(V(x)-V(y)-2h'(x))K .
 \tag{4}
$$

> **⟨2⟩1.** The bounds and diagonal follow from ⟨1⟩1. The row equation is
> $K(x,y)=F(x,y)+\int_x^\infty K(x,t)F(t,y)\,dt$.
>
> **Proof.** Use the resolvent identity $R_x=F_x+R_x F_x$,
> where the subscript on these operators denotes compression.
>
> **⟨2⟩2.** With $P(x,y)=(\partial_x^2-\partial_y^2)K(x,y)$ the
> row equation gives
> $$
> P(x,y)=(V(x)-V(y)-2h'(x))F(x,y)
> +\int_x^\infty [P(x,t)+(V(t)-V(y))K(x,t)]F(t,y)\,dt .
> $$
>
> **Proof.** Two $x$ derivatives of the integral contribute lower
> boundary terms $-h'F-h\partial_1F-(\partial_1K)(x,x)F$.
> Substitute $\partial_2^2 F(t,y)=\partial_1^2 F(t,y)
> +(V(y)-V(t))F(t,y)$ for the $y$ derivative and integrate twice in
> $t$. Subtracting adds $h\partial_1 F-(\partial_2 K)(x,x)F$.
> The sum is $-2h'F$. Exponential bounds remove the upper endpoint,
> and the increment hypothesis gives at most linear growth of $V$.
>
> **⟨2⟩QED.** Subtract $(V(x)-V(y)-2h'(x))$ times the row equation
> in ⟨2⟩1. The residual row $E$ satisfies $E=E F_x$ in $L^2$.
> Since $\|F_x\|\le\gamma<1$, it vanishes. This proves (4).

**⟨1⟩3.** The diagonal and (4) determine $K$ by an explicit Volterra
series.

**Proof.** Put $p=(x+y)/2$, $d=(y-x)/2$ and $U(p,d)=K(p-d,p+d)$.
Then $\partial_x^2-\partial_y^2=-\partial_p\partial_d$. The decay of
$\partial_d U$ at $p=+\infty$ and $U(p,0)=h(p)$ give
$$
 U=h+\mathcal V U,\qquad
 (\mathcal V W)(p,d)=
 \int_0^d\!\int_p^\infty
 [V(q-e)-V(q+e)-2h'(q-e)] W(q,e)\,dq\,de .
 \tag{5}
$$
The integration stays in $p-d\ge S$. For $0\le d\le D_0$ use
$\|W\|_*=\sup e^{2cp}|W(p,d)|$ and
$M=\omega_V(2D_0)+2\sup_{x\ge S}|h'(x)|$. Successive integrations
give
$$
 e^{2cp}|(\mathcal V^n W)(p,d)|
 \le \frac{(Md/(2c))^n}{n!}\|W\|_* .
$$
Thus $\sum_{n\ge0}\mathcal V^n h$ converges in this norm and equals
$U$, by iterating (5) with residual $\mathcal V^{n+1} U$.
The error after index $n$ is also bounded by $\|h\|_*$
times the exponential-series tail at $MD_0/(2c)$. These statements
are uniform for fixed strip and common bounds on the displayed
parameters with $c$ bounded away from zero.

**⟨1⟩4.** For $S\le x\le y$,
$$
 R_S(x,y)=K(x,y)+\int_S^x K(t,x)K(t,y)\,dt,\qquad
 F_S=R_S(I+R_S)^{-1}.
 \tag{6}
$$

**Proof.** Symmetry under transpose passes to every resolvent by the
chain formula. Integrate (3) at fixed external variables from $S$
to $x$ and use symmetry. This gives the full kernel by reflection.
The operator identity follows from $I+R_S=(I-F_S)^{-1}$.
Continuity identifies pointwise representatives of the recovered
kernel, for instance by shrinking rectangle averages.

**⟨1⟩5.** Equation (2) holds.

**Proof.** Apply two $x$ derivatives to the integral in (2), substitute
(4) and integrate $K_{yy}$ by parts twice. The boundary terms sum
to $-2h'f(x)$ by the calculation in ⟨1⟩2. The remaining integrand
is $(V(x)-V(y)-2h'(x))K f+K f''$, which is
$(V(x)+r-2h'(x))K f$. Add $f''(x)$.
Exponential decay and the growth hypotheses justify all operations.

**⟨1⟩QED.** Equations (3)–(6) reconstruct the full compressed kernel
from the scalar, and ⟨1⟩5 recovers the transformed wave. None of the
other values of a coupling multiplying $F$ are used.

## Why the hypotheses matter

For $F(x,y)=u(x)v(y)$ the endpoint determinant is
$1-\int_s^\infty u(t)v(t)\,dt$, unchanged by $u\mapsto e^g u$ and
$v\mapsto e^{-g}v$ for any bounded smooth $g$. Without symmetry and
the specified differential law this ambiguity persists on every tail.
The transformed wave in (2) is normalized by the triangular formula.
An interpretation as a scattering matrix on two infinite ends requires
additional end hypotheses.
