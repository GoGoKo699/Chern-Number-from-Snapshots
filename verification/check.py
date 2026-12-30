"""Check order-by-order minors, chirality and a finite cut (NumPy)."""
from itertools import combinations
import numpy as np

def compare_minors(A,B):
    n=len(A)
    for k in range(1,n+1):
        for subset in combinations(range(n),k):
            s=np.ix_(subset,subset)
            assert abs(np.linalg.det(A[s])-np.linalg.det(B[s]))<1e-10

def index(v):
    # Oriented plaquette products of single-band overlaps.
    links=[]
    for a in (0,1):
        w=(v.conj()*np.roll(v,-1,axis=a)).sum(axis=-1)
        assert np.abs(w).min()>.8
        links.append(w/abs(w))
    x,y=links
    return np.angle(x*np.roll(y,-1,axis=0)/(y*np.roll(x,-1,axis=1))).sum()/(2*np.pi)

n=32
x,y=np.mgrid[:n,:n]*2*np.pi/n
a=np.sin(x)-1j*np.sin(y)
b=1+np.cos(x)+np.cos(y)
H=np.array([[b,a],[a.conj(),-b]]).transpose(2,3,0,1)
v=np.linalg.eigh(H)[1][:,:,:,0]
neg=(-np.arange(n))%n
w=v[neg][:,neg].conj()
c=index(v)
assert abs(abs(c)-1)<1e-10 and abs(c+index(w))<1e-10
def patch(v):
    A=np.stack([np.exp(1j*(i*x+j*y))*v[:,:,u]/n
                for i,j,u in [(0,0,0),(0,0,1),(1,0,0),(0,1,1)]])
    A=A.reshape(4,-1)
    return A@A.conj().T
P,Q=patch(v),patch(w)
zero=np.zeros_like(P)
assert np.max(abs(Q-P.conj()))<1e-12
compare_minors(np.block([[P,zero],[zero,P]]),np.block([[P,zero],[zero,Q]]))
print('Stacked Chern numbers:',round(2*c),round(c+index(w)))

rng=np.random.default_rng(91)
def rand():
    return rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
A,B=rand(),rand()
A,B=A+A.conj().T,B+B.conj().T
u,v=rand()[:,0],rand()[:,0]
def join(C,w):
    cross=np.outer(u,w.conj())
    return np.block([[A,cross],[cross.conj().T,C]])
M,T=join(B,v),join(B.T,v.conj())
compare_minors(M,T)
def loop(M,i):
    return M[i,i+1]*M[i+1,i+2]*M[i+2,i]
assert abs(loop(M,0).imag)>1e-5 and abs(loop(M,3).imag)>1e-5
assert np.isclose(loop(M,0),loop(T,0))
assert np.isclose(loop(M,3),loop(T,3).conjugate())
print('A finite cut preserves every minor and reverses only one internal loop.')
