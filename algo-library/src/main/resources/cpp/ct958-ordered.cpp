class Solution {
public:
    optional<int> maxSumSubmatrix(vector<vector<int>>& grid, int k) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        int best = -1000000; // @8
        for (int top = 0; top < m; ++top) { // @9
            vector<int> cols(n); // @10
            for (int bottom = top; bottom < m; ++bottom) { // @11
                for (int j = 0; j < n; ++j) { // @12
                    cols[j] += grid[bottom][j]; // @13
                }
                set<int> seen; // @15
                seen.insert(0); // @16
                int sum = 0; // @17
                for (int r = 0; r < n; ++r) { // @18
                    sum += cols[r]; // @19
                    int limit = sum - k; // @20
                    auto prev = seen.lower_bound(limit); // @21
                    if (prev != seen.end()) { // @22
                        int candidate = sum - *prev; // @23
                        best = max(best, candidate); // @24
                    }
                    seen.insert(sum); // @26
                }
            }
        }
        if (best == -1000000) { // @30
            return nullopt; // @31
        }
        return best; // @33
    }
};
%%
auto a=in.grid();
in.check(int(a.size()) > 0 && int(a.size()) <= 6 && int(a[0].size()) <= 6,"矩阵尺寸无效。");
for(auto& row:a)for(int x:row)in.range(x,-100,100);

int k=in.range(in.num(),-100000,100000);
auto result=s.maxSumSubmatrix(a,k);return result.has_value()?to_string(result.value()):string("null");
