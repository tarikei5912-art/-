def BFS(N:int,Edges:list,starts):
    """
    N頂点の数
    Edges(出発点,到着点)のリスト
    """
    """
    https://github.com/tarikei5912-art/-
    """

    DMAP=[-1]*N
    E=[0]*len(Edges)
    Es=[0]*(N+1)
    for u,v in Edges:
        Es[u]+=1
    temp=0
    for n in range(N+1):
        temp+=Es[n]
        Es[n]=temp

    for u,v in Edges:
        Es[u]-=1
        E[Es[u]]=v

    D=[-1]*(N+1)
    d2=0
    for s in starts:
        if DMAP[s]==-1:
            D[d2]=s
            DMAP[s]=0
            d2+=1

    d=0
    while True:
        if D[d]==-1:
            return DMAP
        np=D[d]
        temp=DMAP[np]
        d+=1
        for to in E[Es[np]:Es[np+1]]:
            if DMAP[to]==-1:
                DMAP[to]=temp+1
                D[d2]=to
                d2+=1




    


