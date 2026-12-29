class Solution {
public:
    vector<vector<int>> colorBorder(vector<vector<int>>& grid, int row, int col, int color) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int size = m * n; // @8
        int start = row * n + col; // @9
        vector<int> delta = {-1, 0, 1, 0, -1}; // @10
        vector<int> parent(size); // @11
        for (int i = 0; i < size; ++i) { // @12
            parent[i] = i; // @13
        }
        for (int id = 0; id < size; ++id) { // @15
            int r = id / n; // @16
            int c = id % n; // @17
            for (int d = 0; d < 4; ++d) { // @18
                int u = r + delta[d]; // @19
                int v = c + delta[d + 1]; // @20
                if (u >= 0 && u < m && v >= 0 && v < n) { // @21
                    if (u * n + v > id && grid[u][v] == grid[r][c]) { // @22
                        int a = id; // @23
                        while (parent[a] != a) { // @24
                            a = parent[a]; // @25
                        }
                        int b = u * n + v; // @27
                        while (parent[b] != b) { // @28
                            b = parent[b]; // @29
                        }
                        parent[a] = b; // @31
                    }
                }
            }
        }
        int root = start; // @36
        while (parent[root] != root) { // @37
            root = parent[root]; // @38
        }
        vector<int> inside(size); // @40
        for (int i = 0; i < size; ++i) { // @41
            int a = i; // @42
            while (parent[a] != a) { // @43
                a = parent[a]; // @44
            }
            if (a == root) { // @46
                inside[i] = 1; // @47
            }
        }
        for (int id = 0; id < size; ++id) { // @50
            if (inside[id] == 1) { // @51
                int r = id / n; // @52
                int c = id % n; // @53
                int count = 0; // @54
                for (int d = 0; d < 4; ++d) { // @55
                    int u = r + delta[d]; // @56
                    int v = c + delta[d + 1]; // @57
                    if (u >= 0 && u < m && v >= 0 && v < n) { // @58
                        count += inside[u * n + v]; // @59
                    }
                }
                if (count < 4) { // @62
                    grid[r][c] = color; // @63
                }
            }
        }
        return grid; // @67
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
