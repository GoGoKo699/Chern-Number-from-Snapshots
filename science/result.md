# Which band topology survives a fixed occupation measurement?

Take an infinite square Bravais lattice with two resolved orbitals per cell. The single-particle Hamiltonian is translation invariant, Hermitian and finite range. Its two Bloch eigenvalues are separated everywhere on the momentum torus. Fill the lower band, giving a number-conserving Slater state with spectral projection P. The data consist of the joint occupation probabilities on **every finite labeled set of orbitals**, in this one fixed basis. They can be obtained by repeating an ideal position measurement on identically prepared ground states. No phase rotation is performed.

**Theorem.** If two such models have identical data, their occupied-band Chern numbers agree in absolute value. The sign is generally inaccessible. For four orbitals and two occupied bands even the magnitude can be inaccessible.

The proof combines a finite matrix theorem with a constraint special to topological band projections. Its main difficulty is that some finite matrices permit conjugating only part of the matrix without changing the data.

## 1. What a snapshot gives

Denote a site and orbital together by i and put $`P_{ij}=\langle c_j^\dagger c_i\rangle`$. Wick's rule for distinct indices gives

```math
\Pr(n_i=1\text{ for all }i\in S)=\det P[S,S].
```

Inclusion-exclusion then gives all pattern probabilities. In particular equal data for P and Q fix the diagonals and all entry magnitudes by minors of orders one and two. Define their common support graph by the nonzero off-diagonal entries.

With X and Y the two cell coordinates and $`\tau`$ the sum over orbitals of diagonal entries at the origin, use

```math
C(P)=2\pi i\,\tau\big(P[[X,P],[Y,P]]\big)
=\frac1{2\pi i}\int_{\mathbb T^2}
\mathrm{Tr}\big(P(k)[\partial_1P(k),\partial_2P(k)]\big)\,d^2 k.
```

The equality follows by Fourier transformation since a coordinate commutator becomes i times a momentum derivative. The gapped finite-range Bloch matrix is analytic and its spectral projector extends to a strip about real momenta by local contour integrals and compactness. Its entries therefore decay exponentially in distance, justifying all coordinate-weighted sums. In particular each diagonal term is a sum of triangle products $`P_{ij}P_{jk}P_{ki}`$ with real oriented area weights. It is invariant under arbitrary diagonal unitary conjugation and reverses sign under complex conjugation after multiplication by $`2\pi i`$.

We may assume $`C(P)\ne0`$. If both indices vanish there is nothing to prove, and otherwise choose P to be one with nonzero index.

## 2. No compact vector on either side of the gap

For any nonempty finite S every eigenvalue of $`P[S,S]`$ lies strictly between zero and one. Indeed a zero or unit eigenvalue would give a nonzero finitely supported vector in the kernel or range of P. This follows from $`P^2=P`$ by evaluating its quadratic form on the vector extended by zero.

To see why such a vector is impossible, Fourier transform it to a two-component Laurent polynomial w. Both bands have rank one, so w is an eigenvector of the Bloch Hamiltonian wherever w is nonzero. A nonzero component gives that band's energy as a quotient of Laurent polynomials, by dividing the corresponding component of $`H(k)w(k)`$ by it. The characteristic equation is monic. Substituting the quotient and clearing denominators gives a Laurent identity, because it holds on an open subset of the real torus. The Laurent polynomial ring over the complex numbers is a unique factorization domain, and a rational root of a monic polynomial over it belongs to the ring. In reduced form the denominator divides a power of the coprime numerator and must be a unit.

