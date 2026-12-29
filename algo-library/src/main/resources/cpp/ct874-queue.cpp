class Solution {
public:
    vector<vector<int>> colorBorder(vector<vector<int>>& grid, int row, int col, int color) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int size = m * n; // @8
        int start = row * n + col; // @9
        vector<int> delta = {-1, 0, 1, 0, -1}; // @10
        vector<int> seen(size); // @11
        vector<int> border(size); // @12
        seen[start] = 1; // @13
        deque<int> q; // @14
        q.push_back(start); // @15
        while (!q.empty()) { // @16
            int id = q.front(); q.pop_front(); // @17
            int r = id / n; // @18
            int c = id % n; // @19
            int count = 0; // @20
            for (int d = 0; d < 4; ++d) { // @21
                int u = r + delta[d]; // @22
                int v = c + delta[d + 1]; // @23
                if (u >= 0 && u < m && v >= 0 && v < n) { // @24
                    if (grid[u][v] == grid[r][c]) { // @25
                        count += 1; // @26
                        int next = u * n + v; // @27
                        if (seen[next] == 0) { // @28
                            seen[next] = 1; // @29
                            q.push_back(next); // @30
                        }
                    }
                }
            }
            if (count < 4) { // @35
                border[id] = 1; // @36
            }
        }
        for (int id = 0; id < size; ++id) { // @39
            if (border[id] == 1) { // @40
                int r = id / n; // @41
                int c = id % n; // @42
                grid[r][c] = color; // @43
            }
        }
        return grid; // @46
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=6,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,1,1000);

int r=in.range(in.num(),0,5);
int c=in.range(in.num(),0,5);
int color=in.range(in.num(),1,1000);
in.check(int(a[0].size()) <= 6 && r < int(a.size()) && c < int(a[0].size()),"矩阵尺寸或起点不合法。");
return s.colorBorder(a,r,c,color);
