class Solution {
public:
    int uniquePathsIII(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int size = m * n; // @8
        int full = 0; // @9
        int start = 0; // @10
        for (int r = 0; r < m; ++r) { // @11
            for (int c = 0; c < n; ++c) { // @12
                if (grid[r][c] != -1) { // @13
                    full |= 1 << (r * n + c); // @14
                }
                if (grid[r][c] == 1) { // @16
                    start = r * n + c; // @17
                }
            }
        }
        vector<int> delta = {-1, 0, 1, 0, -1}; // @21
        int first = (1 << start) * size + start; // @22
        int total = 0; // @23
        vector<int> stack; // @24
        stack.push_back(first); // @25
        while (!stack.empty()) { // @26
            int state = stack.back(); stack.pop_back(); // @27
            int mask = state / size; // @28
            int id = state % size; // @29
            int r = id / n; // @30
            int c = id % n; // @31
            if (grid[r][c] == 2) { // @32
                bool complete = mask == full; // @33
                int gain = complete ? 1 : 0; // @34
                total += gain; // @35
                continue; // @36
            }
            for (int d = 0; d < 4; ++d) { // @38
                int u = r + delta[d]; // @39
                int v = c + delta[d + 1]; // @40
                if (u >= 0 && u < m && v >= 0 && v < n) { // @41
                    int to = u * n + v; // @42
                    if (grid[u][v] != -1 && (mask & (1 << to)) == 0) { // @43
                        int next = (mask | (1 << to)) * size + to; // @44
                        stack.push_back(next); // @45
                    }
                }
            }
        }
        return total; // @50
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 9 && a[0].size() <= 9, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, -1, 2);
int start = 0, end = 0;
for (const auto& row : a) for (int x : row) { if (x == 1) start++; if (x == 2) end++; }
in.check(a.size() * a[0].size() <= 9 && start == 1 && end == 1, "最多九格，起点和终点各一个。");
return s.uniquePathsIII(a);
