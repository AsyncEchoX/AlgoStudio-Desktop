class Solution {
public:
    int swimInWater(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int size = m * n; // @9
        int lo = max(grid[0][0], grid[m - 1][n - 1]); // @10
        int hi = size - 1; // @11
        while (lo < hi) { // @12
            int mid = (lo + hi) / 2; // @13
            vector<int> seen(size); // @14
            seen[0] = 1; // @15
            deque<int> q; // @16
            q.push_back(0); // @17
            while (!q.empty()) { // @18
                int id = q.front(); q.pop_front(); // @19
                int r = id / n; // @20
                int c = id % n; // @21
                for (int d = 0; d < 4; ++d) { // @22
                    int u = r + delta[d]; // @23
                    int v = c + delta[d + 1]; // @24
                    if (u >= 0 && u < m && v >= 0 && v < n) { // @25
                        int next = u * n + v; // @26
                        if (seen[next] == 0 && grid[u][v] <= mid) { // @27
                            seen[next] = 1; // @28
                            q.push_back(next); // @29
                        }
                    }
                }
            }
            if (seen[size - 1] == 1) { // @34
                hi = mid; // @35
            }
            else { // @37
                lo = mid + 1; // @38
            }
        }
        return lo; // @41
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=5,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,24);

in.check(int(a.size()) == int(a[0].size()),"矩阵必须为方阵。");
set<int> seen;for(auto& p:a)for(int x:p)in.check(x<int(a.size()*a.size()) && seen.insert(x).second,"高度必须组成排列。");
return s.swimInWater(a);
