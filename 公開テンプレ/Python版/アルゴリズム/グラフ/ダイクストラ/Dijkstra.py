import heapq
def Dijkstra(N:int,Edges:list,starts:list):
    """
    N頂点の数
    Edges(出発点,到着点,重さ)のリスト
    """
    MAP=[]
    for n in range(N):
        MAP.append([])
    for u,v,w in Edges:
        MAP[u].append((v,w))

    D=[]
    DMAP=[-1]*N
    CMAP=[float("inf")]*N
    for s in starts:
        heapq.heappush(D,(0,s))
        CMAP[s]=0
    

    d=0
    while True:
        if len(D)==0:
            return DMAP
        temp,np=heapq.heappop(D)
        if DMAP[np]==-1:
            DMAP[np]=temp
            for to,w in MAP[np]:
                if DMAP[to]==-1:
                    if CMAP[to]>temp+w:
                        heapq.heappush(D,(temp+w,to))
                        CMAP[to]=temp+w
