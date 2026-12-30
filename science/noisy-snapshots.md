# Noisy snapshots still determine the absolute Chern number

Consider the [periodic two-orbital model](result.md) with finite-range hopping, a direct gap and one filled band. At each resolved orbital i the independent binary detector has false-positive probability $`a_i`$ and positive contrast $`b_i`$, so that its conditional mean given occupation x is $`a_i+b_i x`$. Both rates are unknown, constant across translated copies of each orbital, and $`0\le a_i\le a_i+b_i\le1`$.

**All finite reported pattern laws determine the magnitude of the Chern number.** Moreover, if any compatible band has nonzero Chern number, the laws determine both calibrations. The sign ambiguity survives. There is no uniform finite-shot guarantee as contrasts approach zero.

## Compare calibrations without measuring any phases

Write $`A,B`$ for the diagonal rate matrices and P for the occupied projection. Conditional independence and Wick's rule give the probability of all positive reports on S as the principal minor on S of

```math
K=A+\sqrt B P\sqrt B.
```

Indeed, expanding the product of conditional means selects one principal minor of P for each subset. This is the diagonal expansion of the determinant. The same expansion shows that equality of all principal minors survives adding any common diagonal and scaling rows and columns by common diagonal matrices. Negative shifts are allowed in this algebraic comparison.

Suppose a second explanation uses $`A',B',Q`$. Subtract $`A'`$ and rescale by $`B'^{-1/2}`$ on both sides of each candidate kernel. Then Q and

```math
M=E+D P D,\qquad E=(A-A')/B',\qquad D=\sqrt{B/B'}
```

have identical principal minors. This is the invertible local readout idea from [Chiral Index Under Noise](https://github.com/GoGoKo699/Chiral-Index-Under-Noise/blob/c83f86d00e8f809af3d68a8b76ea7703a9563709/science/recovery.md) applied to the **moment data**. It does not give a physically available inverse channel or complex matrix entries.

## Why the transformed kernel is a projection

Every finite compression of M has the same characteristic polynomial as the corresponding compression of Q, since its coefficients are sums of principal minors. Thus $`0\le M\le I`$ on finitely supported vectors and hence everywhere. Orders one and two give identical diagonals and entry magnitudes. Consequently

```math
(M^2)_{ii}=\sum_j |M_{ij}|^2=Q_{ii}=M_{ii}.
```

The positive operator $`M-M^2`$ has zero diagonal, so vanishes by Cauchy–Schwarz. This step uses the entire infinite data set. A finite restriction of the true projector may have no zero or unit eigenvalues.

## Bloch rigidity and the clean theorem

If either Chern number is nonzero, label that projection P. The continuous Bloch projector $`M(k)`$ has constant rank on the connected torus. Its average trace equals one by the shared diagonals with Q, so each rank is one. Put $`x=P_{11}(k)`$. This population is nonconstant. Otherwise a column of P of constant positive norm gives a smooth periodic nonvanishing section, making the line bundle trivial. In particular x ranges over an interval of positive length.

Write $`d_i=D_{ii}^2`$ and $`e_i=E_{ii}`$ for the two orbital types. The trace condition forces $`d_1=d_2=d>0`$ since

```math
1=e_1+e_2+d_1x+d_2(1-x).
```

Since $`|P_{12}(k)|^2=x(1-x)`$, the determinant condition becomes

```math
0=e_1e_2+d[e_1(1-x)+e_2 x].
```

Thus $`e_1=e_2=e`$ and the two eigenvalues of M are e and $`e+d`$. They must be zero and one in that order. Both calibrations agree, and M equals P.

The [clean proof, Sections 2–5](result.md) now applies verbatim to P and Q. In particular no new cut ambiguity was assumed away. Invertible diagonal scalings preserve each cross-block rank, and the full cut-transpose argument is needed only after recovery of the clean principal minors. It covers disconnected translated components too. If both Chern numbers vanish the magnitude already agrees, with no claim about calibration uniqueness.

Conjugating the real-space model preserves every clean law, hence also every noisy law with the same rates. A constant diagonal occupied projector illustrates why calibration can fail at zero topology. A permanently filled orbital tests only the sum of its two parameters. At zero contrast on both orbitals every model gives the same independent reports for the same false-positive rates. Continuity on any finite patch explains the lack of uniform precision as that limit is approached.

[Overview](../README.md)

[Companion analysis in Chiral-Index-Under-Noise](https://github.com/GoGoKo699/Chiral-Index-Under-Noise/blob/main/science/noisy-snapshots.md). Expand a reported principal minor by subsets. Identify the invertible operation on moment lists and show why a rank invariant alone is insufficient.

[Reproduce the finite checks](../verification/check_noisy_snapshots.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
