# Research log — 2026-12-13

Read P88 and the supplied #548 issue body. Changed from the original map
to the radial quadrangulation to track arbitrary toggled blocks. A single
glide can reflect through an edge, so a proof based just on excluding
reflection through a vertex would be insufficient. A second axis forces
duplicate extrema. Independently, compatibility of all nested pairs would
force a forbidden mixed-direction block. For singular maps use curvature,
the single-edge entropy tests and strip homology. Shared blocks require a
self-intersection correction in the parity formula.

The finite glide check fixes vertical masks 2,3,1,5,4,6, uses horizontal
support sizes 2 through 5 and half-periods 3 through 6, pruning repeated
states in the initial half and enforcing alternating strict inclusions.
It reflects and complements the other half, then checks the repeated
labels and a missing nesting. These are diagnostic instances; the proof
does not bound the support or period. See proof_verification_output.txt.
