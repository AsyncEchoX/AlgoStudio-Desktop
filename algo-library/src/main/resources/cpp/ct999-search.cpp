class Solution {
public:
    int calculateMinimumHP(const vector<vector<int>>& dungeon) { // @5
        int m = int(dungeon.size()); // @6
        int n = int(dungeon[0].size()); // @7
        int lo = 1; // @8
        int hi = 1 + (m + n - 1) * 1000; // @9
        while (lo < hi) { // @10
            int mid = (lo + hi) / 2; // @11
            vector<int> hp(n + 1); // @12
            hp[1] = mid; // @13
            for (int i = 0; i < m; ++i) { // @14
                for (int j = 1; j <= n; ++j) { // @15
                    int prev = max(hp[j], hp[j - 1]); // @16
                    if (prev > 0) { // @17
                        hp[j] = max(0, prev + dungeon[i][j - 1]); // @18
                    }
                }
            }
            if (hp[n] > 0) { // @22
                hi = mid; // @23
            } else { // @24
                lo = mid + 1; // @25
            }
        }
        return lo; // @28
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,12);
in.range(int(a[0].size()),1,12);
for(const auto& row:a) for(int v:row) in.range(v,-1000,1000);
return s.calculateMinimumHP(a);
