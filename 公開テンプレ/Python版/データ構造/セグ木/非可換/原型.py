class SegmentTree:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("A","N","N2","initial")
    def __init__(self,N:int,A:list=[],a=0):
        """
        引数
        N セグ木の配列の大きさは2**N
        A 配列の初期値 与えない場合は空の配列となる
        a 配列の長さが足りていない場合の埋めるやつ 指定なしの場合は0埋めされる
        機能
        get(n) セグ木のn番目の値を参照する
        update(n,x) セグ木のn番目の要素の数をxに変更する
        add(n,x) セグ木のn番目の要素にxを足す
        time(n,x) セグ木のn番目の要素にxを掛ける
        bitwise_xor(n,x) セグ木のn番目の要素にxビット単位のxorをする
        bitwise_and(n,x) セグ木のn番目の要素にxビット単位のandをする
        bitwise_or(n,x) セグ木のn番目の要素にxビット単位のorをする
        query(L,R) 閉区間の合計を返す
        """
        self.N=N
        self.N2=1<<N
        self.A=[a]*(1<<(N+1))
        self.A[self.N2:self.N2+len(A)]=A
        A=self.A

        function=self.function
        for n in range(self.N2-1,0,-1):
            A[n]=function(A[2*n],A[2*n+1])

        
        self.initial=a

    def function(self,a,b):
        """
        ここの演算を自由に決める
        """
        return None

    def get(self,n:int):
        """
        get(n) セグ木のn番目の値を参照する
        """
        return self.A[self.N2+n]

    def update(self,n:int,x):
        """
        update(n,x) セグ木のn番目の要素の数をxに変更する
        """
        np=self.N2+n
        A=self.A
        A[np]=x
        function=self.function
        while np!=1:
            np//=2
            A[np]=function(A[np*2],A[np*2+1])

    def add(self,n:int,x):
        """
        add(n,x) セグ木のn番目の要素にxを足す
        """
        A=self.A
        np=self.N2+n
        temp=A[np]
        x+=temp
        A[np]=x
        function=self.function
        while np!=1:
            np//=2
            A[np]=function(A[np*2],A[np*2+1])

    def times(self,n:int,x):
        """
        times(n,x) セグ木のn番目の要素にxを掛ける
        """
        A=self.A
        np=self.N2+n
        temp=A[np]
        x*=temp
        A[np]=x
        function=self.function
        while np!=1:
            np//=2
            A[np]=function(A[np*2],A[np*2+1])

    def bitwise_xor(self,n:int,x:int):
        """
        bitwise_xor(n,x) セグ木のn番目の要素にxビット単位のxorをする
        """
        A=self.A
        np=self.N2+n
        temp=A[np]
        x^=temp
        A[np]=x
        function=self.function
        while np!=1:
            np//=2
            A[np]=function(A[np*2],A[np*2+1])

    def bitwise_and(self,n:int,x:int):
        """
        bitwise_xor(n,x) セグ木のn番目の要素にxビット単位のxorをする
        """
        A=self.A
        np=self.N2+n
        temp=A[np]
        x&=temp
        A[np]=x
        function=self.function
        while np!=1:
            np//=2
            A[np]=function(A[np*2],A[np*2+1])

    def bitwise_or(self,n:int,x:int):
        """
        bitwise_or(n,x) セグ木のn番目の要素にxビット単位のxorをする
        """
        A=self.A
        np=self.N2+n
        temp=A[np]
        x|=temp
        A[np]=x
        function=self.function
        while np!=1:
            np//=2
            A[np]=function(A[np*2],A[np*2+1])

    def query(self,L:int,R:int):
        """
        query(L,R) 閉区間[L,R]の合計を返す
        """
        A=self.A
        ANS=self.initial
        L+=self.N2
        R+=self.N2
        return self.QUERY(0,self.n-1,L,R,1)


    def QUERY(self,L,R,l,r,np):
        M=(L+R)//2
        if l==L and r==R:
            return self.A[np]
        if r<=M:
            return self.QUERY(L,M,l,r,2*np)
        if M<l:
            return self.QUERY(M+1,R,l,r,2*np+1)
        return self.function(self.QUERY(L,M,l,M),self.QUERY(M+1,R,M+1,r))


