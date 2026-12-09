import sympy as sp
from sympy import Matrix, Rational, sqrt, I, simplify, eye, zeros, symbols, factor, diag

def out(title, M):
    print("\n=== " + title + " ===")
    print(sp.sstr(M))

def eigen(title, rows):
    A = Matrix(rows)
    print("\n=== " + title + " ===")
    print("A =", sp.sstr(A))
    cp = A.charpoly()
    print("charpoly =", sp.sstr(cp.as_expr()))
    print("factor =", sp.factor(cp.as_expr()))
    ev = A.eigenvals()
    print("eigenvals =", ev)
    for val, mult, vecs in A.eigenvects():
        print("lambda =", val, " mult =", mult, " vecs =", [sp.sstr(v) for v in vecs])
    if A.is_diagonalizable():
        P, D = A.diagonalize()
        print("P =", sp.sstr(P))
        print("D =", sp.sstr(D))
        print("Pinv =", sp.sstr(P.inv()))
    else:
        print("NOT diagonalizable")
    return A

print("################ UNIT 2 ################")

# P2.8 Q1
print("\n=== P2.8 Q1 ===")
# x = A1 y, y = A2 z
A1 = Matrix([[3,2],[-1,4]])
A2 = Matrix([[1,2],[3,0]])
print("A1 =", sp.sstr(A1), " A2 =", sp.sstr(A2))
print("composite =", sp.sstr(A1*A2))

# Q2
al = symbols('alpha')
Aq2 = Matrix([[sp.cos(al), -sp.sin(al)],[sp.sin(al), sp.cos(al)]])
print("\n=== P2.8 Q2 ===")
print("A =", sp.sstr(Aq2))
print("A^T A =", sp.sstr(simplify(Aq2.T*Aq2)))

# Q3
Aq3 = Matrix([[2,1,0],[0,1,-2],[-1,2,1]])
Bq3 = Matrix([[1,1,1],[1,2,3],[1,3,5]])
print("\n=== P2.8 Q3 ===")
print("BA =", sp.sstr(Bq3*Aq3))

# Q4 inverse transformation
Aq4 = Matrix([[1,2,5],[2,4,11],[0,-1,2]])
print("\n=== P2.8 Q4 ===")
print("det =", Aq4.det())
print("inv =", sp.sstr(Aq4.inv()))

# Q5 orthogonal
for name, rows in [("Q5(i)", [[Rational(1,3),Rational(2,3),Rational(2,3)],[Rational(2,3),Rational(1,3),Rational(-2,3)],[Rational(2,3),Rational(-2,3),Rational(1,3)]]),
                   ("Q5(ii)", [[sp.cos(al),0,sp.sin(al)],[0,1,0],[sp.sin(al),0,-sp.cos(al)]])]:
    M = Matrix(rows)
    print("\n=== P2.8 " + name + " ===")
    print("M M^T =", sp.sstr(simplify(M*M.T)))
    print("det =", sp.sstr(simplify(M.det())))

# Q6 orthogonal
a,b,c = symbols('a b c', real=True)
Aq6 = Matrix([[0,2*b,c],[a,b,-c],[a,-b,c]])
print("\n=== P2.8 Q6 ===")
G = sp.expand(Aq6*Aq6.T)
print("A A^T =", sp.sstr(G))
sol = sp.solve([G[0,0]-1,G[1,1]-1,G[2,2]-1,G[0,1],G[0,2],G[1,2]],[a,b,c], dict=True)
print("solutions =", sol)

# Q7
l,m,n = symbols('l m n')
Aq7 = Matrix([[l,m,n,0],[0,0,0,-1],[n,l,-m,0],[-m,n,-l,0]])
print("\n=== P2.8 Q7 ===")
G7 = sp.expand(Aq7*Aq7.T)
print("A A^T =", sp.sstr(G7.subs({l:Rational(2,7),m:Rational(3,7),n:Rational(6,7)})))

# P2.9 Q1
eigen("P2.9 Q1", [[3,1,4],[0,2,6],[0,0,5]])
# Q2
eigen("P2.9 Q2(a)", [[4,3],[2,9]])
eigen("P2.9 Q2(b)", [[1,4],[3,2]])
# Q3
eigen("P2.9 Q3(a)", [[8,-6,2],[-6,7,-4],[2,-4,3]])
eigen("P2.9 Q3(b)", [[2,0,1],[0,2,0],[1,0,2]])
eigen("P2.9 Q3(c)", [[-2,2,-3],[2,1,-6],[-1,-2,0]])
eigen("P2.9 Q3(d)", [[6,-2,2],[-2,3,-1],[2,-1,3]])
eigen("P2.9 Q3(e)", [[2,1,-1],[1,1,-2],[-1,-2,1]])

# Q5
A5 = Matrix([[2,3,4],[0,4,2],[0,0,3]])
print("\n=== P2.9 Q5 ===")
print("eig A =", A5.eigenvals())
print("adj A =", sp.sstr(A5.adjugate()))
print("eig adj =", A5.adjugate().eigenvals())
M5 = A5*A5 - 2*A5 + eye(3)
print("A^2-2A+I =", sp.sstr(M5))
print("eig =", M5.eigenvals())

# Q6
A6 = Matrix([[2,2,1],[1,3,1],[1,2,2]])
print("\n=== P2.9 Q6 ===")
print("charpoly =", factor(A6.charpoly().as_expr()))
print("eig =", A6.eigenvals())
print("eig inv =", A6.inv().eigenvals())

