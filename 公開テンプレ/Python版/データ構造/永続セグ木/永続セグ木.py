import bisect
class PersistentSegmentTree:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("A","P","P2","N","n","initial","S","S2","count","B")
    """
    Aは値の保持
    Pは左の木と右の木がどこにあるかという情報を見る
    Sはどのタイミングのクエリでどこから参照を始められるか
    countは今までいくつ処理をしたか
    B[n]はセグ木のnは最後にどこに遷移するかを返す
    """
    def __init__(self,N:int,A:int=None,initial=0):
        if A is None:
            A=[]
        self.count=0
        self.N=N
        self.n=1<<N
        self.A=[initial]*self.n+A+[initial]*(self.n-len(A))
        self.initial=initial
        self.P=[-1]
        self.P2=[-1]
        self.S=[0]
        self.S2=[1]
        self.B=list(range(2*self.n))
        #Sの要素は(p回目の処理で変更したやつ,どこスタートか)
        for n in range(self.n-1,0,-1):
            self.A[n]=self.function(self.A[2*n],self.A[2*n+1])
        for n in range(1,self.n):
            self.P.append(2*n)
            self.P2.append(2*n+1)
        for n in range(self.n):
            self.P.append(-1)
            self.P2.append(-1)

    def function(self,a,b):
        return a+b

    def update(self,n:int,x):
        self.count+=1
        np=len(self.P)
        self.S.append(self.count)
        self.S2.append(len(self.A))

        self.UPDATE(1,np,n,x,0,self.n-1)

    def UPDATE(self,np2,np,n,x,L,R):
        """
        この関数は普通外部から呼び出さない
        """
        self.B[np2]=np
        M=(L+R+1)//2
        if L==R:
            self.A.append(x)
            self.P.append(-1)
            self.P2.append(-1)
        elif M<=n:#右の子なら
            self.P.append(self.B[2*np2])
            self.P2.append(np+1)
            self.A.append(self.initial)
            self.UPDATE(2*np2+1,np+1,n,x,M,R)
            l,r=self.P[np],self.P2[np]
            self.A[np]=self.function(self.A[l],self.A[r])
        else:
            self.P.append(np+1)
            self.P2.append(self.B[2*np2+1])
            self.A.append(self.initial)
            self.UPDATE(2*np2,np+1,n,x,L,M-1)
            l,r=self.P[np],self.P2[np]
            self.A[np]=self.function(self.A[l],self.A[r])

    def query(self,l:int,r:int,q):
        temp=bisect.bisect_right(self.S,q)-1
        np=self.S2[temp]
        return self.QUERY(np,0,self.n-1,l,r)
    
    def QUERY(self,np,L,R,l,r):
        M=(L+R+1)//2
        lp,rp=self.P[np],self.P2[np]
        if L==l and R==r:
            return self.A[np]
        if M<=l:#完全に右側なら
            return self.QUERY(rp,M,R,l,r)
        if r<M:#完全に左側なら
            return self.QUERY(lp,L,M-1,l,r)
        return self.function(self.QUERY(lp,L,M-1,l,M-1),self.QUERY(rp,M,R,M,r))
            




