import heapq
def dial(N:int,Edges:list,start:list):
    """
    https://github.com/tarikei5912-art/-
    """
    """
    Nは頂点の数
    Edgeは(始点,終点,重さ)
    始点,終点は0indexed
    """
    MAXW=0

    E=[0]*(len(Edges)*2)
    Es=[0]*(N+1)
    for u,v,_ in Edges:
        Es[u]+=1
    temp=0
    for n in range(N+1):
        temp+=Es[n]
        Es[n]=temp

    for u,v,w in Edges:
        Es[u]-=1
        E[2*Es[u]]=v
        E[2*Es[u]+1]=w
        MAXW=max(MAXW,w+1)


    inf=10**18+1
    DMAP=[-1]*N
    CMAP=[inf]*N
    D=[]
    for _ in range(MAXW+1):
        D.append([])
    count=0#残り処理していない移動
    for s in start:
        if CMAP[s]!=0:
            D[0].append(s)
            CMAP[s]=0
            count+=1
    HEAP=[0]
    nt=0
    while True:
        if len(HEAP)==0:
            break
        d0=heapq.heappop(HEAP)%(MAXW+1)
        d1=0
        while True:
            np=D[d0][d1]
            if DMAP[np]==-1:
                DMAP[np]=CMAP[np]
                temp=CMAP[np]
                for c in range(Es[np],Es[np+1]):
                    t,w=E[2*c],E[2*c+1]
                    if CMAP[t]>temp+w:
                        if len(D[(d0+w)%(MAXW+1)])==0:
                            heapq.heappush(HEAP,temp+w)
                        D[(d0+w)%(MAXW+1)].append(t)
                        CMAP[t]=temp+w
            d1+=1
            if d1==len(D[d0]):
                nt+=1
                D[d0]=[]
                break
        d0=(d0+1)%(MAXW+1)
    return DMAP

    
