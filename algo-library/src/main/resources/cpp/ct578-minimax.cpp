class Solution {
public:
    int minimumEffortPath(vector<vector<int>>& heights) { // @5
        int m = int(heights.size()); // @6
        int n = int(heights[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int size = m * n; // @9
        vector<int> cost(size + 1); // @10
        fill(cost.begin(), cost.end(), 1000000000); // @11
        vector<int> done(size); // @12
        cost[0] = 0; // @13
        for (int step = 0; step < size; ++step) { // @14
            int id = size; // @15
            for (int i = 0; i < size; ++i) { // @16
                if (done[i] == 0 && cost[i] < cost[id]) { // @17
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
                    int diff = abs(heights[r][c] - heights[u][v]); // @28
                    int to = u * n + v; // @29
                    int next = max(cost[id], diff); // @30
                    cost[to] = min(cost[to], next); // @31
                }
            }
        }
        return cost[size-1]; // @35
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 5 && a[0].size() <= 5, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 1, 100);
return s.minimumEffortPath(a);
