class Solution {
public:
    vector<vector<int>> wallsAndGates(vector<vector<int>>& rooms) { // @5
        int m = int(rooms.size()); // @6
        int n = int(rooms[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        bool changed = true; // @9
        while (changed) { // @10
            changed = false; // @11
            for (int r = 0; r < m; ++r) { // @12
                for (int c = 0; c < n; ++c) { // @13
                    if (rooms[r][c] >= 0 && rooms[r][c] < 2147483647) { // @14
                        int step = rooms[r][c] + 1; // @15
                        for (int d = 0; d < 4; ++d) { // @16
                            int u = r + delta[d]; // @17
                            int v = c + delta[d + 1]; // @18
                            if (u >= 0 && u < m && v >= 0 && v < n && rooms[u][v] > step) { // @19
                                rooms[u][v] = step; // @20
                                changed = true; // @21
                            }
                        }
                    }
                }
            }
        }
        return rooms; // @28
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=6,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,-1,2147483647);

in.check(int(a[0].size()) <= 6,"列数过多。");
for(auto& row:a)for(int x:row)in.check(x<=0 || x==2147483647,"房间标记无效。");
return s.wallsAndGates(a);
