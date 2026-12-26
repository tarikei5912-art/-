class Sparse_Table:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("N","n","A")
    def __init__(self,N:int,A:list):#大きさ
        """
        A[N][1<<N]の配列を作る
        使う時の注意点
        ・単位元の設定は関数によって変わる
        """
        if N==0:
            N=1
        identity_element=0
        self.A=[]
        for n in range(N):
            self.A.append([identity_element]*((1<<N)-(1<<n)+1))
        for a in range(len(A)):
            self.A[0][a]=A[a]
        self.n=(1<<N)
        self.N=N

        for n in range(N-1):
            p=1<<n
            P=self.A[n]
            R=self.A[n+1]
            for m in range(self.n-(2<<n)+1):
                R[m]=self.function(P[m],P[m+p])

    def function(self,a,b):
        return max(a,b)

    def query(self,l:int,r:int):
        """
        区間[l,r]の区間クエリを返す
        """
        if r==l:
            q=0
        else:
            q=(r-l).bit_length()-1
        return self.function(self.A[q][l],self.A[q][r-(1<<q)+1])
