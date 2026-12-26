class FenwickTree:
    """
    https://github.com/tarikei5912-art/-
    """
    def __init__(self,N:int,A,initial=0,element0=0):
        """
        交換則を持つ群なら使える
        """
        self.A=A.copy()+[initial]*((1<<N)-len(A))
        self.element0=element0
        for n in range((1<<N)-1):
            self.A[n+self.size(n)]=self.function(self.A[n],self.A[n+self.size(n)])

    def function(self,a,b):
        """
        使用時に定義する
        区間クエリの演算
        """
        return a+b

    def inverse(self,a):
        """
        使用するときに定義する
        aの逆元
        """
        return -a

    def update_function(self,n,a):
        """
        n番目の要素にaを作用させる
        """
        self.A[n]=self.function(self.A[n],a)

    def size(self,n):
        """
        nのノードが持つやつのサイズを返す
        """
        return (n+1)&(-(n+1))



    def update(self,n,x):
        """
        フェニ木のn番目の値にxを作用させる
        """
        cp=n
        while cp<len(self.A):
            self.update_function(cp,x)
            cp+=+self.size(cp)

    def query(self,L,R):
        """
        区間[L,R]で区間クエリの値を返す
        """
        ANS=self.element0
        L-=1
        while True:
            if L==R:
                return ANS
            while L<R:
                ANS=self.function(ANS,self.A[R])
                R-=+self.size(R)
            while R<L:
                ANS=self.function(ANS,self.inverse(self.A[L]))
                L-=+self.size(L)


        


    

