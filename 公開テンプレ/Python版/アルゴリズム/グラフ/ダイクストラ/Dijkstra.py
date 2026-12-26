import heapq
def Dijkstra(N:int,Edges:list,starts:list):
    """
    N頂点の数
    Edges(出発点,到着点,重さ)のリスト
    """
    """
    https://github.com/tarikei5912-art/-
    """
    INF=10**18+1

    D=[]
    DMAP=[-1]*N
    CMAP=[INF]*N
    for s in starts:
        heapq.heappush(D,(0,s))
        CMAP[s]=0

    DMAP=[-1]*N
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

    d=0
    while True:
        if len(D)==0:
            return DMAP
        temp,np=heapq.heappop(D)
        if DMAP[np]==-1:
            DMAP[np]=temp
            for c in range(Es[np],Es[np+1]):
                to,w=E[2*c],E[2*c+1]
                if DMAP[to]==-1:
                    if CMAP[to]>temp+w:
                        heapq.heappush(D,(temp+w,to))
                        CMAP[to]=temp+w



