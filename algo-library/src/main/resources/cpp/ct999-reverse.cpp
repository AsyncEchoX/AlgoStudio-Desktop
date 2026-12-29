class Solution {
public:
    int calculateMinimumHP(const vector<vector<int>>& dungeon) { // @5
        int m = int(dungeon.size()); // @6
        int n = int(dungeon[0].size()); // @7
        vector<int> need(n + 1); // @8
        for (int j = 0; j <= n; ++j) { // @9
            need[j] = 1000000; // @10
        }
        need[n - 1] = 1; // @12
        for (int i = m - 1; i >= 0; --i) { // @13
            for (int j = n - 1; j >= 0; --j) { // @14
                int after = min(need[j], need[j + 1]); // @15
                int before = after - dungeon[i][j]; // @16
                need[j] = max(1, before); // @17
            }
        }
        return need[0]; // @20
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,12);
in.range(int(a[0].size()),1,12);
for(const auto& row:a) for(int v:row) in.range(v,-1000,1000);
return s.calculateMinimumHP(a);
