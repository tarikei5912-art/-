#include <iostream>
using namespace std;
class basic_math_tools{
private:
public:
    long long int gcd(long long int a,long long int b){
        if (a%b==0){
            return b;
        }else{
            return gcd(b,a%b);
        }
    }
    long long int lcm(long long int a, long long int b){
        return (a/gcd(a,b))*b;
    }
    long long int pow_mod(long long int a,long long int b,long long int p){//pを法としたときのa^bを返す

    }



}


//class basic_math_tools:
//    def pow_mod(self,n,m,mod):#modを法としたときのn^mを返す
//        n=n%mod
//        q=n#現状はnを入れておくがこれが繰り返し二乗法に使うやつ
//        ANS=1
//
//        while m>=1:
//            if m%2==1:
//                ANS=(ANS*q)%mod
//            m=m>>1
//            q=(q*q)%mod
//        return ANS
//
//    def mod_inv(self,n,mod):#modを法としたとき×nの逆元を見つける
//        return self.pow_mod(n,mod-2,mod)
//
