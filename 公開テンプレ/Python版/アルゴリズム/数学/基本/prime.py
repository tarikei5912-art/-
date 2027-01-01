def smallest_prime_factor(N:int):
    """
    A[n] nをわる最小の素数
    このリストAを返す
    """
    """
    https://github.com/tarikei5912-art/-
    """
    if N%2==0:
        A=[2,1]*((N+1)//2)+[2]
    else:
        A=[2,1]*((N+1)//2)
    A[0]=-1
    A[1]=-1
    for a in range(N+1):
        if A[a]==1:
            A[a]=a
            for b in range(a**2,N+1,2*a):
                if A[b]==1:
                    A[b]=a
    return A

