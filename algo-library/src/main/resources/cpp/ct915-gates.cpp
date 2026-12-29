class Solution {
public:
    vector<vector<int>> wallsAndGates(vector<vector<int>>& rooms) { // @5
        int m = int(rooms.size()); // @6
        int n = int(rooms[0].size()); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        deque<int> q; // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                if (rooms[r][c] == 0) { // @12
                    q.push_back(r * n + c); // @13
                }
            }
        }
        while (!q.empty()) { // @17
            int id = q.front(); q.pop_front(); // @18
            int r = id / n; // @19
            int c = id % n; // @20
            for (int d = 0; d < 4; ++d) { // @21
                int u = r + delta[d]; // @22
                int v = c + delta[d + 1]; // @23
                if (u >= 0 && u < m && v >= 0 && v < n) { // @24
                    if (rooms[u][v] == 2147483647) { // @25
                        rooms[u][v] = rooms[r][c] + 1; // @26
                        q.push_back(u * n + v); // @27
                    }
                }
            }
        }
        return rooms; // @32
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=1 && int(a.size())<=6,"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,-1,2147483647);

in.check(int(a[0].size()) <= 6,"列数过多。");
for(auto& row:a)for(int x:row)in.check(x<=0 || x==2147483647,"房间标记无效。");
return s.wallsAndGates(a);
