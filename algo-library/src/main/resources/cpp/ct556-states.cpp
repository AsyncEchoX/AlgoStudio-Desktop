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
        unordered_map<int, int> ways; // @24
        ways[first] = 1; // @25
        deque<int> q; // @26
        q.push_back(first); // @27
        while (!q.empty()) { // @28
            int state = q.front(); q.pop_front(); // @29
            int count = ways.at(state); // @30
            int mask = state / size; // @31
            int id = state % size; // @32
            int r = id / n; // @33
            int c = id % n; // @34
            if (grid[r][c] == 2) { // @35
                bool complete = mask == full; // @36
                int gain = complete ? count : 0; // @37
                total += gain; // @38
                continue; // @39
            }
            for (int d = 0; d < 4; ++d) { // @41
                int u = r + delta[d]; // @42
                int v = c + delta[d + 1]; // @43
                if (u >= 0 && u < m && v >= 0 && v < n) { // @44
                    int to = u * n + v; // @45
                    if (grid[u][v] != -1 && (mask & (1 << to)) == 0) { // @46
                        int next = (mask | (1 << to)) * size + to; // @47
                        if (!ways.contains(next)) { // @48
                            q.push_back(next); // @49
                        }
                        ways[next] += count; // @51
                    }
                }
            }
        }
        return total; // @56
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
