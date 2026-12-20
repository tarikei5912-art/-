"""
ゼータ変換(部分集合総和)はビットごとに見ることでいける
n番目のビットが1であるときにn番目のビットを0にした値を足す方法によってできる
正当性
nビット目まで処理したあとのf[S]は
「Tのn以上のビットがSと完全に一致し、それより小さいのビットだけT⊆SとなるTの総和
になっている
"""
def zeta(A,N:int):
    """
    ゼータ変換した後の配列を返す
    Aの配列の長さはちょうど1<<Nである必要がある
    """
    """
    https://github.com/tarikei5912-art/-
    """
    B=A.copy()
    for n in range(N):
        for m in range((1<<N)-1,-1,-1):
            if m&(1<<n):
                B[m]+=B[m-(1<<n)]
    return B


def mobius(A,N:int):
    """
    メビウス変換した後の配列を返す
    Aの配列の長さはちょうど1<<Nである必要がある
    """
    """
    https://github.com/tarikei5912-art/-
    """
    B=A.copy()
    for n in range(N):
        for m in range(1<<N):
            if m&(1<<n):
                B[m]-=B[m-(1<<n)]
    return B