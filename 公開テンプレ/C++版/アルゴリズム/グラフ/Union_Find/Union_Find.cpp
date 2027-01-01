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

class Union_Find{
    public:
        Union_Find(int Node){
            N=Node;
            C.resize(N);
            A.resize(N);
            for (int n=0;n<N;n++){
                C[n]=1;
                A[n]=n;
            }
        }
        
        int Find(int v){
            int np=v;
            while (A[np]!=np){
                int to=A[np];
                A[np]=A[to];
                np=A[np];
            }
            return np;
        }

        bool Union(int v,int u){
            int v2=Find(v);
            int u2=Find(u);
            if (v==u){
                return false;
            }else{
                if (C[v2]<=C[u2]){
                    int temp=v2;
                    v2=u2;
                    v2=temp;
                }
                A[u2]=v2;
                C[v2]+=C[u2];
                C[u2]=0;
                return true;
            }
        }

        int count(int v){
            int v2=Find(v);
            return C[v2];
        }
    private:
        int N=0;
        vector<int> C;
        vector<int> A;
};

int main(){
    cin.tie(nullptr);
    ios::sync_with_stdio(false);
}