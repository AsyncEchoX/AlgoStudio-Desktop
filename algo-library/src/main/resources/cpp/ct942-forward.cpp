class Solution {
public:
    vector<int> hitBricks(vector<vector<int>>& grid, vector<vector<int>>& hits) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        int h = int(hits.size()); // @9
        vector<int> ans(h); // @10
        int before = 0; // @11
        for (int i = -1; i < h; ++i) { // @12
            int removed = 0; // @13
            if (i >= 0) { // @14
                int x = hits[i][0]; // @15
                int y = hits[i][1]; // @16
                removed = grid[x][y]; // @17
                grid[x][y] = 0; // @18
            }
            vector<vector<int>> stable(m, vector<int>(n)); // @20
            deque<int> q; // @21
            for (int j = 0; j < n; ++j) { // @22
                if (grid[0][j] == 1) { // @23
                    stable[0][j] = 1; // @24
                    q.push_back(j); // @25
                }
            }
            int after = 0; // @28
            while (!q.empty()) { // @29
                int id = q.front(); q.pop_front(); // @30
                after += 1; // @31
                int r = id / n; // @32
                int c = id % n; // @33
                for (int d = 0; d < 4; ++d) { // @34
                    int u = r + delta[d]; // @35
                    int v = c + delta[d + 1]; // @36
                    if (u >= 0 && u < m && v >= 0 && v < n && grid[u][v] == 1 && stable[u][v] == 0) { // @37
                        stable[u][v] = 1; // @38
                        q.push_back(u * n + v); // @39
                    }
                }
            }
            if (i >= 0) { // @43
                ans[i] = before - removed - after; // @44
            }
            before = after; // @46
            grid = stable; // @47
        }
        return ans; // @49
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=5,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,1);

auto h=in.grid();
in.check(int(h.size())>=0 && int(h.size())<=12 && (int(h.size())==0 || int(h[0].size())==2),"数据尺寸无效。");
for(auto& row:h) for(int x:row) in.range(x,0,4);

in.check(int(a[0].size()) <= 5,"砖墙列数过大。");
for(auto& p:h)in.check(p[0]<int(a.size()) && p[1]<int(a[0].size()),"敲击位置越界。");
return s.hitBricks(a,h);
