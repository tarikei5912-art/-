class LazySegmentTree:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("N","n","A","Lazy","count","initial","element0")
    def __init__(self,N:int,A:list=None,initial=0,element0=0):
        """
        セグ木の大きさな1<<N
        初期配列はAで単位元はinitial
        """
        if A is None:
            A=[]
        self.N=N
        self.n=1<<N
        self.A=[initial]*self.n+A+[initial]*(self.n-len(A))
        self.Lazy=[element0]*(2*self.n)
        self.initial=initial
        self.element0=element0
        for n in range(self.n-1,0,-1):
            self.A[n]=self.function(self.A[2*n],self.A[2*n+1])
        self.count=[0]
        for n in range(N+1):
            for _ in range(1<<n):
                self.count.append(1<<(N-n))


    def push(self,np):
        """
        遅延評価を次に伝播させる
        """
        if self.Lazy[np]!=self.element0:
            if np<self.n:
                self.push2(2*np,self.Lazy[np])
                self.push2(2*np+1,self.Lazy[np])
            self.Lazy[np]=self.element0

    def push2(self,np,x):
        """
        Lazyにpushする
        注：Lazy[np]はA[np]に適応させた後のものが入っている
        使うたびに定義し直す
        """
        self.Lazy[np]+=x
        self.A[np]+=x*self.count[np]

    def push3(self,L,R):
        l=L+self.n
        r=R+self.n
        for n in range(self.N,0,-1):
            self.push(l>>n)
            self.push(r>>n)

    def function(self,a,b):
        return a+b

    def update(self,L,R,x):
        """
        区間[L,R]にxを作用させる
        """
        A=self.A
        self.push3(L,R)
        l=L+self.n
        r=R+self.n
        while l<r:
            if l%2==1:
                self.push2(l,x)
                l=(l+1)//2
            else:
                l//=2
            if r%2==0:
                self.push2(r,x)
                r=(r-1)//2
            else:
                r//=2
        if l==r:
            self.push2(l,x)
        l=L+self.n
        r=R+self.n
        for n in range(1,self.N+1):
            ltemp=l>>n
            rtemp=r>>n
            if (ltemp)<<n!=l:
                A[ltemp]=self.function(A[2*ltemp],A[2*ltemp+1])
            if ((r+1)>>n)<<n!=r+1:
                A[rtemp]=self.function(A[2*(rtemp)],A[2*(rtemp)+1])

    def query(self,L,R):
        """
        区間[L,R]でクエリの結果を返す
        """
        LANS=self.initial
        RANS=self.initial
        self.push3(L,R)
        l=L+self.n
        r=R+self.n
        while l<r:
            if l%2==1:
                LANS=self.function(LANS,self.A[l])
                l=(l+1)//2
            else:
                l//=2
            if r%2==0:
                RANS=self.function(self.A[r],RANS)
                r=(r-1)//2
            else:
                r//=2
        if l==r:
            LANS=self.function(LANS,self.A[l])
        return self.function(LANS,RANS)


            

    


