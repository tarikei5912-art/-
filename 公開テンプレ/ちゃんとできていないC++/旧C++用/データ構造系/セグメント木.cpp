#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cmath>
#include <complex>
#include <deque>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <queue>
#include <set>
#include <stack>
#include <string>
#include <tuple>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;


class Segment_Tree{
    private:
        static const int N=20;//セグ木の大きさは2^Nになる
        vector<long long int>A;
        
        static const long long int In = 0;//初期値
        
        long long int function(long long int A,long long int B){
            return max(A,B);
        }
        bool function2(int n){//地点nに対して関数を実行する
            long long int R=function(A[n << 1],A[(n << 1) + 1]);
            if (R==A[n]){
                return false;
            }else{
                A[n]=R;
                return true;
            }
        }//次の階に変更を伝える必要があるならtrueを返す

        long long int Prod(int L,int R,int n,int d){//[L,R]の区間クエリを返す,現在見ている親nで深さはdである
            int C=n-(1<<d);//その階層の左から何ブロック目を指しているか
            int c=1<<(N-d);//その階層には人ブロック何個分の配列の要素なのか
            if (L==C*c && R==(C+1)*c-1){
                return A[n];
            }
            if (R<c*C+c/2){//LもRも左側なら
                return Prod(L,R,2*n,d+1);
            }else if(L<c*C+c/2 && c*C+c/2<=R){//LとRが真ん中を挟むなら
                return function(LProd(L,n*2,d+1),RProd(R,n*2+1,d+1));
            }else{//どちらも右側にあるなら
                return Prod(L,R,2*n+1,d+1);
            }
        }

        long long int RProd(int R,int n,int d){//[l,r]の区間クエリを返す,現在の深さはnである
            int C=n-(1<<d);//その階層の左から何ブロック目を指しているか
            int c=1<<(N-d);//その階層には人ブロック何個分の配列の要素なのか
            if (R==c*C+c-1){
                return A[n];
            }else if (R<c*C+c/2){//Rが左側なら
                return RProd(R,n*2,d+1);
            }else{
                return function(A[2*n],RProd(R,2*n+1,d+1));
            }
        }
        long long int LProd(int L,int n,int d){//[l,r]の区間クエリを返す,現在の深さはnである
            int C=n-(1<<d);//その階層の左から何ブロック目を指しているか
            int c=1<<(N-d);//その階層には人ブロック何個分の配列の要素なのか
            if (L==c*C){//ちょうどその区間なら
                return A[n];
            }else if(L<c*C+c/2){
                return function(A[2*n+1],LProd(L,2*n,d+1));
            }else{
                return LProd(L,n*2+1,d+1);
            }
        }

    public:
        Segment_Tree(){
            A.assign(1<<(N+1), In);
        }
        
        void Update(int n,long long int B){
            //配列のn番目の要素をAに変更する
            //この時n番目の要素とは内部ではA[n+2^N]のことを表す
            bool T;
            n=n+(1<<N);
            A[n]=B;
            while (true){
                n=n>>1;
                if (n==0){
                    break;
                }
                T=function2(n);
                if (T==false){
                    break;
                }
            }
        }
        long long int Query(int L,int R){//[L,R]の区間クエリ
            return Prod(L,R,1,0);
        }

};

int main(){
    cin.tie(nullptr);
    ios::sync_with_stdio(false);
    int N,Q;
    cin >> N >> Q;
    int a,b,c;
    Segment_Tree Seg;
    for(int q=0;q<Q;q++){
        cin >> a >> b>> c;
        if (a==1){
            Seg.Update(b-1,c);
        }else{
            cout <<Seg.Query(b-1,c-2)<<endl;
        }
    }
}