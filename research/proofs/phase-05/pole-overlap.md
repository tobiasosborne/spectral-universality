# P5-SHARE · Can two different Painlevé divisors agree almost everywhere?

[Register](../../dag.md) · Proposed

**Inputs.** Compare two solutions of the **same numbered equation**
under [P5-PII](painleve-i-ii.md) or [P5-PIV](painleve-iv.md), allowing
different parameters. Put $C=\mathcal P_1\cap\mathcal P_2$,
$E=\mathcal P_1\triangle\mathcal P_2$. Count each site once and put
$$
 N_A(R)=\sum_{a\in A,\ |a|<R}
 \log\frac{R}{\max(1,|a|)},\qquad R>1 .
$$
Use the proximity estimate in [P5-STEIN](../../glossary.md#p5-stein)
§2 opening for transcendental solutions. Rational functions have the
same $O(\log R)$ proximity by elementary growth. Use exact sites in
fixed coordinates, with no uncertainty in the equation number.

**Output.** If the two full pole sets differ, then as $R\to\infty$
$$
 N_C(R)\le b\,N_E(R)+O(\log R),\qquad
 \begin{array}{c|c}
 \text{comparison}& b\\\hline
 \mathrm I &1/2\\
 \mathrm {II}\ (\alpha_1=\alpha_2=0)&1\\
 \mathrm {II}\ \text{arbitrary}&2\\
 \mathrm {IV}\ \text{arbitrary}&6
 \end{array}
 \tag{1}
$$
In particular for infinite union, $N_E=o(N_{C\cup E})$ forces
equality of divisors, hence only the solution ambiguities of the
two cited inverses. This includes arbitrary finite omissions and
insertions. Constants are allowed to depend on the pair of solutions.

**⟨1⟩1.** Suppose a nonzero meromorphic comparison function $G$ on
the plane has zeros of order at least $j$ on $C$, poles confined to
$E$ of order at most $k$, and
$m(R,G)=(2\pi)^{-1}\int_0^{2\pi}\log^+|G(Re^{it})|\,dt=O(\log R)$.
Then $jN_C\le kN_E+O(\log R)$.

**Proof.** Divide out the order at zero in Jensen's formula and
restore that term with its sign. The weighted zero count minus the
weighted pole count equals the mean log modulus minus the log modulus
of the leading Laurent coefficient at zero. This also follows by
the unit-boundary factors of P5-DIV ⟨1⟩2 applied to zeros and poles
with opposite signs. The finitely many nonzero sites inside radius
one change the result by a bounded amount. Use the positive-part
bound, dropping unneeded zeros. Boundary zeros or poles are treated
by taking radii tending to $R$.

**⟨1⟩2.** In I and II take $G=y_1-y_2$ and $G=q_1^2-q_2^2$
respectively. They have $k=2$ and the required orders $j=4$ in I,
$j=2$ for homogeneous II and $j=1$ for arbitrary II.

**Proof.** The Laurent expansions P5-PII (2) agree in I through
degree three. The squares in II agree through degree zero, and
through degree one when both parameters are zero. At an unmatched
pole the double term survives. Proximity is $O(\log R)$ by the
input estimate and the elementary log inequalities for sum and
product.

**⟨1⟩3.** In IV put $U_i=w_i^2+2zw_i$ and
$B=U_1-U_2-4(\alpha_1-\alpha_2)/3$. Then
$G=B(B^2-16/9)$ has $k=6$ and $j=1$.

**Proof.** P5-PIV (4) gives regular values $0,4/3,-4/3$ for $B$
at common poles and a double pole at each unmatched site. Apply
the same proximity inequalities to this polynomial expression.

**⟨1⟩4.** For an infinite locally finite set $A$ one has
$N_A(R)/\log R\to\infty$.

**Proof.** Each term with $|a|\le\sqrt R$ is at least
$\tfrac12\log R$. The number of such terms diverges.

**⟨1⟩QED.** For unequal sets the comparison functions have at least
one pole and so are nonzero. Steps ⟨1⟩1–3 give (1). Step ⟨1⟩4
and $N_{C\cup E}=N_C+N_E$ imply the uniqueness assertion. These
are sufficient overlap bounds, with no optimality claim. They do
not permit replacing exact common sites by near matches.
