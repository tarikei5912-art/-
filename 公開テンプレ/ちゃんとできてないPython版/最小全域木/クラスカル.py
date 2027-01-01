class Union_Find:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("N","A","C")
    def __init__(self,N:int):
        """
        引数
        N 頂点の数
        機能
        find(v) 頂点vから辿れる一番上の頂点番号を返す
        union(v,u) 頂点vと頂点uを結合する 返り値は新たに結合したならTrue 元々結合していたならFalse
        count(v) 頂点vと連結している頂点の数
        """
        self.A=list(range(N))
        self.N=N
        self.C=[1]*N

    def find(self,v:int):
        """
        find(v) 頂点vから辿れる一番上の頂点番号を返す
        """
        A=self.A
        np=v
        while A[np]!=np:
            to=A[np]
            A[np]=A[to]
            np=A[np]
        return np

    def union(self,v:int,u:int):
        """
        union(v,u) 頂点vと頂点uを結合する
        返り値
        新たに結合したならTrue
        元々結合していたならFalse
        """
        v=self.find(v)
        u=self.find(u)
        A=self.A
        C=self.C
        if v==u:
            return False
        else:
            if C[v]>C[u]:
                pass
            else:
                v,u=u,v
            A[u]=v
            C[v]+=C[u]
            C[u]=0
            return True

    def count(self,v:int):
        """
        count(v) 頂点vと連結している頂点の数
        """
        v=self.find(v)
        return self.C[v]

"""
https://github.com/tarikei5912-art/-
"""
def Kruskal(N,Edges):
    """
    最小全域木を求める
    Edgesには(出発地点,到着地点,重み)を入れておく
    最小全域木を構築できる場合は辺の重みの総和
    できない場合は-1を返す

    注：このテンプレはちゃんと作ってないからだいぶと非効率な実装をしている
    """
    G=Union_Find(N)
    temp=[]
    for u,v,w in Edges:
        temp.append((w,u,v))
    temp.sort()
    ANS=0
    for w,u,v in temp:
        if G.union(u,v):
            ANS+=w
    if G.count(0)==N:
        return ANS
    else:
        return -1