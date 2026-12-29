class Solution {
public:
    int maximalNetworkRank(int n, vector<vector<int>>& roads) { // @5
        int m = int(roads.size()); // @6
        vector<int> degree(n); // @7
        vector<vector<int>> edge(n, vector<int>(n)); // @8
        for (int i = 0; i < m; ++i) { // @9
            int u = roads[i][0]; // @10
            int v = roads[i][1]; // @11
            degree[u] += 1; // @12
            degree[v] += 1; // @13
            edge[u][v] = 1; // @14
            edge[v][u] = 1; // @15
        }
        int best = 0; // @17
        for (int i = 0; i < n; ++i) { // @18
            for (int j = i + 1; j < n; ++j) { // @19
                int rank = degree[i] + degree[j] - edge[i][j]; // @20
                best = max(best, rank); // @21
            }
        }
        return best; // @24
    }
};
%%
int n=in.range(in.num(),2,16);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=40 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,n-1);

set<int> seen;for(auto& p:a)in.check(p[0]!=p[1]&&seen.insert(min(p[0],p[1])*n+max(p[0],p[1])).second,"自环或重复道路。");
return s.maximalNetworkRank(n,a);
