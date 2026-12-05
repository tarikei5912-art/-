class FPS:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("A","N","n","mod","temp")
    def __init__(self,A,N,mod=998244353):
        """
        注意
        これは998244353を法としない時の挙動は保証されず
        長さが2^22以上を超えるものは全ての機能が使えない
        引数
        リストA
        
        機能
        FPS同士の掛け算
        FPSの累乗
        """
        self.n=(1<<N)
        self.A=A.copy()+[0]*(self.n-len(A))
        self.N=N
        self.mod=mod
        self.temp=[]

    def __getitem__(self,n):
        """
        任意の要素を取得
        """
        return self.A[n]

    def __iter__(self):
        return iter(self.A)

    def __add__(self,other):
        """
        FPS同士の足し算
        """
        assert self.mod==other.mod,"法が一致しない"
        mod=self.mod
        n=max(self.n,other.n)
        N=max(self.N,other.N)
        A=[0]*n
        count=0
        for a in self:
            A[count]+=a
            count+=1
        count=0
        for a in other:
            A[count]+=a
            count+=1
        for a in range(n):
            A[a]%=self.mod
        return FPS(A,N,mod)

    def NTT(self,A,N):
        B=[]
        N2=N+1
        N=len(A)
        mod=self.mod
        B=[0]*N
        temp=self.temp
        for n in range(N):
            B[n]=A[temp[n]]


        for n in range(1,N2+1):
            length=1<<n
            half=length//2
            omega=pow(3,(mod-1)//length,mod)
            for a in range(1<<(N2-n)):
                OMEGA=1
                for b in range(a*length,(a)*length+(half)):
                    temp1=B[b]
                    temp2=(OMEGA*B[b+half])%mod
                    B[b]=(temp1+temp2)%mod
                    B[b+half]=(temp1-temp2)%mod
                    OMEGA=(OMEGA*omega)%mod
        return B

    def INTT(self,A,N):
        """
        現時点でN^-1で割っていないため注意
        """
        N2=N+1
        B=[]
 

        mod=self.mod
        N=len(A)
        B=[0]*N
        temp=self.temp
        for n in range(N):
            B[n]=A[temp[n]]
        
        for n in range(1,N2+1):
            length=1<<n
            half=length//2
            omega=pow(pow(3,(mod-1)//length,mod),-1,mod)
            for a in range(1<<(N2-n)):
                OMEGA=1
                for b in range(a*length,(a)*length+(half)):
                    temp1=B[b]
                    temp2=(OMEGA*B[b+half])%mod
                    B[b]=(temp1+temp2)%mod
                    B[b+half]=(temp1-temp2)%mod
                    OMEGA=(OMEGA*omega)%mod
        return B

    def reverse_bit(self,n,N):
        """
        N桁の2進数 nのビットを左右逆順にする
        """
        ans=0
        temp=n
        for n in range(N):
            ans=2*ans|temp%2
            temp//=2
        return ans

    def __mul__(self,other):
        assert self.mod==other.mod,"法が違う"
        N=max(self.N,other.N)
        n=(1<<N)*2
        temp=0

        self.temp=[0]*n
        for n3 in range(1,n):
            for n2 in range(N,-1,-1):
                if temp&(1<<n2):
                    temp-=(1<<n2)
                else:
                    temp+=(1<<n2)
                    break
            self.temp[n3]=temp

        A=self.NTT(self.A+[0]*(n-self.n),N)
        B=self.NTT(other.A+[0]*(n-other.n),N)
        
        for n2 in range(n):
            A[n2]*=B[n2]
            A[n2]%=self.mod
        A=self.INTT(A,N)
        ninv=pow(n,-1,self.mod)
        for a in range(n):
            A[a]=(A[a]*ninv)%self.mod
        return FPS(A[:1<<N],N,self.mod)

