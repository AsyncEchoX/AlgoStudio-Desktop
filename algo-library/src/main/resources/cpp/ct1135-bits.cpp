class Solution {
public:
    int maximalNetworkRank(int n, vector<vector<int>>& roads) { // @5
        int m = int(roads.size()); // @6
        vector<unsigned long long> mask(n); // @7
        for (int i = 0; i < m; ++i) { // @8
            int u = roads[i][0]; // @9
            int v = roads[i][1]; // @10
            unsigned long long bit = 1ULL << i; // @11
            mask[u] |= bit; // @12
            mask[v] |= bit; // @13
        }
        int best = 0; // @15
        for (int i = 0; i < n; ++i) { // @16
            for (int j = i + 1; j < n; ++j) { // @17
                unsigned long long both = mask[i] | mask[j]; // @18
                int rank = popcount(both); // @19
                best = max(best, rank); // @20
            }
        }
        return best; // @23
    }
};
%%
int n=in.range(in.num(),2,16);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=40 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,n-1);

set<int> seen;for(auto& p:a)in.check(p[0]!=p[1]&&seen.insert(min(p[0],p[1])*n+max(p[0],p[1])).second,"自环或重复道路。");
return s.maximalNetworkRank(n,a);