The energy is consequently a Laurent polynomial on the whole torus by continuity. Subtract it times the identity from H. This produces an exactly flat isolated band of a Hermitian finite-range Hamiltonian. The [flat-band obstruction of Chen, Mazaheri, Seidel and Tang](https://arxiv.org/abs/1311.4956) gives Chern number zero for this band. The two Chern numbers sum to zero since the combined bundle is trivial. Either choice contradicts the hypothesis.

## 3. Geometry of a support component

Some edge joins orbitals of different types. Otherwise the Bloch projector is diagonal and, by continuity and rank one, constant. Choose a translation d from type one to type two along such an edge. In the component of the type-one origin, the reachable type-one cells form a subgroup H of the lattice, since paths can be translated and reversed. The reachable type-two cells are exactly $`d+H`$ by the chosen edge. All other components are translates.

This subgroup must have rank two. Translating the second orbital's cell label by d gives a periodic diagonal change of Bloch frame, which preserves the bundle's Chern number. Every remaining Fourier displacement is in H. At rank zero the projector would be constant, and at rank one it would depend on only a single linear combination of the two momenta. The curvature integrand would vanish.

One consequence will be useful. If a partition of this component has

```math
\sum_{i\in S,\,j\notin S}|P_{ij}|^2\lt\infty,
```

then one side is finite. To prove this, choose finite paths realizing the two basis steps of H on type-one vertices. Include all H-translates of their edges and of the edge joining orbital types. Only finitely many edge patterns occur in this subgraph, each with a fixed positive weight. Hence just finitely many of its edges can cross the partition. Each crossing edge lies on only finitely many translated paths of the chosen types. Thus in the ordinary square grid of basis steps on H only finitely many neighboring pairs have different colors. Outside a sufficiently large box this grid is connected, so all but finitely many type-one vertices have one color. The chosen orbital edges give the same conclusion for type two.

## 4. Resolving ambiguity on a finite interior

We use [Chatterjee, Ghosh, Gurjar and Raj, Theorem 1.1 and Definition 2.10](https://arxiv.org/abs/2410.01961). Two irreducible finite matrices with the same principal minors are related by a sequence of cut transposes, followed by diagonal similarity, possibly with a transpose. A cut has rank-one off-diagonal blocks. For a Hermitian matrix the operation can be written

```math
\begin{pmatrix} A & u v^\dagger\\ v u^\dagger & B \end{pmatrix}
\longmapsto
\begin{pmatrix} A & u v^T\\ \bar v u^\dagger & B^T \end{pmatrix}.
```

This version retains Hermiticity and entry magnitudes. Choices of factors change the result only by a diagonal similarity, since a nonzero rank-one factorization is unique up to reciprocal scaling. A diagonal similarity before a step can likewise be moved after it by substituting the rescaled factors and inverting the diagonal on the transposed block. Thus every intermediate can be taken Hermitian. All principal minors, and therefore the characteristic polynomial of every compression, stay fixed. Each intermediate is a positive contraction when the original is. Diagonal similarity between Hermitian matrices on a connected graph reduces to a unitary gauge since the moduli of the scaling entries must coincide along edges.

Fix a finite connected set F in one component. Exhaust that component by increasing finite connected sets containing F. Apply the theorem on each set. **Eventually no cut at any intermediate step can divide F with at least two of its vertices on each side.**

Suppose the contrary and select one offending intermediate on each of an infinite sequence of larger sets. Extract a diagonal subsequence on which all entries and all partition colors converge pointwise. The limiting matrix M is a positive contraction by its finite quadratic forms. All entry moduli are those of P. In particular

```math
(M^2)_{ii}=\sum_j |P_{ij}|^2=P_{ii}=M_{ii}.
```

The positive operator $`M-M^2`$ with zero diagonal vanishes by Cauchy–Schwarz. Thus M is a projection. Its limiting cross block has rank at most one because all its two-by-two minors vanish. This bounded rank-one block is Hilbert–Schmidt, so the finite-boundary argument of Section 3 applies. Call the finite side S. It contains at least two vertices. Writing $`A=M[S,S]`$ and W for the cross block gives

```math
A(I-A)=WW^\dagger.
```

The left side has rank equal to the size of S by Section 2 and preservation of all principal spectra. The right side has rank at most one. This contradiction proves the assertion.

On F each remaining cut transpose either acts only by a diagonal phase or is full conjugation up to diagonal phases. Indeed, when the transposed side meets F in a single vertex, conjugating its sole cross factor changes only that vertex's phase. For a single vertex on the other side compose with full conjugation to reduce to the previous case. Empty intersections are immediate. These alternatives are closed under composition, even when the sequence of operations grows with the box. Thus $`Q[F,F]`$ is a diagonal gauge of either $`P[F,F]`$ or its conjugate.

## 5. Recovering the magnitude

Let F itself increase through connected sets exhausting the component of the origin. Along an infinite subsequence the conjugation choice is fixed. Every finite triangle in this component then has the same product for Q as for P, or its complex conjugate, with **one common choice**. Both orbital types occur in this component, though their chosen representatives may have different cell labels. Translation invariance moves each representative back to its type's origin without changing any triangle product or coordinate difference. The choice therefore works for both terms of the cell trace. Absolute convergence in Section 1 yields $`C(Q)=C(P)`$ or $`C(Q)=-C(P)`$.

The ideal infinite data assumption also implies an existence statement for bounded families. Impose fixed upper bounds on hopping range and coefficients and a positive lower bound on the direct gap. This parameter set is compact. Chern number is locally constant, so the pairs with different absolute indices form a compact set. Each such pair is distinguished by a continuous finite occupation probability. A finite subcover gives a finite window and a positive uniform separation in the maximum difference of these probabilities, whenever such pairs exist. Estimating all of these frequencies to less than half this margin and comparing to the compact families would distinguish the magnitudes. This argument furnishes no useful size, precision or computation bound.

## 6. Sharp limitations and comparison

Consider the lower band of

```math
H(k)=\sin k_x\,\sigma_x+\sin k_y\,\sigma_y+
(1+\cos k_x+\cos k_y)\,\sigma_z .
```

It is gapped because the two sine components vanish simultaneously only at the four high-symmetry momenta, where the mass is nonzero. Its normalized coefficient vector covers the south pole once, transversely at $`(\pi,\pi)`$. For $`P=(I-\hat h\cdot\sigma)/2`$, Pauli multiplication in the curvature formula gives minus the degree of this unit-vector map, so the magnitude is one. Complex conjugating the real-space hopping conjugates the projection, preserves all principal minors and reverses the sign. Two independent identical copies therefore have magnitude two, while conjugating just one gives zero with unchanged occupation statistics, even with resolved copy labels.

[Local Correlation Topology](https://github.com/GoGoKo699/Local-Correlation-Topology/blob/35634da27d23b37561ecfcb6b22fdf76555b0583/science/theory.md) uses complex covariance measurements at the parent hopping range to determine signed topology. [Wang, Soluyanov and Troyer](https://arxiv.org/abs/1303.1061) combine in-situ and time-of-flight detection. [Cian and collaborators](https://arxiv.org/abs/2005.13543) use randomized measurements. Here the fixed basis sacrifices the sign, and the two-band restriction allows the remaining ambiguity to be controlled by the flat-band and finite-matrix theorems. Interacting systems and unresolved orbital labels would change the proof at its first step.

The [finite check](../verification/check.py) tests the conjugation and stacking examples and a nontrivial cut transpose. It does not replace the infinite-volume argument.
