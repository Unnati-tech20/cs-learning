import sympy as sp
from sympy import Matrix, symbols, factor, Rational, simplify

p = symbols('p')
A6 = Matrix([[1,1,-1,0],[4,4,-3,1],[p,2,2,2],[9,9,p,3]])
print("P2.4 Q6: det =", factor(A6.det()))
for pv in [2,-6]:
    M = A6.subs(p,pv)
    print("p=",pv," rank=",M.rank())
    print("rref=", sp.sstr(M.rref()[0]))

k = symbols('k')
A11 = Matrix([[k-1,4*k-2,k+3],[k-1,3*k+1,2*k],[2,3*k+1,3*(k-1)]])
print("\nP2.7 Q11 det =", factor(A11.det()))
print("roots:", sp.solve(A11.det(),k))

lam = symbols('lambda')
A13 = Matrix([[3,1,-lam],[4,-2,-3],[2*lam,4,lam]])
print("\nP2.7 Q13 det =", factor(A13.det()))
print("roots:", sp.solve(A13.det(),lam))
for lv in [1,-9]:
    M = A13.subs(lam,lv)
    print("lam=",lv,"rank=",M.rank(),"rref=",sp.sstr(M.rref()[0]),"null=",[sp.sstr(v) for v in M.nullspace()])

# Q5 consistency analysis
a,b = symbols('a b')
A5 = Matrix([[1,a,1],[1,2,2],[1,5,3]])
print("\nP2.7 Q5 det =", factor(A5.det()))
# augmented rref general
K5 = Matrix([[1,a,1,3],[1,2,2,b],[1,5,3,9]])
print("rref general:", sp.sstr(K5.rref()[0]))
# a=-1, b=6
print("a=-1,b=6 rref:", sp.sstr(K5.subs({a:-1,b:6}).rref()[0]))
print("a=-1,b=5 rank:", K5.subs({a:-1,b:5})[:, :3].rank(), K5.subs({a:-1,b:5}).rank())

# Q7 condition
c = symbols('c')
K7 = Matrix([[3,4,5,a],[4,5,6,b],[5,6,7,c]])
print("\nP2.7 Q7 rref:", sp.sstr(K7.rref()[0]))
print("det A =", Matrix([[3,4,5],[4,5,6],[5,6,7]]).det())
print("a+c-2b =", sp.expand(a+c-2*b))

# Q1 detail
print("\nP2.7 Q1 rref:", sp.sstr(Matrix([[4,-2,6,8],[1,1,-3,-1],[15,-3,9,21]]).rref()[0]))
# check R3 relation
print("R3 - 2R1 - 7R2 =", Matrix([[15,-3,9,21]]) - 2*Matrix([[4,-2,6,8]]) - 7*Matrix([[1,1,-3,-1]]))

# P2.4 Q5 determinant check
A5m = Matrix([[i**2 for i in range(j,j+4)] for j in range(1,5)])
print("\nP2.4 Q5 det:", A5m.det())

# P2.4 Q3 rank via minors
A3 = Matrix([[1,2,3,0],[2,4,3,2],[3,2,1,3],[6,8,7,5]])
print("\nP2.4 Q3 det:", A3.det(), " 3x3 minor:", A3[:3,:3].det())

# P2.4 Q11 (i) det of 3x3 left block
A11i = Matrix([[8,1,3,6],[0,3,2,2],[-8,-1,-3,4]])
print("\nP2.4 Q11(i) 3x3 minor cols 1-3:", A11i[:, :3].det())

# Verify P2.9 Q13 A^4 via CH
A13m = Matrix([[2,-1,2],[-1,2,-1],[1,-1,2]])
print("\nP2.9 Q13 charpoly:", factor(A13m.charpoly().as_expr()))
print("A^4 direct:", sp.sstr(A13m**4))
print("28A^2-45A+18I:", sp.sstr(28*A13m**2 - 45*A13m + 18*sp.eye(3)))

# Verify P2.10 Q5 A^4 direct and via D
A5b = Matrix([[3,-1,1],[-1,5,-1],[1,-1,3]])
print("\nP2.10 Q5 A^4:", sp.sstr(A5b**4))
print("A^2:", sp.sstr(A5b**2))

# Verify P2.9 Q16 A^3, A^4
A16 = Matrix([[1,0,0],[1,0,1],[0,1,0]])
print("\nP2.9 Q16 A^3:", sp.sstr(A16**3), " A^4:", sp.sstr(A16**4))
print("A^3 - (A + A^2 - I):", sp.sstr(A16**3 - (A16 + A16**2 - sp.eye(3))))

# P2.9 Q15 verify A^-1 etc
A15 = Matrix([[4,6,6],[1,3,2],[-1,-4,-3]])
print("\nP2.9 Q15 charpoly:", factor(A15.charpoly().as_expr()))
print("A*A^-1:", sp.sstr(A15*A15.inv()))

# P2.9 Q14 A^2
A14 = Matrix([[1,2,0],[2,-1,0],[0,0,-1]])
print("\nP2.9 Q14 A^2:", sp.sstr(A14**2), " A^4:", sp.sstr(A14**4))

# P2.9 Q12 charpoly
A12 = Matrix([[1,2],[2,-1]])
print("\nP2.9 Q12 A^2:", sp.sstr(A12**2), " A^6:", sp.sstr(A12**6))

# P2.9 Q10 charpoly verify
A10 = Matrix([[1,3,7],[4,2,3],[1,2,1]])
print("\nP2.9 Q10 A^3-4A^2-20A-35I:", sp.sstr(A10**3-4*A10**2-20*A10-35*sp.eye(3)))

# P2.9 Q9(ii) verify CH
A9 = Matrix([[1,0,3],[2,1,-1],[1,-1,1]])
print("\nP2.9 Q9(ii) A^3-3A^2-A+9I:", sp.sstr(A9**3-3*A9**2-A9+9*sp.eye(3)))

# P2.9 Q9(iii) verify CH
A9c = Matrix([[1,1,3],[1,3,-3],[2,-4,-4]])
print("P2.9 Q9(iii) A^3-32A+56I:", sp.sstr(A9c**3-32*A9c+56*sp.eye(3)))

# P2.11 Q9 numeric
a_ = sp.exp(2*sp.pi*sp.I/3)
S = Matrix([[1,1,1],[1,a_**2,a_],[1,a_,a_**2]])
print("\nP2.11 Q9 S*conj(S) numeric:", sp.sstr(sp.simplify(sp.N(S*S.conjugate(), 6))))
print("1+a+a^2 =", sp.simplify(1+a_+a_**2))
