# P4-CIRCLE · Obtain signed rotations, the duality and the cap state

**Inputs.** A continuous closed scalar in [P4-frame](../../glossary.md#p4-frame)
with the properties of [P4-CLOSED](closed.md) and passing [P4-RP](positivity.md).
Use [P4-SEW](sewing.md) on all oriented smooth compact pieces with ordered
parametrized standard collars. The pieces include discs and all choices
of which ends are inputs. Take the circle parameter $x$ modulo $2\pi$,
orientation $dt\wedge dx$ in a cylinder, and complex chart $e^{t+ix}$.
An input's increasing time points into the piece and an output's out of
it. A change in role at a given end reverses its angular parameter.
No simple vacuum or conformal spectrum is postulated.

**Output.** On the standard circle $\mathcal H$ there are strongly
commuting self-adjoint $H,S$ with $H$ bounded below, finite heat
traces and integral spin $S$. Use $D=H+c/12$. The geometric time
and rotation cylinders act by $e^{-tH+i\theta S}$ with
$$
 \mathcal Z\big((\theta+it)/(2\pi)\big)
       =\operatorname{Tr}\big(e^{-tH+i\theta S}\big),\qquad t>0.   \tag{7}
$$
There is a canonical antiunitary involution $J$ preserving both
grades, implementing the bilinear pairing $\langle Jv,w\rangle$.
A smooth round-coordinate cap, normalized to unit norm, gives one
specified state $\Omega$ with $D\Omega=S\Omega=0$, $J\Omega=\Omega$.
All are natural for the equivalence in P4-SEW. This step does not yet
show positivity of $D$ or simplicity of its zero space.

**⟨1⟩1.** The inputs give all standard collared tensors, and a Weyl
change $h\mapsto e^{2u}h$ with $u=0$ near every boundary multiplies
a piece by $e^{L_h(u)}$, using the integral on that piece.

**Proof.** The standard pieces satisfy the geometric assumptions of
P4-PROJECT as used by P4-SEW. P4-RP ⟨1⟩3 supplies the trace pairing.
Apply P4-SEW. The scalars for the mixed pairing of a changed and an
unchanged piece and for the changed double acquire factors $e^{L_h(u)}$
and $e^{2L_h(u)}$ by the **closed** Weyl law. Subtract the proposed
multiple from the changed operator. Its Hilbert–Schmidt norm squared
is zero. This argument also identifies conformally equivalent pieces
whose parameterized collars are carried isometrically to one another.

**⟨1⟩2.** Changing the output embedding of the cylinder of length $t$
to $x\mapsto(t,x-\theta)$ gives (7).

**Proof.** Write $A(t,\theta)$ for this operator. Additive composition
in both parameters and the reflected adjoint with twist $-\theta$
give
$A(t,\theta)^*A(t,\theta)=A(t,\theta)A(t,\theta)^*=e^{-2tH}$.
The operators commute with all untwisted cylinders. On a finite
energy space of energy $E$ the unitary $e^{tE}A(t,\theta)$ is independent
of positive $t$ by composition with an untwisted cylinder. It is
continuous in $\theta$ by the Hilbert–Schmidt difference formula at
the end of P4-SEW, since rotation of a gluing gives continuously
varying closed metrics after identifying them by twists supported in
collars. Composition now gives a unitary representation of the circle.
Its characters have the form $e^{i\theta s}$, $s\in\mathbb Z$. Take
the direct sum with $S$ the corresponding diagonal operator.
The logarithmic period lattice of the closure has oriented periods
$2\pi i,-t+i\theta$, giving the modulus in (7). Constant area change
on a flat torus has Weyl exponent zero. Use ordinary trace sewing.
In particular the sign of the momentum uses a fixed orientation.

**⟨1⟩3.** Reclassifying one end of the untwisted cylinder as an output
defines an antiunitary $J$ with the properties above.

> **⟨2⟩1.** Denote the two-output tensor by $B_t$, with the top
> parameter $x$ and bottom parameter $-x$. It is symmetric and satisfies
> $$
> B_{t+s}=(e^{-sH}\otimes1)B_t=(1\otimes e^{-sH})B_t .
> $$
>
> **Proof.** Reverse both $t$-direction and angle to exchange the two
> outputs. Attaching a cylinder to either end proves the equalities.
>
> **⟨2⟩2.** In any graded orthonormal basis it has the form
> $B_t=\sum_j e^{-tE_j}e_j\otimes J e_j$ for an antiunitary
> involution $J$ independent of $t$.
>
> **Proof.** Step ⟨2⟩1 gives equal energies on the two legs and the
> indicated exponential factor. Contract one leg of $B_t$ with the
> corresponding leg of its adjoint. The result is a cylinder of length
> $2t$, so the remaining coefficient matrix after removing that
> exponential on each block is unitary. By symmetry it is symmetric.
> Such a matrix composed with coordinate conjugation is antiunitary
> and squares to one. The tensor formula characterizes this map
> independently of basis.
>
> **⟨2⟩3.** $J$ preserves spin.
>
> **Proof.** The angular coordinates on the two outputs sum to zero
> along a vertical generator. Adding a twist to either output changes
> the sum by the same angle. By gluing cylinders of equal lengths
> and comparing energy blocks,
> $(e^{i\theta S}\otimes1)B_t=(1\otimes e^{i\theta S})B_t$.
> Hence only equal spins occur together.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 give the map and its grade action. Turning
> an input into an output uses the displayed tensor, after attaching
> an arbitrary positive collar on that end. Removing its nonzero
> exponential in each finite block proves the corresponding duality
> rule for an existing collared piece. Its adjoint gives the two-input
> pairing with $J$, with no singular zero-length cup required.

**⟨1⟩4.** For a surface with only incoming circles, conjugating the
complex structure and conjugating each coordinate chart carries the
amplitude on $Jv_i$ to the complex conjugate of the original on $v_i$.

**Proof.** Its adjoint reverses orientation and has only outgoing
circles. Turning these ends back into inputs reverses the angular
parameters. By ⟨1⟩3 pairing each with $Jv_i$ gives the adjoint
coefficient against the original $v_i$. The same statement, using
$J$ on remaining outputs, holds for pieces with both kinds of ends.
One can first take finite energy vectors, then use boundedness.

**⟨1⟩5.** Choose on $|z|\le1$ the cap metric
$k=e^{2u(|z|)}|dz|^2$ with smooth radial exponent, constant near zero
and $u(r)=-\log r$ near one. Its state $\eta$ is nonzero and
$\Omega=\eta/\|\eta\|$ is independent of the chosen profile.

**Proof.** Its double is a smooth conformal metric on the sphere and
has strictly positive value by the frame. The square root is
$\|\eta\|$. Step ⟨1⟩1 makes any two profiles differ by a positive
scalar. Rotations preserve the cap, so $S\eta=0$. Reflection with
conjugated coordinate preserves the profile too, hence $J\eta=\eta$
by ⟨1⟩4.

**⟨1⟩6.** Appending a cylinder of length $t$ multiplies the cap
by $e^{ct/12}$.

**Proof.** In the rescaled unit disc the new conformal exponent is
$u_t(r)=u(e^tr)+t$ for $r\le e^{-t}$ and $-\log r$ outside.
Its difference from $u$ vanishes near the boundary. Since
$R_k dA_k=-2\Delta_{\rm flat}u\,dA_{\rm flat}$, integrating by parts
on the smooth disc gives
$$
 L_k(u_t-u)=\frac{c}{24\pi}
   \int_{\mathbb D}(|\nabla u_t|^2-|\nabla u|^2)\,dA_{\rm flat}
   =\frac{ct}{12}.
$$
The inner rescaled disc contributes the original Dirichlet integral
and the added annulus contributes $2\pi t$. Apply ⟨1⟩1. This also
computes the exponent locally on a cap in a larger gluing, whether
or not its full scalar vanishes.

**⟨1⟩QED.** The spectral action in ⟨1⟩2 and ⟨1⟩6 gives
$H\Omega=-c\Omega/12$. Steps ⟨1⟩1–5 give the other assertions.
Every construction used distinguished geometrical pieces and their
adjoints or positive norms, so is intertwined by the unitary equivalence.
The cap computation is consistent with [P1-FRAME](../phase-01/frame.md)
at circumference $2\pi$ and uses no vacuum simplicity hypothesis.
