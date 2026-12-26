def SBT(p,q):
    """
    p/qをSBTでの経路をランレングス圧縮した形で返す
    p,qは互いに素なものを入れること
    [右に降りる回数,左に降りる回数,右に降りる回数,左・・]で返す
    """
    ANS=[]
    if p<q:
        ANS.append(0)
    while p!=q:
        if p<q:
            k=(q-1)//p
            ANS.append(k)
            p,q=q-k*p,p
        else:
            k=(p-1)//q
            ANS.append(k)
            p,q=q,p-k*q
    return ANS

def SBT_search(MAX):
    """
    SBT上で二分探索を行う
    p+qのありえる最大値をMAXに入れる
    p/q→∞のときにTrueになりp=0のときはFalseになるfunctionを定める

    """
    def function(p,q):
        """
        この関数は一旦仮
        必ず境界はTrueを返す
        """
        if 4*p>=3*q:
            return True
        else:
            return False
    p,q=1,1
    Rp,Rq=1,0
    Lp,Lq=0,1

    """
    右に降りる
    """
    
    ANSp,ANSq=1,1
    while True:
        L=0
        R=(MAX-p-q)//(Rp+Rq)+3
        if function(p,q):
            """
            右に降りる必要がない
            """
            pass
        elif not function(p+Rp*R,q+Rq*R):
            """
            右に降りても意味がない
            """
            return (ANSp,ANSq)
        else:
            k=1
            while True:
                if function(p+Rp*k,q+Rq*k):
                    R=min(R,k)
                    L=k//2
                    break
                else:
                    k*=2
            while True:
                if R-L==1:
                    break
                M=(L+R)//2
                #右に降りて行きギリギリ条件を満たすところを探す
                if function(p+Rp*M,q+Rq*M):
                    R=M
                else:
                    L=M
            p+=Rp*R
            q+=Rq*R
            Lp=p-Rp
            Lq=q-Rq

        """
        左に降りる
        """
        L=0
        R=(MAX-p-q)//(Lp+Lq)+3
        k=1
        while True:
            if not function(p+Lp*k,q+Lq*k):
                R=min(R,k)
                L=k//2
                break
            else:
                k*=2

        while True:
            if R-L==1:
                break
            M=(R+L)//2
            if function(p+Lp*M,q+Lq*M):
                L=M
            else:
                R=M

        p+=Lp*R
        q+=Lq*R
        ANSp=p-Lp
        ANSq=q-Lq
        Rp,Rq=p-Lp,q-Lq
