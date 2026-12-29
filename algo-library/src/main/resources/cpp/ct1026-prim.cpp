class Solution {
public:
    int minCostConnectPoints(vector<vector<int>>& points) { // @5
        int n = int(points.size()); // @6
        int total = 0; // @7
        vector<int> used(n); // @8
        vector<int> cost(n); // @9
        for (int i = 1; i < n; ++i) { // @10
            cost[i] = 4000001; // @11
        }
        for (int step = 0; step < n; ++step) { // @13
            int u = -1; // @14
            for (int i = 0; i < n; ++i) { // @15
                if (used[i] == 0 && (u == -1 || cost[i] < cost[u])) { // @16
                    u = i; // @17
                }
            }
            used[u] = 1; // @20
            total += cost[u]; // @21
            for (int v = 0; v < n; ++v) { // @22
                if (used[v] == 0) { // @23
                    int w = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1]); // @24
                    cost[v] = min(cost[v], w); // @25
                }
            }
        }
        return total; // @29
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=12 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,-1000000,1000000);

for(int i=0;i<int(a.size());i++)for(int j=0;j<i;j++)in.check(a[i]!=a[j],"点不能重复。");
return s.minCostConnectPoints(a);
