class Solution {
public:
    vector<vector<int>> transpose(vector<vector<int>>& grid) { // @5
        int m = int(grid.size()); // @6
        int n = int(grid[0].size()); // @7
        vector<vector<int>> out(n, vector<int>(m)); // @8
        int size = m * n; // @9
        vector<int> flat(size); // @10
        for (int i = 0; i < size; ++i) { // @11
            flat[i] = grid[i / n][i % n]; // @12
        }
        vector<int> used(size); // @14
        for (int start = 0; start < size; ++start) { // @15
            if (used[start] == 0) { // @16
                int pos = start; // @17
                int carry = flat[pos]; // @18
                while (used[pos] == 0) { // @19
                    int dest = (pos % n) * m + pos / n; // @20
                    int old = flat[dest]; // @21
                    flat[dest] = carry; // @22
                    used[pos] = 1; // @23
                    carry = old; // @24
                    pos = dest; // @25
                }
            }
        }
        for (int i = 0; i < size; ++i) { // @29
            out[i / m][i % m] = flat[i]; // @30
        }
        return out; // @32
    }
};
%%
auto a = in.grid();
in.check(!a.empty() && a.size() <= 8 && a[0].size() <= 8, "网格尺寸无效。");
for (const auto& row : a) for (int x : row) in.range(x, -2147483648, 2147483647);
return s.transpose(a);
