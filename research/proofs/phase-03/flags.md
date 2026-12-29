# P3-FLAG · Which order information can a marked tower lose?

**Inputs.** Let $X$ be any connected closed oriented surface of genus
$g\ge2$ and let $D\ge2$. Use the marked connected flag rule (4) of
[P3-TRANSFER](transfer.md). Keep the final projection $p:Y\to X$,
up to isomorphism over the identity. Index the rows of the flag count
by **all** ordered factorizations $w=(m_1,\ldots,m_k)$ of $D$ with
$m_i\ge2$. Index columns by connected degree-$D$ coverings $p$. There
are no invariance, limit or physical assumptions on a scalar test of
a column.

**Output.** The integer matrix $f_w(p)$ has a square submatrix of
determinant one. In particular there is no nonzero universal linear
relation between these marked flag sums, even at a fixed base and total
degree. All witnesses have two explicit permutation generators. The
submatrix and its inverse are given by refinement and inclusion-exclusion.

**⟨1⟩1.** A transitive action containing the full cycle $T:x\mapsto x+1$
on $\mathbb Z/D$ has at most one invariant partition with any given
number $d$ of blocks. It must be congruence modulo $d$ for $d\mid D$.

**Proof.** The equivalence relation is invariant by translations. The
class of zero is closed under differences and hence a subgroup, and
all other classes are its translates.

**⟨1⟩2.** For any desired factorization $v=(n_1,\ldots,n_j)$ there
is a permutation $S$ preserving precisely the congruences modulo
$$
1,\ n_1,\ n_1n_2,\ \ldots,\ D.                                        \tag{1}
$$
Write $x$ in mixed radix, least significant digit first, with digits
$0\le x_i<n_i$. At position $i$ swap the digit values zero and one if
**all earlier original digits are zero**. Otherwise leave it unchanged.

> **⟨2⟩1.** The rule defines a bijection and preserves (1).
>
> **Proof.** Recover the original digits successively from the output
> since each earlier decision is then known. Agreement on a prefix
> is preserved, and prefix agreement is exactly the stated congruence.
>
> **⟨2⟩2.** It suffices to rule out preservation on a suffix with
> first radix $a$, modulo a divisor $b>1$ of its product with $a\nmid b$.
>
> **Proof.** For a divisor outside (1), take the largest prefix product
> $P$ dividing it, and divide by $P$ to get $b$. Restrict to numbers
> whose digits in that prefix are all zero. Their output prefixes agree,
> and the suffix action is exactly the rule with the shorter list.
>
> **⟨2⟩3.** For $a\ge3$ such preservation is impossible.
>
> **Proof.** Put $h=\gcd(a,b)<a$. There exists a residue
> $t\in\{2,\ldots,a-1\}$ congruent to one modulo $h$. For $h=1$ take
> two, otherwise take $1+h$ since $a\ge2h$. Choose inputs one and
> $y$ with $y\equiv t\bmod a$, $y\equiv1\bmod b$ by the Chinese
> remainder theorem. Representatives fit in the suffix since the least
> common multiple divides its product. Input one moves to zero and
> $y$ is unchanged. The outputs disagree modulo $b$.
>
> **⟨2⟩4.** For $a=2$ such preservation is also impossible.
>
> **Proof.** Then $b>1$ is odd, so after the initial run of $k\ge1$
> binary digits there is a nonbinary digit. Take the input with those
> $k$ zeros, next digit two and remaining digits zero. It moves by
> $2^k-1$. There is an odd representative of its residue modulo $b$
> since the suffix product is divisible by $2b$. That representative
> moves by $-1$. The displacements differ by $2^k$, nonzero modulo $b$.
>
> **⟨2⟩QED.** The prefix and suffix arguments ⟨2⟩1–4 prove the claim.

**⟨1⟩3.** There is a based cover $p_v$ with invariant partitions
exactly (1).

**Proof.** In the standard surface presentation send the first two
$a$-generators to $T,S$, all $b$-generators and any other generators
to identity. The relation is satisfied and $T$ ensures transitivity.
Use P3-TRANSFER ⟨1⟩1. Now apply ⟨1⟩1–2.

**⟨1⟩4.** The selected submatrix is $f_w(p_v)=1$ if $v$ refines $w$,
and zero otherwise.

**Proof.** Each required number of blocks must be a prefix product
of $v$. If all are, the unique congruence partitions are automatically
nested. This is precisely the condition that $w$ be obtained by
multiplying consecutive groups of factors of $v$. It also shows that
the selected columns are distinct. Order by length to obtain an upper
triangular matrix with diagonal one. Between $w$ and any refinement
$v$ every subset of the new breakpoints can be kept independently.
Thus the inverse entry on this interval is $(-1)^{|v|-|w|}$, where
the bars count factors, by the binomial identity.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the required minor. The reciprocal deck
orders in P3-TRANSFER multiply columns by nonzero scalars and preserve
linear independence over $\mathbb C$.

## Scope

Unit factors would insert identity operations. Genus one has the
relations of P3-HECKE and the sphere has no nontrivial connected
unramified covers. This proof keeps the projection. Dropping it requires
control of distinct top projections whose source surfaces are isomorphic.
A restriction to a particular physical family could impose further
relations even where the geometry does not.
