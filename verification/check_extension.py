"""Three terminals with a loop phase and a diagonal interaction."""
import numpy as np

def at(a,i):
    out = np.eye(1)
    for j in range(3):
        out = np.kron(out,a if i==j else np.eye(2))
    return out

raises = [at(np.array([[0.,0.],[1.,0.]]),i) for i in range(3)]
num = [a@a.T for a in raises]
K = np.array([1.,.8,1.1])
g = .72
I = np.eye(8)
links = [(0,1,.37),(1,2,.61),(2,0,.45j)]
H = .5*(num[0]@num[2]).astype(complex)
lap = np.diag(K)
for x,y,t in links:
    c = t*raises[x]@raises[y].T
    H += c+c.conj().T
    w = 2*abs(t)**2/(g+(K[x]+K[y])/2)
    e = np.eye(3)[x]-np.eye(3)[y]
    lap += w*np.outer(e,e)

def diss(a):
    b = a.conj().T@a
    return np.kron(a.conj(),a)-(np.kron(I,b)+np.kron(b.T,I))/2

for p in (np.array([.84,.64,.25]), np.array([.44]*3)):
    L = -1j*(np.kron(I,H)-np.kron(H.T,I))
    for i in range(3):
        L += g*diss(num[i])+K[i]*(p[i]*diss(raises[i])+(1-p[i])*diss(raises[i].T))
    z = np.linalg.lstsq(np.vstack([L,I.ravel()]), np.r_[np.zeros(64),1],rcond=None)[0]
    rho = z.reshape(8,8,order="F")
    assert np.linalg.norm(L@z)<1e-10 and abs(np.trace(rho)-1)<1e-10
    val,v = np.linalg.eigh(rho)
    assert val.min()>0
    root = (v*np.sqrt(val))@v.conj().T
    D = sum(np.linalg.norm(a@root-root@a)**2 for a in num)
    J = K*(p-np.array([np.trace(a@rho).real for a in num]))
    ell = np.log(p/(1-p))
    V = np.linalg.solve(lap,K*ell)
    E = ell@(K*(ell-V))
    prod = ell@J
    assert abs(J.sum())<1e-10 and 2*g*D+4*sum(J**2/K)<=prod+1e-10
    S = g+max(K)
    M = S+.5+4*1.1
    assert E<= (1/(.1*.9))**2*(.25+2*M*M/g**2)*prod+1e-8
    assert prod<=(.25+2*S/g)*E+1e-10
    print("classical energy, quantum production",E,prod)
