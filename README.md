# Reading a Chern number from occupation snapshots

**Can a camera that sees particles but misses their phases identify a topological band?** For one filled band in a gapped, periodic two-band model with finite-range hopping, the full occupation statistics determine the **magnitude** of the Chern number.

The camera must distinguish orbitals. It always measures the same basis, and the result assumes access to joint probabilities on every finite patch. It gives neither a single-shot classifier nor a practical sample bound.

| What changes in the Hamiltonian? | What changes in the images? |
| --- | --- |
| Conjugate every hopping amplitude | The Chern number reverses sign. All probabilities agree. |
| Stack two bands of equal handedness, then conjugate one layer | The magnitude can fall from two to zero. All probabilities still agree. |

Why does the second ambiguity disappear with just two orbitals per cell? The data fix every principal minor of the occupied-band projector. A finite matrix can admit a partial conjugation across a rank-one cut. In the infinite lattice, such a cut through the interior would force a compactly supported vector in a topological band, in conflict with a flat-band obstruction.

## Explore the result

Read the [model and proof](science/result.md) or follow the [30 learning milestones](learning/README.md). Run `python3 verification/check.py` with NumPy for the [finite checks](verification/check.py).

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Unknown binary errors in occupation snapshots

All orbital-resolved finite laws still determine the absolute Chern number of a gapped finite-range two-band model with one filled band. Independent positive-contrast readout may be uncalibrated but must repeat by orbital type.

[Derivation](science/noisy-snapshots.md) · [Chiral-Index-Under-Noise](https://github.com/GoGoKo699/Chiral-Index-Under-Noise)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
