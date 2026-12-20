def BFS(N:int,Edges:list,starts):
    """
    N頂点の数
    Edges(出発点,到着点)のリスト
    """
    """
    https://github.com/tarikei5912-art/-
    """

    MAP=[]
    for n in range(N):
        MAP.append([])
    for u,v in Edges:
        MAP[u].append(v)
    D=[]
    DMAP=[-1]*N
    for s in starts:
        D.append(s)
        DMAP[s]=0

    d=0
    while True:
        if d==len(D):
            return DMAP
        np=D[d]
        temp=DMAP[np]
        d+=1
        for to in MAP[np]:
            if DMAP[to]==-1:
                DMAP[to]=temp+1
                D.append(to)




    


