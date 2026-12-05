def Rolling_Hash_search(S:list,T:list):
    """
    数列Sの中にTが入っている一番初めの場所を返す
    """
    """
    https://github.com/tarikei5912-art/-
    """
    p1=998244353#素数
    p2=10**9+7#素数
    p3=4649
    Pow1=pow(p3,len(T)-1,p1)
    Pow2=pow(p3,len(T)-1,p2)
    Hash1=0
    Hash2=0
    h1=0
    h2=0
    Tlen=len(T)
    for t in T:
        Hash1=(Hash1*p3+t)%p1
        Hash2=(Hash2*p3+t)%p2
    for s in range(Tlen-1):
        h1=(h1*p3+S[s])%p1
        h2=(h2*p3+S[s])%p2
    for s in range(Tlen-1,len(S)):
        temp=S[s-Tlen+1]
        h1=(h1*p3+S[s])%p1
        h2=(h2*p3+S[s])%p2
        if Hash1==h1 and Hash2==h2:
            return s-Tlen+1
        h1=(h1-Pow1*temp)%p1
        h2=(h2-Pow2*temp)%p2
    return -1

