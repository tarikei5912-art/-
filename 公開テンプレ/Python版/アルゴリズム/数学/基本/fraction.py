import math
class fraction:
    """
    https://github.com/tarikei5912-art/-
    """
    __slots__=("q","p")
    def __init__(self,p:int,q:int=1):
        assert q!=0,"0除算"
        if q<0:
            p*=-1
            q*=-1
        if p==0:
            q=1
        else:
            GCD=math.gcd(abs(p),q)
            p//=GCD
            q//=GCD            
        self.p=p
        self.q=q

    def __add__(self,other):
        p=self.p*other.q+self.q*other.p
        q=self.q*other.q
        return fraction(p,q)

    def __sub__(self,other):
        p=self.p*other.q-self.q*other.p
        q=self.q*other.q
        return fraction(p,q)

    def __mul__(self,other):
        p=self.p*other.p
        q=self.q*other.q
        return fraction(p,q)

    def __mod__(self,other):
        return self.p*(pow(self.q,-1,other))

    def __truediv__(self,other):
        p=self.p*other.q
        q=self.q*other.p
        return fraction(p,q)
