def Dinic(N:int,Edges:list,resource:list,sink:list):
    """
    https://github.com/tarikei5912-art/-
    """
    INF=10**18+1

    """
    マップの構築
    """
    E=[0]*((len(Edges)*2+len(resource)+len(sink))*3)
    Es=[0]*(N+2)
    for u,v,_ in Edges:
        if u==v:
            continue
        Es[u]+=1
        Es[v]+=1
    Es[-2]=len(resource)
    Es[-1]=0
    for s in sink:
        Es[s]+=1
    temp=0
    for n in range(N+2):
        temp+=Es[n]
        Es[n]=temp

    for e in range(len(Edges)):
        u,v,w=Edges[e]
        if u==v:
            continue
        Es[u]-=1
        Es[v]-=1
        E[3*Es[u]  ]=v
        E[3*Es[u]+1]=w
        E[3*Es[u]+2]=Es[v]
        E[3*Es[v]  ]=u
        E[3*Es[v]+1]=0
        E[3*Es[v]+2]=Es[u]
        
    for res in resource:
        Es[N]-=1
        E[3*Es[N]  ]=res
        E[3*Es[N]+1]=INF
        E[3*Es[N]+2]=-1
        
    for s in sink:
        Es[s]-=1
        E[3*Es[s]  ]=N+1
        E[3*Es[s]+1]=INF
        E[3*Es[s]+2]=-1


    """
    ここから計算
    """

    
    ANS=0
    while True:
        que=[]
        index=0
        Dist=[(N+3)]*(N+2)
        Dist[N+1]=0
        for s in sink:
            Dist[s]=1
            que.append(s)
        while True:
            if index==len(que):
                break
            cp=que[index]
            index+=1
            for i in range(Es[cp],Es[cp+1]):
                np=E[3*i]
                w=E[3*i+1]
                r=E[3*i+2]
                if Dist[np]==N+3 and E[3*r+1]>0:
                    Dist[np]=Dist[cp]+1
                    que.append(np)

        p=N+3
        for res in resource:
            p=min(p,Dist[res])
        Dist[N]=p+1
        if Dist[N]==N+4:
            return ANS

        DFS=[N]
        D=Es.copy()
        while True:
            if D[DFS[-1]]==Es[DFS[-1]+1]:
                DFS.pop()
                if len(DFS)==0:
                    break
                else:
                    D[DFS[-1]]+=1
            elif Dist[DFS[-1]]==Dist[E[3*D[DFS[-1]]]]+1 and E[3*D[DFS[-1]]+1]>0:
                
                if Dist[DFS[-1]]==1:#ゴールに辿り着いたなら

                    wMIN=INF
                    for n in range(len(DFS)):
                        if E[3*D[DFS[n]]+1]<wMIN:
                            wMIN=E[3*D[DFS[n]]+1]

                    ANS+=wMIN
                    for n in range(1,len(DFS)):
                        E[3*D[DFS[n]]+1]-=wMIN
                        E[3*E[3*D[DFS[n]]+2]+1]+=wMIN
                    DFS=[N]

                    
                else:
                    DFS.append(E[3*D[DFS[-1]]])
            else:
                D[DFS[-1]]+=1

                
            

    

