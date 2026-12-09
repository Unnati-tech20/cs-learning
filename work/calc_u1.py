import sympy as sp
from sympy import Matrix, Rational, I, sqrt, simplify, eye, zeros, pprint

def show(title, M):
    print("\n=== " + title + " ===")
    print(sp.sstr(M))

def rref_rank(title, rows):
    A = Matrix(rows)
    print("\n=== " + title + " ===")
    print("A =", sp.sstr(A))
    print("rank =", A.rank())
    R, piv = A.rref()
    print("rref =", sp.sstr(R))
    print("pivots =", piv)

print("################ UNIT 1 ################")
rref_rank("P2.4 Q1", [[1,4,5],[2,6,8],[3,7,22]])
rref_rank("P2.4 Q2", [[1,3,4,3],[3,9,12,3],[1,3,4,1]])
rref_rank("P2.4 Q3", [[1,2,3,0],[2,4,3,2],[3,2,1,3],[6,8,7,5]])
rref_rank("P2.4 Q4", [[5,6,7,8],[6,7,8,9],[11,12,13,14],[16,17,18,19]])
rref_rank("P2.4 Q5", [[i**2 for i in range(j,j+4)] for j in range(1,5)])
# Q6 symbolic p
p = sp.symbols('p')
A6 = Matrix([[1,1,-1,0],[4,4,-3,1],[p,2,2,2],[9,9,p,3]])
print("\n=== P2.4 Q6 ===")
print("det =", sp.factor(A6.det()))
for pv in [0,1,2,3,4,5,6,7,8,9]:
    r = A6.subs(p,pv).rank()
    if r == 3:
        print("p =", pv, "rank", r)
print("rank at p=0:", A6.subs(p,0).rank(), " p=9:", A6.subs(p,9).rank())

# Q7 inverses
inv_list = [
 ("Q7(i)", [[2,1,-1],[0,2,1],[5,2,-3]]),
 ("Q7(ii)", [[8,4,3],[2,1,1],[1,2,1]]),
 ("Q7(iii)", [[-1,2,2],[2,-1,2],[2,2,-1]]),
 ("Q7(iv)", [[0,1,2],[1,2,3],[3,1,1]]),
]
for name, rows in inv_list:
    M = Matrix(rows)
    print("\n=== P2.4 " + name + " ===")
    print("det =", M.det())
    print("inv =", sp.sstr(M.inv()))

# Q11 normal form ranks
for name, rows in [
 ("Q11(i)", [[8,1,3,6],[0,3,2,2],[-8,-1,-3,4]]),
 ("Q11(ii)", [[2,1,-3,-6],[3,-3,1,2],[1,1,1,2]]),
 ("Q11(iii)", [[1,2,3,2],[2,3,5,1],[1,3,4,5]]),
 ("Q11(iv)", [[1,2,-1,4],[2,4,3,4],[1,2,3,4],[-1,-2,6,-7]]),
]:
    rref_rank("P2.4 " + name, rows)

# P2.3 Q5
A = Matrix([[3,2,2],[1,3,1],[5,3,4]])
C = Matrix([[3,4,2],[1,6,1],[5,6,4]])
print("\n=== P2.3 Q5 ===")
print("A =", sp.sstr(A), " detA =", A.det())
print("adjA =", sp.sstr(A.adjugate()))
print("Ainv =", sp.sstr(A.inv()))
print("B = Ainv*C =", sp.sstr(A.inv()*C))

print("\n################ COMPLEX MATRICES ################")
# P2.11 Q8
A8 = Matrix([[2*I, 2+I, 1-I],[-2+I, -I, 3*I],[-1-I, 3*I, 0]])
print("\n=== P2.11 Q8 ===")
print("A =", sp.sstr(A8))
print("A^theta =", sp.sstr(A8.H))
P8 = (A8 + A8.conjugate())/2
Q8 = (A8 - A8.conjugate())/(2*I)
print("P=(A+conjA)/2 =", sp.sstr(sp.simplify(P8)))
print("Q=(A-conjA)/(2i) =", sp.sstr(sp.simplify(Q8)))
print("P skew?", sp.simplify(P8 + P8.T) == zeros(3))
print("Q sym?", sp.simplify(Q8 - Q8.T) == zeros(3))
print("check P+iQ == A:", sp.simplify(P8 + I*Q8 - A8) == zeros(3))

# P2.11 Q9
a = sp.exp(2*sp.pi*I/3)
S = Matrix([[1,1,1],[1,a**2,a],[1,a,a**2]])
print("\n=== P2.11 Q9 ===")
print("S*conj(S) =", sp.sstr(sp.simplify(S*S.conjugate())))
print("Sinv =", sp.sstr(sp.simplify(S.inv())))
print("(1/3)conjS =", sp.sstr(sp.simplify(S.conjugate()/3)))

