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


class GRAPH{
    public:
        GRAPH(int Node){//頂点の数Nを与える
            N=Node;
            A.resize(N);
            RA.resize(N);
        }
        void Add_edge(int v,int w){//vからwに向かう片方の辺をはる
            A[v].push_back(w);
            RA[w].push_back(v);
        }
        vector<int> All_BFS(vector<int> S){
            vector<int> C(N,-1);//頂点につくまでの時間
            vector<int> D(N,-1);//行動配列
            int d=0;
            for (int s=0;s<S.size();s++){
                if (C[S[s]]==-1){
                    C[S[s]]=0;
                    D[d]=S[s];
                    d++;
                }
            }
            int s=0;
            for(int n=0;n<d;n++){
                s=D[n];
                for(int m=0;m<A[s].size();m++){
                    if(C[A[s][m]]==-1){
                        C[A[s][m]]=C[s]+1;
                        D[d]=A[s][m];
                        d++;
                    }
                }
            }
            return C;
        }
        int BFS(vector<int> S,vector<int> G){
            vector<int> C=All_BFS(S);
            int ANS=-1;

            for(int m=0;m<G.size();m++){
                if (C[G[m]]!=-1 && (ANS==-1 || ANS>C[G[m]])){
                    ANS=C[G[m]];
                }
            }
            return ANS;
        }

        vector<int> RBFS(vector<int> S,vector<int> G){
            //複数のゴール同着の場合Gは先頭にある要素の方が採用される
            vector<int> C=All_BFS(S);
            vector<int> RANS;//返す答えの逆順
            int D=-1;
            int np=-1;
            for(int k=0;k<G.size();k++){
                if (C[G[k]]!=-1 && (D==-1 || D>C[G[k]])){
                    np=G[k];
                    D=C[G[k]];
                }
            }
            if (np==-1){
                return RANS;
            }else{
                RANS.push_back(np);
                while (true){
                    if (C[np]==0){
                        break;
                    }
                    for(int k=0;k<RA[np].size();k++){
                        if (C[RA[np][k]]==C[np]-1){
                            np=RA[np][k];
                            RANS.push_back(np);
                            break;
                        }
                    }
                }
                vector<int>ANS;
                for(int k=RANS.size()-1;k>=0;k--){
                    ANS.push_back(RANS[k]);
                }
                return ANS;
            }
        }
        
    private:
        int N=0;
        vector<vector<int>> A;
        vector<vector<int>> RA;
};

int main(){
    cin.tie(nullptr);
    ios::sync_with_stdio(false);
    cout << "Hello"<<endl;
}