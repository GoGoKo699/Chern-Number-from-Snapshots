# What orientation does a snapshot lose?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with J. K. Asbóth, L. Oroszlány and A. Pályi, [*A Short Course on Topological Insulators*](https://arxiv.org/pdf/1509.02295v1), §§2.1–2.2.

The oriented Berry phase changes sign under conjugation. A snapshot probability is real and retains no such sign. The issue is whether two regions can reverse orientation independently while remaining part of one periodic projector.

The first 10 steps establish the objects needed to ask **what orientation does a snapshot lose?** The remaining 20 develop the argument for **what forces a common choice of sign?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Specify the labeled cell and orbital indices of a two-band lattice.

**M02** · Write the finite-range hopping matrix in momentum space.

**M03** · Derive the occupied-band projection from a gapped Bloch matrix.

**M04** · Use Wick contractions to obtain an all-occupied probability.

**M05** · Recover arbitrary local patterns by inclusion-exclusion.

**M06** · Extract diagonal entries and moduli from one- and two-site data.

**M07** · Identify the phase information retained by a triangle determinant.

**M08** · Write the real-space Chern trace with coordinate commutators.

**M09** · Relate its diagonal terms to products around oriented triangles.

**M10** · Test complex conjugation on all diagonal measurement statistics.

## What forces a common choice of sign?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M11** · Convert a compactly supported vector to a Laurent polynomial.

**M12** · Prove the rational eigenvalue must be a Laurent polynomial.

**M13** · Flatten the corresponding band without increasing the range to infinity.

**M14** · Apply the flat-band obstruction to both spectral subspaces.

**M15** · Exclude endpoint eigenvalues of every finite compression.

**M16** · Construct the support graph from occupation data.

**M17** · Identify the reachable translation subgroup for one orbital.

**M18** · Reduce rank-one displacement support to a single momentum coordinate.

**M19** · Prove the finite-boundary partition property using translated paths.

**M20** · Derive a Hermitian realization of a finite cut transpose.

**M21** · Check principal-minor invariance on a nontrivial cut example.

**M22** · Follow spectral information through intermediate finite matrices.

**M23** · Extract a limiting positive contraction from offending cuts.

**M24** · Use the squared entry sums to prove the limit is a projection.

**M25** · Compare the rank of its cross block with the finite-side compression.

**M26** · Reduce each surviving cut to a gauge or conjugation on the interior.

**M27** · Synchronize the triangle signs by exhausting a support component.

**M28** · Derive a finite-window existence theorem on compact gapped families.

**M29** · Compute the degree of the explicit two-band example.

**M30** · Stack two independent layers and test the limits of identifiability.

**Application.** Show that a constant orbital population gives a global section. Use the varying population to force agreement of two candidate detector calibrations. [Check the argument](../science/noisy-snapshots.md).

[Return to the result](../README.md)

## Unknown binary errors in occupation snapshots

Read J. K. Asbóth, L. Oroszlány and A. Pályi, [*A Short Course on Topological Insulators*](https://arxiv.org/pdf/1509.02295), Chapter 2, especially Eq. (2.62). Show that a constant orbital population gives a global section. Use the varying population to force agreement of two candidate detector calibrations. Then follow the [joint argument](../science/noisy-snapshots.md).
