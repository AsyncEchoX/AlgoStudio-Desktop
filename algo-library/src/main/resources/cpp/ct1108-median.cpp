class Solution {
public:
    int minTotalDistance(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int total = 0; // @8
        vector<int> rows; // @9
        for (int r = 0; r < m; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                if (grid[r][c] == 1) { // @12
                    rows.push_back(r); // @13
                }
            }
        }
        vector<int> cols; // @17
        for (int c = 0; c < n; ++c) { // @18
            for (int r = 0; r < m; ++r) { // @19
                if (grid[r][c] == 1) { // @20
                    cols.push_back(c); // @21
                }
            }
        }
        int size = int(rows.size()); // @25
        int pairs = size / 2; // @26
        for (int i = 0; i < pairs; ++i) { // @27
            int j = size - 1 - i; // @28
            total += rows[j] - rows[i]; // @29
            total += cols[j] - cols[i]; // @30
        }
        return total; // @32
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
bool ok=false;for(auto& row:a)for(int v:row)if(v)ok=true;in.check(ok,"缺少居民。");
return s.minTotalDistance(a);
