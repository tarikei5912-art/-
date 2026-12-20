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

class Lazy_Segment_Tree{
    private:
        int N;//要素数は2^Nある
        long long int In=0;//初期の値
        vector<long long int> A;
        vector<int> R;
        vector<int> L;
        vector<long long int> Lazy;
        long long int F(long long int A,long long int B){
            //この部分を変更することによってminとmaxなどを切り替えることができる
            return max(A,B);
        }
        
    public:
        Lazy_Segment_Tree(int n)
            : N(n),
              A(2ULL << N, In),
              R(2ULL << N, (1<<N)-1),
              L(2ULL << N, 0),
              Lazy(2ULL << N, 0)
        {
            for(int n=1;n<(1<<N);n++){
                L[2*n]=L[n];
                R[2*n]=(L[n]+R[n])/2;
                L[2*n+1]=(L[n]+R[n])/2+1;
                R[2*n+1]=R[n];
            }
        }
        void add(int l,int r,long long int x){
            vector<int> LS;
            vector<int> RS;
            vector<int> nS;
            vector<int> RE;
            LS.push_back(l);
            RS.push_back(r);
            nS.push_back(1);
            while (!nS.empty()){
                int l=LS.back();
                int r=RS.back();
                int n=nS.back();
                LS.pop_back();
                RS.pop_back();
                nS.pop_back();
                if (l==L[n] && r==R[n]){
                    Lazy[n]=Lazy[n]+x;
                }else if(r<=R[2*n]){
                    LS.push_back(l);
                    RS.push_back(r);
                    nS.push_back(2*n);
                    RE.push_back(n);
                }else if(L[2*n+1]<=l){
                    LS.push_back(l);
                    RS.push_back(r);
                    nS.push_back(2*n+1);
                    RE.push_back(n);
                }else{
                    LS.push_back(l);
                    RS.push_back(R[2*n]);
                    nS.push_back(2*n);
                    LS.push_back(L[2*n+1]);
                    RS.push_back(r);
                    nS.push_back(2*n+1);
                    RE.push_back(n);
                }
            }
            while (!RE.empty()){
                int re=RE.back();
                RE.pop_back();
                A[re]=F(A[re*2]+Lazy[re*2],A[re*2+1]+Lazy[re*2+1]);
            }
        }
        long long int query(int L,int R){
            long long int ANS=In;
            return ANS;
        }
};
int main(){
    cin.tie(nullptr);
    ios::sync_with_stdio(false);
    cout << "遅延セグ木,区間加算,区間最大値or最小値"<<endl;
}