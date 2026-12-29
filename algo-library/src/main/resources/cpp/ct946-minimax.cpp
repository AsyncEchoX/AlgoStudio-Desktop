class Solution {
public:
    int swimInWater(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int size = m * n; // @9
        vector<int> cost(size); // @10
        fill(cost.begin(), cost.end(), size); // @11
        cost[0] = grid[0][0]; // @12
        vector<int> done(size); // @13
        for (int turn = 0; turn < size; ++turn) { // @14
            int id = -1; // @15
            for (int i = 0; i < size; ++i) { // @16
                if (done[i] == 0 && (id < 0 || cost[i] < cost[id])) { // @17
                    id = i; // @18
                }
            }
            done[id] = 1; // @21
            int r = id / n; // @22
            int c = id % n; // @23
            for (int d = 0; d < 4; ++d) { // @24
                int u = r + delta[d]; // @25
                int v = c + delta[d + 1]; // @26
                if (u >= 0 && u < m && v >= 0 && v < n) { // @27
                    int next = u * n + v; // @28
                    int alt = max(cost[id], grid[u][v]); // @29
                    cost[next] = min(cost[next], alt); // @30
                }
            }
        }
        return cost[size - 1]; // @34
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=5,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,24);

in.check(int(a.size()) == int(a[0].size()),"矩阵必须为方阵。");
set<int> seen;for(auto& p:a)for(int x:p)in.check(x<int(a.size()*a.size()) && seen.insert(x).second,"高度必须组成排列。");
return s.swimInWater(a);
