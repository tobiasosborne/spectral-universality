# P8-WORD · Which three permutations implement a four-point matching?

[Register](../../dag.md#p8-word) · [Compiler](tile.py) · [Tests](test_tile.py)

**Inputs.** Use [P8-TILE](tile.md), integer collar parameter $a$,
even mesh $D\ge2$ and $2V$ instructions $(p_e,k_e,b_e)$ in order
of output slots. Consecutive pairs of slots correspond to vertices,
the two outputs ordered $i,-i$ and inputs $1,-1$. On an adjoint
exchange roles in the same order. The zero-based input slots $p_e$
form a permutation, $k_e\ge0$ and $b_e$ are integers. Use
[P3-TRIPLE](../phase-03/triples.md) for the bra marking.

**Output.** The integer algorithm in steps 1–3 gives the three
bra-to-ket permutations on exactly the copies of P8-TILE (1).
The [script](tile.py) implements the algorithm. Its comparison
tests against [Phase III's implementation](../phase-03/replica.py)
are finite code checks, without an independent review claim.

**⟨1⟩1.** Subdivide the torus of P8-TILE (2) into half-unit
squares. Pull back this grid. Each little square contains one
bra and one ket triangle joined on $B$.

**Proof.** In doubled coordinates the black vertices above junction
zero are even-even, the white ones above one odd-odd, and the others
above infinity. Each little square has one diagonal from black to
white. It is the inverse image of the interval $B=(0,1)$, dividing
the square into two reflected triangles. The segment joining the
two remaining corners is not part of this subdivision. By P8-TILE
steps 1–4 the slits and seams lie along whole sides and all
branch points are vertices.

**⟨1⟩2.** Number the squares along strips starting at input slots.
On each strip use angular rows $0\le y<2D$ cyclically and time
columns $0\le x<4aD+2Dk_e$ where $e$ is the **opposite** slot
of that vertex, namely the starting slot with its last bit toggled.
The forward neighbour in time is the following column, with
two exceptional transitions.

* On crossing from column $2aD-1$ to $2aD$ for $y<D$, switch to
  the paired strip of the same vertex with the same $y$.
* On leaving the last column go to the first of input strip
  $p_e$ with row $y+2b_e\bmod 2D$.

**Proof.** The strip follows one uncut cylindrical sheet with
the specified additional edge attached. Along the negative
imaginary ray used in P8-TILE step 4, input 1 continues to
output $-i$ and input $-1$ to output $i$. Reversing time on
the reflected piece inverts the same transposition. The upper
half of the angular interval at the middle column boundary is
the slit from zero to $i\pi$ in the $w$ coordinate, giving the
bank exchange. The change in angular label at the cylinder
output is positive by P8-TILE step 2. These rules are bijective,
including length-zero edges, and their inverse gives the backward
neighbour. Different lengths of the two strips affect only the
part beyond the slit. Number by strips, then columns, then rows.

**⟨1⟩3.** In a given square put $s_x=(-1)^{1+x}$ and
$s_y=(-1)^y$. Label the bra and ket by their common square.
Take $\sigma_B=1$. The shifts to the ket squares of the other
two arc images are
$$
 \begin{array}{c|cc}
     & A&C\\ \hline
 s_x=s_y & (0,-s_y)&(s_x,0)\\
 s_x\ne s_y &(-s_x,0)&(0,s_y).
 \end{array}
$$
Interpret time shifts by step 2.

**Proof.** The corner of least time and angle has doubled torus
parity $(1+x,y)\bmod2$ because the offset is $1/2$ and all
strip lengths are even. The vector from black to white is
$(s_x,s_y)$ in these units. The bra has negative orientation
in the order black, white, infinity by P3-TRIPLE. For equal
signs the third vertex of the bra is horizontally adjacent to
black. For unequal signs it is vertically adjacent. Crossing
the black-to-infinity and white-to-infinity sides gives the
displayed shifts. The adjacent triangle is a ket by reflection
across the corresponding real arc.

**⟨1⟩QED.** The grid and neighbour rules in steps 1–3 fix every
entry of the permutations and use one constant-size record per
square. A check with a pure cylinder closes time after length
$2\pi k$ using the same angular rule. Its ordered periods in
the scaled torus plane are $Di,-Dk+ib$ and hence, after
rotation, $D,b+iDk$. The tests include both signs of a
distinguishing skew case, the reflected double, self-edges,
all two-vertex slot permutations and an asymmetric adjoint.

## Reproduction

From the repository root run

```sh
echo '{"mesh":2,"collar":1,"edges":[[1,1,0],[0,2,1]]}' |
  python3 -B research/proofs/phase-08/tile.py
python3 -B research/proofs/phase-08/test_tile.py
```

The example emits three arrays on 112 copies. No ground state
is read and no overlap is estimated by the compiler.
