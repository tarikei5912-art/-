import random
def Rolling_Hash_search(S:list,T:list):
    """
    数列Sの中にTが入っている一番初めの場所を返す
    """
    """
    https://github.com/tarikei5912-art/-
    """
    if len(S)<len(T) or len(T)==0:
        return -1
    p3=random.randint(10**6,2*10**6)
    Pow1=pow(p3,len(T),998244353)
    Hash1=0
    h1=0
    Tlen=len(T)
    for t in T:
        Hash1=(Hash1*p3+t)%998244353
    for s in range(Tlen):
        h1=(h1*p3+S[s])%998244353
    if Hash1==h1:
        for n in range(len(T)):
            if S[s-Tlen+1+n]!=T[n]:
                break
        else:
            return 0
    for s in range(Tlen,len(S)):
        temp=S[s-Tlen]%998244353
        h1=(h1*p3+S[s]-Pow1*temp)%998244353
        if Hash1==h1:
            for n in range(len(T)):
                if S[s-Tlen+1+n]!=T[n]:
                    break
            else:
                return s-Tlen+1
        
    return -1

