"""Compile P8-TILE graphs into zero-based bra-to-ket replica permutations.

Input via stdin:
    {"mesh": 2, "collar": 1, "edges": [[1,1,0],[0,2,1]]}
List one [input_slot, length, twist] per output slot. Each consecutive pair
of slots belongs to one vertex. Length is in units 2*pi. The twist is
in units 2*pi/mesh. An adjoint exchanges input and output labels in order.
"""
import json
import sys


def _check_mesh(mesh):
    if type(mesh) is not int or mesh < 2 or mesh % 2:
        raise ValueError("mesh must be a positive even integer")


def _word(mesh, half_width, extensions, destinations):
    """Two triangles per half-grid square, paired along their B edge."""
    circumference = 2 * mesh
    offsets = []
    size = 0
    for extra in extensions:
        offsets.append(size)
        size += circumference * (2 * half_width + extra)
    forward = [0] * size
    backward = [-1] * size
    for rail, extra in enumerate(extensions):
        stop = 2 * half_width + extra
        target, twist = destinations[rail]
        for x in range(stop):
            start = offsets[rail] + circumference * x
            for y in range(circumference):
                if x+1 == stop:
                    # Cylinder angle y meets the next input angle y + twist.
                    nxt = offsets[target] + (y + 2 * twist) % circumference
                elif x+1 == half_width and y < mesh:
                    # Exchange banks of the slit from 0 to i*pi.
                    nxt = offsets[rail ^ 1] + circumference * (x+1) + y
                else:
                    nxt = start + circumference + y
                if backward[nxt] != -1:
                    raise ArithmeticError("nonbijective horizontal gluing")
                forward[start+y] = nxt
                backward[nxt] = start+y

    arc_a, arc_c = [], []
    for label in range(size):
        x, y = divmod(label, circumference)
        # Lower left corner in doubled coordinates is (1+x,y) modulo 2.
        sx = 1 if x % 2 else -1
        sy = 1 if not y % 2 else -1
        if sx == sy:
            arc_a.append(label - y + (y-sy) % circumference)
            arc_c.append((forward if sx == 1 else backward)[label])
        else:
            arc_a.append((backward if sx == 1 else forward)[label])
            arc_c.append(label - y + (y+sy) % circumference)
    return tuple(arc_a), tuple(range(size)), tuple(arc_c)


def tile_word(mesh, edges, collar=1):
    """Compile the oriented four-ended network of P8-TILE."""
    _check_mesh(mesh)
    if type(collar) is not int or collar < 1:
        raise ValueError("positive integer collar required")
    if not edges or len(edges) % 2:
        raise ValueError("two output slots per vertex required")
    seen = set()
    for target, length, twist in edges:
        if any(type(x) is not int for x in (target, length, twist)):
            raise TypeError("use integer targets, lengths and twists")
        if not 0 <= target < len(edges) or target in seen or length < 0:
            raise ValueError("input slots must be a permutation, lengths nonnegative")
        seen.add(target)

    # Each rail starts on an input sheet and exits at the opposite output
    # label by continuation along the angle -pi/2 in the annulus.
    rail_edges = [edges[i ^ 1] for i in range(len(edges))]
    extensions = [2 * mesh * length for _, length, _ in rail_edges]
    destinations = [(target, twist % mesh) for target, _, twist in rail_edges]
    return _word(mesh, 2 * collar * mesh, extensions, destinations)


def cylinder_word(mesh, length, twist):
    """Degenerate check with a lone twisted flat cylinder closed to a torus."""
    _check_mesh(mesh)
    if type(length) is not int or length < 1 or type(twist) is not int:
        raise ValueError("positive integer length and integer twist required")
    return _word(mesh, 0, [2 * mesh * length], [(0, twist % mesh)])


if __name__ == "__main__":
    try:
        word = tile_word(**json.load(sys.stdin))
        print(json.dumps({"copies": len(word[0]), "word": word}))
    except (TypeError, ValueError) as exc:
        sys.exit(f"invalid input: {exc}")