# P2.11 Q7(i)
U = Matrix([[1,1+I],[1-I,-1]])/sqrt(3)
print("\n=== P2.11 Q7(i) ===")
print("U U^theta =", sp.sstr(sp.simplify(U*U.H)))

# P2.11 Q5 Hermitian check
A5 = Matrix([[3,7-4*I,-2+5*I],[7+4*I,-2,3+I],[-2-5*I,3-I,4]])
print("\n=== P2.11 Q5 ===")
print("A - A^theta =", sp.sstr(A5 - A5.H))
A6m = Matrix([[-1,2+I,5-3*I],[2-I,7,5*I],[5+3*I,-5*I,2]])
print("\n=== P2.11 Q6 ===")
print("A - A^theta =", sp.sstr(A6m - A6m.H))
print("iA + (iA)^theta =", sp.sstr(sp.simplify(I*A6m + (I*A6m).H)))

# P2.11 Q4
al,be,ga,de = sp.symbols('alpha beta gamma delta', real=True)
U4 = Matrix([[al+I*ga, -be+I*de],[be+I*de, al-I*ga]])
print("\n=== P2.11 Q4 ===")
print("U U^theta =", sp.sstr(sp.simplify(U4*U4.H)))

print("\n################ SYSTEMS ################")
def sys(title, aug):
    M = Matrix(aug)
    A = M[:, :-1]; K = M
    print("\n=== " + title + " ===")
    print("aug =", sp.sstr(M))
    print("rank A =", A.rank(), " rank K =", K.rank(), " n =", A.cols)
    print("rref =", sp.sstr(K.rref()[0]))
    try:
        print("linsolve =", sp.sstr(sp.linsolve((A, M[:, -1]))))
    except Exception as e:
        print("linsolve err", e)

sys("P2.7 Q1", [[4,-2,6,8],[1,1,-3,-1],[15,-3,9,21]])
k = sp.symbols('k')
for kv in [1,2,3]:
    sys(f"P2.7 Q2 k={kv}", [[1,1,1,1],[2,1,4,kv],[4,1,10,kv**2]])
sys("P2.7 Q4(i)", [[2,-3,7,5],[3,1,-3,13],[2,19,-47,32]])
sys("P2.7 Q4(ii)", [[1,2,1,3],[2,3,2,5],[3,-5,5,2],[3,9,-1,4]])
sys("P2.7 Q4(iii)", [[2,6,0,-11],[6,20,-6,-3],[0,6,-18,-1]])
sys("P2.7 Q4(iv)", [[3,3,2,1],[1,2,0,4],[0,10,3,-2],[2,-3,-1,5]])
a_,b_ = sp.symbols('a b')
sys("P2.7 Q5 symbolic", [[1,a_,1,3],[1,2,2,b_],[1,5,3,9]])
sys("P2.7 Q6 lam=-5", [[3,-1,4,3],[1,2,-3,-2],[6,5,-5,-3]])
sys("P2.7 Q7", [[3,4,5,a_],[4,5,6,b_],[5,6,7,sp.symbols('c')]])
for kv in [0,1,2,3]:
    sys(f"P2.7 Q11 k={kv}", [[kv-1,4*kv-2,kv+3,0],[kv-1,3*kv+1,2*kv,0],[2,3*kv+1,3*(kv-1),0]])
for lv in [1,-3]:
    sys(f"P2.7 Q12 lam={lv}", [[2-lv,-2,1,0],[2,-3-lv,2,0],[-1,2,-lv,0]])
for lv in [0,1,2]:
    sys(f"P2.7 Q13 lam={lv}", [[3,1,-lv,0],[4,-2,-3,0],[2*lv,4,lv,0]])
sys("P2.7 Q14(i)", [[1,1,-2,3,0],[1,-2,1,-1,0],[4,1,-5,8,0],[5,-7,2,-1,0]])

print("\n################ LINEAR DEPENDENCE ################")
for name, rows in [
 ("P2.8 Q9(i)", [[2,1,1],[2,0,-1],[4,2,1]]),
 ("P2.8 Q9(ii)", [[1,1,1,3],[1,2,3,4],[2,3,4,9]]),
 ("P2.8 Q9(iii)", [[1,2,4],[2,-1,3],[0,1,2],[-3,7,2]]),
]:
    A = Matrix(rows).T
    print("\n=== " + name + " ===")
    print("vectors as columns; rank =", A.rank())
    print("rref =", sp.sstr(A.rref()[0]))
    print("nullspace =", [sp.sstr(v) for v in A.nullspace()])
