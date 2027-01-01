import bisect
class WaveletMatrix:
    """
    https://github.com/tarikei5912-art/-
    """
    def __init__(self,A):
        """
        座圧搭載のWavletMatrix
        """
        self.B=list(set(A))
        self.B.sort()
        self.N=(len(self.B)+1).bit_length()
        self.n=len(A)
        Dict={}
        B=self.B
        for n in range(len(B)):
            Dict[B[n]]=n+1
        self.C=[]
        for n in range(self.N):
            self.C.append([-1]*((self.n+1)))

        A2=[-1]*((self.n+1)*2)
        ntemp=len(A)
        
        for n in range(ntemp):
            A2[self.n+1+n+1]=Dict[A[n]]
        for n in range(self.N):
            count=0
            c=0
            temp=(1<<(self.N-n-1))
            temp20=((n-1)%2)*(ntemp+1)+1
            temp21=(n%2)*(ntemp+1)
            self.C[n][c]=count
            for n2 in range(ntemp):
                if (temp)&(A2[temp20+n2]):
                    count+=1
                self.C[n][n2+1]=count
                c+=1
            n3=1
            for n2 in range(ntemp):
                if (temp)&(A2[temp20+n2])==0:
                    A2[temp21+n3]=((A2[temp20+n2]))
                    n3+=1
            for n2 in range(ntemp):
                if (temp)&(A2[temp20+n2]):
                    A2[temp21+n3]=((A2[temp20+n2]))
                    n3+=1
        self.D1=[]
        for n in range(self.N):
            self.D1.append(self.n-(self.C[n][-1]))

    def count(self,L,R,D,U):
        """
        区間[L,R]でD以上U以下のものを数える
        """
        if U<D:
            return 0
        if U<self.B[0]:
            return 0
        elif D<=self.B[0]:
            D2=0
            U2=bisect.bisect_right(self.B,U)+1
        else:
            U2=bisect.bisect_right(self.B,U)+1
            D2=bisect.bisect_left(self.B,D)+1

        """
        区間[L,R]で座標圧縮した値でU以下のものの数を数える
        """
        Ur=R+1#ここで半開区間にする
        Ul=L
        Dr=R+1
        Dl=L
        ANS=0
        for n in range(self.N):
            c=self.C[n]
            border1=self.D1[n]
            Ucr=c[Ur]
            Ucl=c[Ul]
            Dcr=c[Dr]
            Dcl=c[Dl]
            Ucount0=(Ur-Ul)-(Ucr-Ucl)#区間内の0の数
            Dcount0=(Dr-Dl)-(Dcr-Dcl)#区間内の0の数
            if U2&(1<<(self.N-n-1)):#左に行くやつは全て条件を満たす
                ANS+=Ucount0
                Ul=border1+Ucl
                Ur=border1+Ucr
            else:#右に行くやつは全て条件を満たさないことが確定する
                Ul-=Ucl
                Ur-=Ucr
            if D2&(1<<(self.N-n-1)):#左に行くやつは全て条件を満たす
                ANS-=Dcount0
                Dl=border1+Dcl
                Dr=border1+Dcr
            else:#右に行くやつは全て条件を満たさないことが確定する
                Dl-=Dcl
                Dr-=Dcr
        return ANS

    def search(self,L:int,R:int,k:int):
        l=L
        r=R+1#半開区間にする
        ANS=0
        for n in range(self.N):
            c=self.C[n]
            border1=self.D1[n]
            cr=c[r]
            cl=c[l]
            count0=(r-l)-(cr-cl)#区間内の0の数
            if k<count0:#答えが左側にあるなら
                l=l-cl
                r=r-cr
                ANS=2*ANS
            else:
                l=border1+cl
                r=border1+cr
                ANS=2*ANS+1
                k=k-count0
        return self.B[ANS-1]