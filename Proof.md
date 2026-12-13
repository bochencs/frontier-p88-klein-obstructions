# Three obstructions for CMI cellulations of the Klein bottle

These necessary conditions work at arbitrary terminal count, including a
purifier, without any elementary-exchange or uniform-shore-size assumption.
They do not assert that all facets admit a particular CMI decomposition.

## Model and conclusions

Use a connected closed disk cellulation with vertices labelled by negative
entropy terms and faces by positive ones. Ignore extra terms not in the
cellulation. A label is a nontrivial bipartition of the terminal set T,
identified with either shore modulo complementation. At each edge the two
vertices and two faces in cyclic incidence order have representatives

$$V,\quad V\cup A,\quad V\cup A\cup B,\quad V\cup B$$

with $V,A,B,T\setminus(V\cup A\cup B)$ nonempty and disjoint. This is the
ordinary CMI diamond, allowing arbitrary blocks. Require simple links with
distinct neighbor labels in the radial map and valences at least three
(in particular no digon faces). These are explicit hypotheses, not an
inference about the gated checker. Put $t=|T|$.

For **each** legal cellulation that is a Klein bottle:

1. For distinct term labels within each color there must be trivalent
   negative vertices. In fact their number equals
   the sum of all valence excesses above four on both sides of the radial
   map. In this nonflat case the graph on terminals joining every pair
   exchanged across some diamond contains a triangle.
2. With the same distinctness, if the inequality is superbalanced in the cut sense below and can be
   written as a strictly positive weighted sum of the displayed CMIs minus
   nonnegative multiples of extra entropy terms, at least two distinct
   extra cuts are necessary. More precisely the exchange graph must be
   complete multipartite with at most $2^k$ parts for k extra cuts. Thus
   even a singular Klein map cannot use a one-cut improvement of this type.
3. The graph of odd exchange counts must be empty, complete multipartite
   with an even number m of parts and at least $\binom m2$ different
   diamonds, or the exclusive-or of two disjoint-clique decompositions on
   the same subset of terminals. For elementary exchanges only the empty
   and complete graphs are possible, the latter requiring even t.

## Radial map and flat obstruction

Join each face center to the vertices of its face. Each original edge
gives a square in this radial map. A radial edge carries the block toggled
between its endpoint labels. This is unambiguous: two compatible distinct
splits in strict inclusion position have exactly one empty intersection
among their four shore intersections, so the nested representatives are
unique up to simultaneous complement and reversal of inclusion. The block
is their symmetric difference. Opposite sides of a square carry identical
blocks; adjacent sides carry disjoint nonempty blocks. At a positive center
the contained and containing neighbors alternate relative to a fixed shore
of the center, by the diamond rule. So its degree is even.

Suppose every degree is four. With unit Euclidean squares the resulting
metric is flat, including at vertices. Its universal cover is the square
grid: developing squares by reflection gives a local isometry to the plane,
well defined since four fit at every vertex and the cover is simply connected;
completeness (compact base) permits lifting all straight segments and makes
this a covering of the simply connected plane. Deck transformations are
grid isometries, act freely and preserve all labels. Horizontal edge blocks
are $A_i$ on intervals $[i,i+1]$ independent of row, vertical blocks $B_j$
independent of column. Every $A_i$ is disjoint from every $B_j$. Consecutive
blocks in either sequence cannot be equal: toggling twice would give equal
labels at two different neighbors in the middle link.

A nonorientable quotient needs an orientation-reversing grid isometry.
It cannot exchange axes, since then some horizontal and vertical blocks
would coincide. After interchanging coordinates it must be
$(x,y)\mapsto(c-x,y+d)$ for integers c,d. For c even the two horizontal
edges incident on the reflection column have equal blocks, impossible.
For c odd start at $((c-1)/2,0)$ and go to its image by one horizontal
step then vertical steps. The total symmetric difference of blocks must
be empty or T since endpoint splits agree. It contains the central
horizontal block, hence equals T. Thus the central block is the union of
**all** horizontal blocks, and the vertical blocks along the path have
symmetric difference precisely its complement. In particular each adjacent
horizontal block is a nonempty proper subset of the central one. Also d is
odd by preservation of the radial bipartition. This is the full-block
glide exception. It cannot occur for elementary exchanges, or whenever
opposite neighbors at a positive center on the same side are incomparable:
at the positive endpoint the two toggles give strictly nested neighbors.
No such incomparability is presumed for arbitrary block data.

**A second glide rules out this last case for distinct labels.** The deck
group has a least positive pure horizontal translation length H: the
translation subgroup has finite index (linear parts are grid symmetries),
so two points of the integer horizontal axis are in the same translation
orbit by finiteness of the quotient. H is even by the radial coloring and
is at least four by distinct neighbors. Shift coordinates so $c=-1$.
Compose the glide with translation by H. Its reflection interval now has
endpoints $H/2-1,H/2$ instead of $-1,0$. Both intervals toggle the same
entire horizontal support U by the preceding argument.

Fix one row. Choose representative shores consistently along it by toggling
the blocks. Their vertical bits never change. At either full interval
the two shores are nested and differ by U, so the horizontal bits at its
ends are respectively all zero and all one in some order. In particular
the all-one endpoints have identical labels. They have the same radial
color as well: along a row the direction of strict inclusion alternates,
because opposite steps out of a positive vertex have the same sign, and
at a negative vertex all steps out have the same sign. The two all-one
endpoints are local maxima. Their horizontal distance is positive and
strictly less than H. They cannot be deck equivalent: a horizontal-axis
reflection with glide would compose with the given vertical-axis glide
to give a half-turn with a fixed point. A vertical-axis reflection with
glide changes the row, and a half-turn itself is impossible. Only a pure
horizontal translation remains, contradicting minimality of H. Thus the
same term occurs at two distinct sites of the same color. Choosing the
all-zero endpoints gives the same contradiction in the other color.
Injectivity in **either** color suffices. This argument uses neither a
weight rule nor a convention for pruning compatible pairs.

