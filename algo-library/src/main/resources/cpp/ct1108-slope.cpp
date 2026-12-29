class Solution {
public:
    int minTotalDistance(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int total = 0; // @8
        vector<int> row(m); // @9
        vector<int> col(n); // @10
        int people = 0; // @11
        for (int r = 0; r < m; ++r) { // @12
            for (int c = 0; c < n; ++c) { // @13
                row[r] += grid[r][c]; // @14
                col[c] += grid[r][c]; // @15
                people += grid[r][c]; // @16
            }
        }
        for (int d = 0; d < 2; ++d) { // @19
            const auto& counts = d == 0 ? row : col; // @20
            int size = int(counts.size()); // @21
            int cost = 0; // @22
            for (int i = 0; i < size; ++i) { // @23
                cost += i * counts[i]; // @24
            }
            int best = cost; // @26
            int left = 0; // @27
            for (int i = 1; i < size; ++i) { // @28
                left += counts[i - 1]; // @29
                cost += left - (people - left); // @30
                best = min(best, cost); // @31
            }
            total += best; // @33
        }
        return total; // @35
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, 0, 1);
bool ok=false;for(auto& row:a)for(int v:row)if(v)ok=true;in.check(ok,"缺少居民。");
return s.minTotalDistance(a);
