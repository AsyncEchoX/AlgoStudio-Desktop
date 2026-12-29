class Solution {
public:
    int minimumEffortPath(vector<vector<int>>& heights) { // @5
        int m = int(heights.size()); // @6
        int n = int(heights[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int low = 0; // @9
        int high = 0; // @10
        for (int r = 0; r < m; ++r) { // @11
            for (int c = 0; c < n; ++c) { // @12
                high = max(high, heights[r][c]); // @13
            }
        }
        while (low < high) { // @16
            int mid = (low + high) / 2; // @17
            vector<vector<int>> seen(m, vector<int>(n)); // @18
            seen[0][0] = 1; // @19
            deque<int> q; // @20
            q.push_back(0); // @21
            while (!q.empty()) { // @22
                int id = q.front(); q.pop_front(); // @23
                int r = id / n; // @24
                int c = id % n; // @25
                for (int d = 0; d < 4; ++d) { // @26
                    int u = r + delta[d]; // @27
                    int v = c + delta[d + 1]; // @28
                    if (u >= 0 && u < m && v >= 0 && v < n) { // @29
                        int diff = abs(heights[r][c] - heights[u][v]); // @30
                        if (diff <= mid && seen[u][v] == 0) { // @31
                            seen[u][v] = 1; // @32
                            q.push_back(u * n + v); // @33
                        }
                    }
                }
            }
            if (seen[m-1][n-1] == 1) { // @38
                high = mid; // @39
            }
            else { // @41
                low = mid + 1; // @42
            }
        }
        return low; // @45
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 5 && a[0].size() <= 5, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 1, 100);
return s.minimumEffortPath(a);