# Q9 CH inverses
for name, rows in [
 ("Q9(i)", [[5,3],[3,2]]),
 ("Q9(ii)", [[1,0,3],[2,1,-1],[1,-1,1]]),
 ("Q9(iii)", [[1,1,3],[1,3,-3],[2,-4,-4]]),
 ("Q9(iv)", [[1,1,2],[0,-2,0],[0,0,3]]),
]:
    A = Matrix(rows)
    print("\n=== P2.9 " + name + " ===")
    print("charpoly =", factor(A.charpoly().as_expr()))
    print("det =", A.det())
    print("inv =", sp.sstr(A.inv()))

# Q10
A10 = Matrix([[1,3,7],[4,2,3],[1,2,1]])
print("\n=== P2.9 Q10 ===")
print("charpoly =", factor(A10.charpoly().as_expr()))
print("det =", A10.det())
print("inv =", sp.sstr(A10.inv()))

# Q11
for name, rows in [
 ("Q11(i)", [[2,-1,1],[-1,2,-1],[1,-1,2]]),
 ("Q11(ii)", [[7,2,-2],[-6,-1,2],[6,2,-1]]),
 ("Q11(iii)", [[3,2,4],[4,3,2],[2,4,3]]),
]:
    A = Matrix(rows)
    print("\n=== P2.9 " + name + " ===")
    print("charpoly =", factor(A.charpoly().as_expr()))
    print("det =", A.det())
    print("inv =", sp.sstr(A.inv()))

# Q12 A^6
A12 = Matrix([[1,2],[2,-1]])
print("\n=== P2.9 Q12 ===")
print("charpoly =", factor(A12.charpoly().as_expr()))
print("A^2 =", sp.sstr(A12**2), " A^6 =", sp.sstr(A12**6))

# Q13 A^4
A13 = Matrix([[2,-1,2],[-1,2,-1],[1,-1,2]])
print("\n=== P2.9 Q13 ===")
print("charpoly =", factor(A13.charpoly().as_expr()))
print("A^4 =", sp.sstr(A13**4))

# Q14 A^-2
A14 = Matrix([[1,2,0],[2,-1,0],[0,0,-1]])
print("\n=== P2.9 Q14 ===")
print("charpoly =", factor(A14.charpoly().as_expr()))
print("A^-1 =", sp.sstr(A14.inv()))
print("A^-2 =", sp.sstr(A14.inv()**2))

# Q15
A15 = Matrix([[4,6,6],[1,3,2],[-1,-4,-3]])
print("\n=== P2.9 Q15 ===")
print("charpoly =", factor(A15.charpoly().as_expr()))
print("A^-1 =", sp.sstr(A15.inv()))
print("A^-2 =", sp.sstr(A15.inv()**2))
print("A^-3 =", sp.sstr(A15.inv()**3))

# Q16
A16 = Matrix([[1,0,0],[1,0,1],[0,1,0]])
print("\n=== P2.9 Q16 ===")
print("charpoly =", factor(A16.charpoly().as_expr()))
print("A^2 =", sp.sstr(A16**2))
print("A^50 =", sp.sstr(A16**50))

# P2.10 Q1
A1 = Matrix([[-Rational(1,2), -sqrt(3)/2, 0],[-sqrt(3)/2, Rational(1,2), 0],[0,0,0]])
P1 = Matrix([[Rational(1,2), sqrt(3)/2, 0],[-sqrt(3)/2, Rational(1,2), 0],[0,0,1]])
print("\n=== P2.10 Q1 ===")
print("Pinv AP =", sp.sstr(simplify(P1.inv()*A1*P1)))

# Q3
eigen("P2.10 Q3", [[-19,7],[-42,16]])

# Q4
A4 = Matrix([[5,3],[1,3]])
print("\n=== P2.10 Q4 ===")
print("charpoly =", factor(A4.charpoly().as_expr()))
P4, D4 = A4.diagonalize()
print("P =", sp.sstr(P4), " D =", sp.sstr(D4), " Pinv =", sp.sstr(P4.inv()))
print("A^4 =", sp.sstr(A4**4))
n = symbols('n')
print("A^n =", sp.sstr(sp.simplify(P4*sp.diag(6**n,2**n)*P4.inv())))

# Q5
A5b = Matrix([[3,-1,1],[-1,5,-1],[1,-1,3]])
print("\n=== P2.10 Q5 ===")
print("charpoly =", factor(A5b.charpoly().as_expr()))
print("eig =", A5b.eigenvals())
P5, D5 = A5b.diagonalize()
print("P =", sp.sstr(P5), " D =", sp.sstr(D5), " Pinv =", sp.sstr(P5.inv()))
print("A^4 =", sp.sstr(A5b**4))

# P2.3 Q7
S = Matrix([[0,1,1],[1,0,1],[1,1,0]])
A7 = Rational(1,2)*Matrix([[4,-1,1],[-2,3,-1],[2,1,5]])
print("\n=== P2.3 Q7 ===")
print("S =", sp.sstr(S), " detS =", S.det(), " Sinv =", sp.sstr(S.inv()))
print("S A Sinv =", sp.sstr(sp.simplify(S*A7*S.inv())))
print("A =", sp.sstr(A7))