**Full incidence also excludes the exception**, independently of the
incomparability rule. Suppose every compatible positive/negative pair in
the map is incident (compatibility means some choice of strict inclusion).
At the positive endpoint choose its shore X so the horizontal neighbors
are $S\subsetneq L\subsetneq X$. At L all neighbors can be represented
as supersets of L: the diamond rule propagates the addition sign around
the link starting from X. A vertical neighbor is thus $P=L\cup B$ with B
vertical. As $S\subsetneq P$, full incidence requires an edge from S to P.
Its unique block is $(L\setminus S)\cup B$, meeting both supports, which
is impossible. This proof only uses full incidence among participating
labels. Thus both full incidence and, separately, using only immediate
nestings suffice for the nonflat conclusion.

In fact even without incomparability the flat case forces a complete
bipartite exchange graph, because every horizontal block meets every
vertical direction in a square and the two supports partition T. Thus
the presence of just one exchange triangle always rules out flatness.

## Curvature and weights

Euler characteristic zero and quadrangular faces imply that the sum of
degree minus four is zero. Only negative vertices can have degree three.
In the nonflat case there is at least one. If there is just one, the only
excess is a single degree-five negative vertex.
Each degree-three vertex has three pairwise disjoint incident blocks,
which give a triangle by selecting one terminal from each. The lower bound
from curvature on the number of trivalent negative vertices is one; it is two
if some positive face has degree greater than four, since positive degrees are
even.

For each terminal pair evaluate an entropy term at one if its cut separates
the pair and zero otherwise. These are entropy vectors of single edges.
The cut-balance hypothesis is that the inequality vanishes on all of them.
In one diamond the sum of face evaluations minus the two vertex evaluations
equals twice the indicator that the pair joins A and B, by checking the
four shores. Thus if the formal linear functional is
$$\sum_D w_D\,\mathrm{CMI}_D-\sum_{j=1}^k b_j S_{U_j},\qquad w_D,b_j>0,$$
the exchange graph joins exactly the pairs with different k-bit membership
codes in the extra cuts. This proves the multipartite claim and the triangle
obstruction. In particular, a single extra cut forces flatness and hence the
glide exception, and that cut is precisely the horizontal/vertical split.
With distinct labels this is impossible by the second glide. This test
concerns equality of formal linear combinations; it does not
presume that validity or contraction alone implies the displayed form.

## Strip parity and the odd case

Draw the two midsegments across each radial square, continuing straight
across each side. The resulting closed curves (strips) carry the block on
the sides they cross. Each strip is simple: a self-crossing would put the
same block on adjacent sides. Strips carrying any fixed terminal i are
pairwise disjoint. Let their mod-two sum be $L_i$. For every pair i,j,
$L_i+L_j$ bounds: take the union modulo two of dual cells about radial
vertices whose split separates i and j. Across a radial edge that predicate
changes precisely when the block contains exactly one of i,j. Thus all
$L_i$ have one homology class h. Crossings between $L_i,L_j$ count the
exchanges of i,j. Shared strips cause no actual crossings but contribute
their **self-intersection** to the homology pairing; we must account for
them before drawing a parity conclusion.

On the Klein bottle the mod-two pairing is the two-bit dot product:
view it as a connected sum of two projective planes; the two disjoint
crosscap cores each have self-intersection one by a transverse push-off
in a Möbius band, and form a basis since the mod-two first Betti number
is two by Euler characteristic and closed-surface mod-two duality. Let
$M_{ij}$ denote the number of diamonds exchanging terminals $i$ and $j$. A
simple strip is one-sided exactly when its self-pairing is one. Consequently
the exact parity formula is
$$ M_{ij}=h\cdot h+\#\{\text{one-sided strips carrying both i,j}\}\pmod2.$$

If $h\cdot h=1$, choose the basis order so $h=(1,0)$. For any strip of
class z carrying i, $z\cdot h=z\cdot z$ by disjointness, so z is zero or
$(1,0)$. Each terminal belongs to exactly one one-sided strip, since two
of class $(1,0)$ cannot be disjoint. Their blocks therefore partition T.
Every pair of different one-sided strips crosses oddly. The length in
squares of a strip is odd exactly when it is one-sided: follow one endpoint
of the crossed radial edge along the strip; its radial color changes in
each square, and the return swaps endpoints exactly for a twisted band.
Null strips cross each one-sided strip evenly. Hence the number m of
one-sided strips is even and there are at least $\binom m2$ squares.
For elementary exchanges m=t. For blocks the count need not equal t.

If $h=(0,0)$ no one-sided strip occurs by the same dot-product test. If
$h=(1,1)$, each terminal either belongs to one strip of each one-sided
class, or none: its two-sided nonzero contributions are multiples of
$(1,1)$, and at most one strip of each one-sided class can contain it.
This gives the parity test in all cases, without assuming uniform ranks.
Indeed for $(1,1)$ the two families of one-sided strips give two partitions
of the same subset, with odd pairs exactly those together in just one
partition. For elementary blocks neither partition contributes an edge.
For odd self-pairing the parity formula instead gives the complete graph
between the m blocks and no edges within them.

## Relation to the task

These are topological and cut-vector filters, not an existence proof. They
apply separately to every permitted cycle choice satisfying the stated
hypotheses. They neither assume a particular implementation of the gated
checker nor derive the weighted CMI representation from facetness.
The starting diamond convention is the CMI rule of Czech and Shuai
(arXiv:2501.17222); compare the finite seven-party search reported in
Physics Commons #548. No numerical exclusions from that search are used.
