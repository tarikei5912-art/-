class LazySegTree:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("N","n","A","Lazy","count","initial")
    def __init__(self,N:int,A:list=None,initial=0):
        """
        セグ木の大きさな1<<N
        初期配列はAで単位元はinitial
        """
        if A is None:
            A=[]
        self.N=N
        self.n=1<<N
        self.A=[initial]*self.n+A+[initial]*(self.n-len(A))
        self.Lazy=[None]*(2*self.n)
        self.count=[0]
        self.initial=initial
        for n in range(N+1):
            for _ in range(1<<(n)):
                self.count.append(1<<(N-n))

        for n in range(self.n-1,0,-1):
            self.A[n]=self.function(self.A[2*n],self.A[2*n+1])

    def query_function(self,np):
        """
        使用の際再定義する
        np番目のノードが持つ情報を返す
        self.count[n]はnが持っている区間の大きさ
        """
        #一旦区間合計用に作っている
        if self.Lazy[np] is None:
            return self.A[np]
        return self.A[np]+self.Lazy[np]*self.count[np]        

    def query_function2(self,np):
        """
        Lazyの情報の伝播やAの更新を担当
        Lazy[np]にはA[np]にまだ伝播していない分の値を返す
        """
        #一旦区間合計ように作っている
        self.A[np]=self.query_function(np)
        if np>=self.n:#一番下の子なら
            self.Lazy[np]=None
        else:
            if self.Lazy[np] is None:
                pass
            else:
                self.update_function(2*np,self.Lazy[np])
                self.update_function(2*np+1,self.Lazy[np])
                self.Lazy[np]=None

    def update_function(self,np,x):
        """
        使用時に再定義する

        """
        #一旦区間加算を作っている
        if self.Lazy[np] is None:
            self.Lazy[np]=x
        else:
            self.Lazy[np]+=x

    def function(self,a,b):
        return a+b

    def query(self,L:int,R:int):
        """
        区間クエリの結果を返す
        """
        return self.QUERY(0,self.n-1,L,R,1)

    def QUERY(self,L,R,l,r,np):
        """
        この関数は普通外部から実行しない
        """
        M=(L+R)//2
        if l==L and r==R:
            #両側の一致
            return self.query_function(np)
        elif l==L:
            self.query_function2(np)
            #左側の一致
            if M<r:#右にも跨っているなら
                return self.function(self.query_function(2*np),self.QUERY(M+1,R,M+1,r,2*np+1))
            else:
                return self.QUERY(L,M,l,r,2*np)
        elif r==R:
            self.query_function2(np)
            #右側の一致
            if l<=M:#左にも跨っているなら
                return self.function(self.QUERY(L,M,l,M,2*np),self.query_function(2*np+1))
            else:
                return self.QUERY(M+1,R,l,r,2*np+1)
        else:
            self.query_function2(np)
            if M<l:#完全に右の子なら
                return self.QUERY(M+1,R,l,r,2*np+1)
            elif r<=M:#完全に左の子なら
                return self.QUERY(L,M,l,r,2*np)
            else:#両方にまたがるなら
                return self.function(self.QUERY(L,M,l,M,2*np),self.QUERY(M+1,R,M+1,r,2*np+1))

    def update(self,L:int,R:int,x):
        self.UPDATE(0,self.n-1,L,R,1,x)

    def UPDATE(self,L,R,l,r,np,x):
        M=(L+R)//2
        if L==l and R==r:
            self.update_function(np,x)
            return None
        self.query_function2(np)
        if L==l:
            if M<r:#右にも跨っているなら
                self.update_function(2*np,x)
                self.RUPDATE(M+1,R,r,2*np+1,x)
            else:
                self.RUPDATE(L,M,r,2*np,x)
        elif R==r:
            if l<=M:#左にも跨っているなら
                self.update_function(2*np+1,x)
                self.LUPDATE(L,M,l,2*np,x)
            else:
                self.LUPDATE(M+1,R,l,2*np+1,x)
        else:
            if r<=M:#完全に左の子なら
                self.UPDATE(L,M,l,r,2*np,x)
            elif M<l:#完全に右の子なら
                self.UPDATE(M+1,R,l,r,2*np+1,x)
            else:
                self.LUPDATE(L,M,l,2*np,x)
                self.RUPDATE(M+1,R,r,2*np+1,x)
        self.A[np]=self.function(self.query_function(2*np),self.query_function(2*np+1))

    def RUPDATE(self,L,R,r,np,x):
        """
        左が揃っている時に実行される
        """
        M=(L+R)//2
        if R==r:
            self.update_function(np,x)
            return None
        self.query_function2(np)
        if M<r:#右にも跨っているなら
            self.update_function(2*np,x)
            self.RUPDATE(M+1,R,r,2*np+1,x)
        else:
            self.RUPDATE(L,M,r,2*np,x)

        self.A[np]=self.function(self.query_function(2*np),self.query_function(2*np+1))

    def LUPDATE(self,L,R,l,np,x):
        """
        右側が揃っている時に実行される
        """
        M=(L+R)//2
        if L==l:
            self.update_function(np,x)
            return None
        self.query_function2(np)
        if l<=M:#左にも跨っているなら
            self.update_function(2*np+1,x)
            self.LUPDATE(L,M,l,2*np,x)
        else:
            self.LUPDATE(M+1,R,l,2*np+1,x)
        self.A[np]=self.function(self.query_function(2*np),self.query_function(2*np+1))

    def one_update(self,n,x):
        """
        一つ値を更新する
        """
        self.ONE_UPDATE(0,self.n-1,n,1,x)

    def ONE_UPDATE(self,L,R,n,np,x):
        if np>=self.n:
            self.update_function(np,x)
        else:
            M=(L+R)//2
            self.query_function2(np)
            #左にあるなら
            if n<=M:
                self.ONE_UPDATE(L,M,n,2*np,x)
            else:
                self.ONE_UPDATE(M+1,R,n,2*np+1,x)
            self.A[np]=self.function(self.query_function(2*np),self.query_function(2*np+1))



