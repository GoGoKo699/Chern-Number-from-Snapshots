"""Compare explicit binary errors with determinants and invert all moments."""
import itertools
import numpy as np

rng = np.random.default_rng(43)
n = 6
z = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
u = np.linalg.qr(z)[0][:,:n//2]
P = u @ u.conj().T
a = np.tile([.13,.02], n//2)
b = np.tile([.49,.88], n//2)
K = np.diag(a) + P * np.sqrt(np.outer(b,b))

def subsets(s):
    return itertools.chain.from_iterable(itertools.combinations(s,i) for i in range(len(s)+1))

def minor(matrix,s):
    return np.linalg.det(matrix[np.ix_(s,s)]).real

def transform(matrix,s,offset,scale):
    return sum(minor(matrix,t)*np.prod([scale[i] if i in t else offset[i] for i in s]) for t in subsets(s))

for s in subsets(range(n)):
    assert abs(transform(P,s,a,b)-minor(K,s)) < 1e-11
    assert abs(transform(K,s,-a/b,1/b)-minor(P,s)) < 1e-11
    assert abs(minor(K,s)-minor(K.conj(),s)) < 1e-11
assert np.linalg.norm(K-K@K) > .01
print("64 subsets checked in both directions, including empty subset")
