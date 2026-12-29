class Solution {
public:
    int minCostToSupplyWater(int n, vector<int>& wells, vector<vector<int>>& pipes) { // @5
        int total = 0; // @6
        vector<vector<int>> link(n, vector<int>(n)); // @7
        vector<int> cost = wells; // @8
        vector<int> used(n); // @9
        for (int i = 0; i < n; ++i) { // @10
            for (int j = 0; j < n; ++j) { // @11
                link[i][j] = 100001; // @12
            }
        }
        for (auto& p : pipes) { // @15
            int x = p[0] - 1; // @16
            int y = p[1] - 1; // @17
            link[x][y] = min(link[x][y],p[2]); // @18
            link[y][x] = link[x][y]; // @19
        }
        for (int step = 0; step < n; ++step) { // @21
            int u = -1; // @22
            for (int i = 0; i < n; ++i) { // @23
                if (used[i] == 0 && (u < 0 || cost[i] < cost[u])) { // @24
                    u = i; // @25
                }
            }
            used[u] = 1; // @28
            total += cost[u]; // @29
            for (int v = 0; v < n; ++v) { // @30
                if (used[v] == 0) { // @31
                    cost[v] = min(cost[v],link[u][v]); // @32
                }
            }
        }
        return total; // @36
    }
};
%%
int n=in.range(in.num(),1,12);
auto wells=in.ints();
in.check(int(wells.size())>=1 && int(wells.size())<=12,"数据尺寸无效。");
for(int x:wells) in.range(x,0,100000);
auto pipes=in.grid();
in.check(int(pipes.size())>=0 && int(pipes.size())<=32 && (int(pipes.size())==0 || int(pipes[0].size())==3),"数据尺寸无效。");
for(auto& row:pipes) for(int x:row) in.range(x,0,100000);

in.check(int(wells.size()) == n,"井数应与户数一致。");
for(auto& p:pipes)in.check(p[0]>0&&p[0]<=n&&p[1]>0&&p[1]<=n&&p[0]!=p[1],"管道端点无效。");
return s.minCostToSupplyWater(n,wells,pipes);
