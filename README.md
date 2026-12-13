# Problem 88 — structural exclusions, not a facet

Under the CMI disk-map assumptions in `Proof.md`, a Klein tessellation with
distinct terms needs a trivalent negative vertex and an exchange triangle.
This excludes all flat maps and all cut-balanced positive CMI sums improved
by one cut, with arbitrary block sizes, coefficients and terminal counts.
There is also a mod-two strip obstruction for singular maps. In particular
the flat result does **not** exclude all maps whose positive faces are
squares: negative valences can vary.

Run `python3 verify_certificate.py` without optimization (Python 3.10+).
The proof is analytic. The checks exhaust small local diamond and homology
tables and branch over illustrative full-block glides, not all facets or
all maps. No contraction or saturation certificate is claimed. The gated
checker was not run.
