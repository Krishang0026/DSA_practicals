def Identity(l):
    out=[]
    for i in range(l):
        a=[0]*i+[1]+[0]*(l-1-i)
        out.append(a)
    return out
def Const(A,j,ide):
    c=A[j][j]
    A[j]=[x/c for x in A[j]]
    ide[j] = [x / c for x in ide[j]]
    return A,ide
def Swap(A,j,l,ide):
    if j==l-1:
        raise ValueError("Matrix is not invertible")
        return None
    aa=True
    for i in range(j+1,l):
        if A[i][j]!=0:
            aa=False
            break
    if aa:
        raise ValueError("Matrix is not invertible")
        return None
    A[j],A[i]=A[i],A[j]
    ide[j],ide[i]=ide[i],ide[j]
    return A,ide
def Alg(A,j,l,ide):
    for i in range(l):
        
        if i==j:
            continue
        c=A[i][j]
        A[i]=[A[i][k]-c*A[j][k] for k in range(l)]
        ide[i] = [ide[i][k] - c * ide[j][k] for k in range(l)]
    return A, ide
def error_handle(A):
    if not isinstance(A,list):
        raise TypeError("A is not a valid matrix")
    l = len(A)
    if l==0:
        raise ValueError("Matrix can't be empty")
    for i in A:
        if not isinstance(i,list):
            raise TypeError("Entries of A are invalid")
        k=len(i)
        if k!=l:
            raise ValueError("Matrix must be a valid (each row must have equal entries) and square matrix")
        for j in i:
            if not (isinstance(j, int) or isinstance(j, float)):
                raise TypeError("Matrix element not valid numbers")

def matrix_inverse(A):
    error_handle(A)
    l=len(A)
    ide=Identity(l)
    for i in range(l):
        c=A[i][i]
        if c==0:
            A,ide=Swap(A,i,l,ide)
            c=A[i][i]
        if c!=0 and c!=1:
            A,ide=Const(A,i,ide)
        A,ide=Alg(A,i,l,ide)
    return ide