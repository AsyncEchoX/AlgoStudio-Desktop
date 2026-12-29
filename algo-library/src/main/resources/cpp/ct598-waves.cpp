class Solution {
public:
    int shortestBridge(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> dist(m, vector<int>(n)); // @8
        deque<int> q; // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                dist[r][c] = -1; // @12
                if (grid[r][c] == 1 && q.empty()) { // @13
                    dist[r][c] = 0; // @14
                    q.push_back(r * n + c); // @15
                }
            }
        }
        vector<int> delta = {-1, 0, 1, 0, -1}; // @19
        while (!q.empty()) { // @20
            int id = q.front(); q.pop_front(); // @21
            int r = id / n; // @22
            int c = id % n; // @23
            for (int d = 0; d < 4; ++d) { // @24
                int u = r + delta[d]; // @25
                int v = c + delta[d + 1]; // @26
                if (u >= 0 && u < m && v >= 0 && v < n) { // @27
                    if (grid[u][v] == 1 && dist[u][v] == -1) { // @28
                        dist[u][v] = 0; // @29
                        q.push_back(u * n + v); // @30
                    }
                }
            }
        }
        for (int r = 0; r < m; ++r) { // @35
            for (int c = 0; c < n; ++c) { // @36
                if (dist[r][c] == 0) { // @37
                    q.push_back(r * n + c); // @38
                }
            }
        }
        while (!q.empty()) { // @42
            int id = q.front(); q.pop_front(); // @43
            int r = id / n; // @44
            int c = id % n; // @45
            for (int d = 0; d < 4; ++d) { // @46
                int u = r + delta[d]; // @47
                int v = c + delta[d + 1]; // @48
                if (u >= 0 && u < m && v >= 0 && v < n) { // @49
                    if (dist[u][v] == -1) { // @50
                        if (grid[u][v] == 1) { // @51
                            return dist[r][c]; // @52
                        }
                        dist[u][v] = dist[r][c] + 1; // @54
                        q.push_back(u * n + v); // @55
                    }
                }
            }
        }
        return -1; // @60
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 5 && a[0].size() <= 5 && a.size() == a[0].size(), "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
int n = int(a.size()), parts = 0;
vector<vector<int>> seen(n, vector<int>(n));
for (int r=0; r<n; ++r) for (int c=0; c<n; ++c) if (a[r][c] == 1 && !seen[r][c]) {
    ++parts;
    vector<int> todo{r*n+c};
    seen[r][c] = 1;
    while (!todo.empty()) {
        int z = todo.back();
        todo.pop_back();
        for (int d=0; d<4; ++d) {
            int i = z/n + (d==0 ? 1 : d==1 ? -1 : 0), j = z%n + (d==2 ? 1 : d==3 ? -1 : 0);
            if (i>=0 && i<n && j>=0 && j<n && a[i][j] == 1 && !seen[i][j]) {
                seen[i][j] = 1;
                todo.push_back(i*n+j);
            }
        }
    }
}
in.check(parts == 2, "网格中必须恰有两座岛。");
return s.shortestBridge(a);
