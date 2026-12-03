class MaxLiChaoTree:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("A","X","N","XDict","n")
    def __init__(self,X:list):
        """
        X座標圧縮した後の各座標を昇順に並べたもの
        """
        X=X.copy()
        count=1
        for n in range(30):
            if count>=len(X):
                self.N=n
                break
            else:
                count*=2
        self.A=[None]*(1<<(self.N+1))
        self.X=X
        for x in range(len(X),(1<<self.N)):
            X.append(X[-1]+1)
        self.XDict={}
        for x in range(len(X)):
            self.XDict[X[x]]=x
        self.n=(1<<self.N)

    def add_line(self,a,b):
        np=1
        L=0
        R=self.n-1
        X=self.X
        A=self.A
        while True:
            if A[np] is None:
                A[np]=(a,b)
            a2,b2=A[np]
            if L==R:#一番下まで降りてきたら
                if a*X[L]+b>a2*X[L]+b2:
                    A[np]=(a,b)
                break
            else:
                M=(L+R+1)//2#真ん中で勝負
                if a*X[M]+b>a2*X[M]+b2:
                    if a*X[L]+b>a2*X[L]+b2:#左の方は大きいなら
                        a,b,A[np]=a2,b2,(a,b)
                        np=2*np+1
                        L=M
                    elif a*X[R]+b>a2*X[R]+b2:#右の方が大きいなら
                        a,b,A[np]=a2,b2,(a,b)
                        np=2*np
                        R=M-1
                    else:
                        a,b,A[np]=a2,b2,(a,b)
                        break
                else:
                    if a*X[L]+b>a2*X[L]+b2:#左の方は大きいなら
                        np=2*np
                        R=M-1
                    elif a*X[R]+b>a2*X[R]+b2:#右の方が大きいなら
                        np=2*np+1
                        L=M
                    else:
                        break

                

    def get(self,x):#
        """
        ax+bの最大値を返す
        """
        np=1
        L=0
        R=self.n-1
        x=self.XDict[x]
        ANS=-float("inf")
        A=self.A
        X=self.X
        for _ in range(self.N):
            M=(L+R+1)//2
            if A[np] is None:
                break
            a2,b2=A[np]
            ANS=max(ANS,a2*X[x]+b2)
            if M<=x:
                np=2*np+1
                L=M
            else:
                np=2*np
                R=M-1
        if A[np] is not None:
            a2,b2=A[np]
            ANS=max(ANS,a2*X[x]+b2)
        return ANS
            






