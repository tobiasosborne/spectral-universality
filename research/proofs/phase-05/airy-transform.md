# P5-TILT · Which traces come from a weighted Airy spectral measure?

[Register](../../dag.md) · [Growth theorem](airy-growth.md) · Proposed

**Inputs.** Fix $b>0$. Use [P5-weight](../../glossary.md#p5-weight)
and [P5-AENT](airy-growth.md). Write $T(s)=\operatorname{Tr}L_{\mu,s}$
and $g(s)=L_\mu(s,s)$. For the range test allow any continuous
candidate $T$ on $\mathbb R$ with $e^{bs}T(s)\in L^1(ds)$. Use
$\widehat\nu(\xi)=\int e^{-i\xi r}\,d\nu(r)$ for a finite measure.
Use [P5-FRED](../../glossary.md#p5-fred) for trace and determinant
identities. No physical input is required.

**Output.** For $p=b+i\xi$ define
$$
 m(\xi)=2\sqrt\pi\,p^{3/2}e^{-p^3/12}
         \int_{\mathbb R}e^{ps}T(s)\,ds,
 \tag{1}
$$
where powers are positive on the positive axis and continued on the
right half-plane. In the model this equals the Fourier transform of
$d\nu=e^{-br}d\mu$, and equivalently
$$
 m(\xi)=2\sqrt\pi\,p^{1/2}e^{-p^3/12}
         \int_{\mathbb R}e^{ps}g(s)\,ds .
 \tag{2}
$$
Thus the trace determines $\mu$, as do the coupling divisors in $a$
at any set of real cuts with a finite accumulation point. There are
intrinsic range tests for arbitrary complex or positive measures. At
finite frequency the inverse noise multiplier is explicit.

**⟨1⟩1.** On $\operatorname{Re}p>0$ the Airy square has transform
$$
 \int_{\mathbb R}e^{px}\operatorname{Ai}(x)^2\,dx
 =\frac{e^{p^3/12}}{2\sqrt{\pi p}}.
 \tag{3}
$$

**Proof.** For real $p>0$ use the vertical representation in P5-AENT
⟨1⟩1 with $t=p/2$. By Plancherel the squared $L^2$ norm of
$e^{tx}\operatorname{Ai}(x)$ is
$(2\pi)^{-1}e^{2t^3/3}\int e^{-2tk^2}\,dk$.
This gives (3) and absolute convergence. The real formulas at slightly
smaller and larger exponents give local domination, so analytic
continuation proves the assertion.

**⟨1⟩2.** In the model, $T(s)=\int_s^\infty g(x)\,dx$ on $\mathbb R$
and (1)–(2) hold including absolute integrability of the transforms.

**Proof.** Integrate the rank-one traces in P5-AENT ⟨1⟩2. Absolute
convergence follows there from the squared Hilbert–Schmidt norm. For
the weighted integral of $|g|$, Tonelli applied with $|\mu|$ and (3)
gives an upper bound $M_b e^{b^3/12}/(2\sqrt{\pi b})$. For $|T|$
the bound gains a factor $1/b$. Fubini with $p=b+i\xi$, translating
$x+r$ inside (3), gives (2). Integration over $s\le x$ supplies $1/p$
and proves (1). Only one finite tilt of $|\mu|$ is required.

**⟨1⟩3.** A continuous candidate $T$ of the input class is realized
by a complex measure exactly when $m$ in (1) is bounded and
$$
 h_\epsilon(r)=\frac{1}{2\pi}\int e^{i\xi r-\epsilon\xi^2}m(\xi)\,d\xi,
 \qquad
 \sup_{0<\epsilon\le1}\|h_\epsilon\|_{L^1(dr)}<\infty .
 \tag{4}
$$
In this case $\mu$ is the vague limit of
$e^{br}h_\epsilon(r)\,dr$ as $\epsilon\downarrow0$. Positivity of
$\mu$ is equivalent to $h_\epsilon\ge0$ for every $0<\epsilon\le1$.

**Proof.** For a realization, $h_\epsilon$ is convolution of $\nu$
with the positive unit-mass heat kernel, so (4), positivity in the
positive case and convergence follow. Conversely, pair $h_\epsilon$
with smooth compactly supported test functions. Boundedness of $m$
and Fourier inversion give a distributional limit with transform $m$
by dominated convergence, also on Schwartz tests. By (4) its action
is bounded in the sup norm on compactly supported smooth tests. It
extends to $C_0(\mathbb R)$ and is a finite complex measure $\nu$
by Riesz representation. Density and (4) give convergence on $C_0$.
Its Fourier transform equals the continuous $m$ everywhere. Positivity
passes to this limit. Undo the tilt locally and build the model with
$\mu=e^{br}\nu$. By ⟨1⟩2 its weighted trace has the same Fourier
transform as the given weighted trace, with the sign reversal in
(1). Fourier uniqueness and continuity identify the functions. The
same argument with (2) works for continuous candidate $g$ with
$e^{bs}g(s)\in L^1$.

**⟨1⟩4.** Complete coupling divisors on the stated cut set suffice.

**Proof.** At each such $s$, sum $1/a_j$ over all zeros in $a$ with
orders. The series converges absolutely and equals $T(s)$ by the
trace-class product and the coefficient at the origin, including for
complex kernels. The trace is entire in $s$ by P5-AENT ⟨1⟩2. Continue
it from that set, then apply ⟨1⟩2–3. The trace range test alone need
not validate the other candidate zeros. A full table is in the image
precisely if the test passes and the reconstructed determinants give
back the table, with all orders.

**⟨1⟩5.** If the raw weighted $L^1$ trace error is at most $\delta$,
the error in $m(\xi)$ for $|\xi|\le X$ is bounded by
$$
 2\sqrt\pi\,(b^2+X^2)^{3/4}
 e^{-b^3/12+b X^2/4}\delta .
 \tag{5}
$$
For the diagonal replace the exponent $3/4$ on $b^2+X^2$ by $1/4$.

**Proof.** Bound the oscillatory integral by $\delta$ and take absolute
values in (1) or (2). At each frequency the multiplier modulus is the
operator norm on arbitrary complex weighted $L^1$ errors, attained by
cancelling the phase on any integrable nonnegative bump. No such
optimality is asserted for errors constrained to the model.

**⟨1⟩QED.** Steps ⟨1⟩1–3 invert and test the continuous trace, ⟨1⟩4
identifies the singularity input and ⟨1⟩5 quantifies the separate
transform step. Formula (5) assumes whole-line weighted error control.
It does not estimate continuation from noisy cuts or the unresolved
tail of a list of zeros.
