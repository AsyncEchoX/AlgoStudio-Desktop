class Solution {
public:
    int minCostConnectPoints(vector<vector<int>>& points) { // @5
        int n = int(points.size()); // @6
        int total = 0; // @7
        vector<array<int,3>> edges; // @8
        vector<int> group(n); // @9
        for (int u = 0; u < n; ++u) { // @10
            group[u] = u; // @11
            for (int v = u + 1; v < n; ++v) { // @12
                int w = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1]); // @13
                edges.push_back({w,u,v}); // @14
            }
        }
        sort(edges.begin(), edges.end()); // @17
        for (auto edge : edges) { // @18
            int x = group[edge[1]]; // @19
            int y = group[edge[2]]; // @20
            if (x != y) { // @21
                total += edge[0]; // @22
                for (int i = 0; i < n; ++i) { // @23
                    if (group[i] == y) { // @24
                        group[i] = x; // @25
                    }
                }
            }
        }
        return total; // @30
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=12 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,-1000000,1000000);

for(int i=0;i<int(a.size());i++)for(int j=0;j<i;j++)in.check(a[i]!=a[j],"点不能重复。");
return s.minCostConnectPoints(a);
