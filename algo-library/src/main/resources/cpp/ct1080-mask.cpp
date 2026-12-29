class Solution {
public:
    int largestOverlap(vector<vector<int>>& a, vector<vector<int>>& b) { // @5
        int n = int(a.size()); // @6
        int best = 0; // @7
        vector<int> left(n); // @8
        vector<int> right(n); // @9
        for (int r = 0; r < n; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                if (a[r][c] == 1) { // @12
                    left[r] |= 1 << c; // @13
                }
                if (b[r][c] == 1) { // @15
                    right[r] |= 1 << c; // @16
                }
            }
        }
        for (int dy = 1 - n; dy < n; ++dy) { // @20
            for (int dx = 1 - n; dx < n; ++dx) { // @21
                int total = 0; // @22
                for (int r = 0; r < n; ++r) { // @23
                    int target = r + dy; // @24
                    if (target >= 0 && target < n) { // @25
                        int shifted = dx >= 0 ? left[r] << dx : left[r] >> (-dx); // @26
                        int both = shifted & right[target]; // @27
                        total += popcount(unsigned(both)); // @28
                    }
                }
                best = max(best, total); // @31
            }
        }
        return best; // @34
    }
};
%%
auto a=in.grid(),b=in.grid();
in.check(int(a.size()) >= 1 && int(a.size()) <= 6 && int(b.size()) == int(a.size()) && int(a[0].size()) == int(a.size()) && int(b[0].size()) == int(a.size()),"需要同尺寸的方阵。");
for(const auto& g:{a,b})for(auto& row:g)for(int x:row)in.range(x,0,1);


return s.largestOverlap(a,b);
