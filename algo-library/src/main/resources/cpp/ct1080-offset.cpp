class Solution {
public:
    int largestOverlap(vector<vector<int>>& a, vector<vector<int>>& b) { // @5
        int n = int(a.size()); // @6
        int best = 0; // @7
        vector<int> src; // @8
        vector<int> dst; // @9
        for (int r = 0; r < n; ++r) { // @10
            for (int c = 0; c < n; ++c) { // @11
                if (a[r][c] == 1) { // @12
                    src.push_back(r * n + c); // @13
                }
                if (b[r][c] == 1) { // @15
                    dst.push_back(r * n + c); // @16
                }
            }
        }
        int width = 2 * n - 1; // @20
        vector<vector<int>> count(width, vector<int>(width)); // @21
        for (int p : src) { // @22
            for (int q : dst) { // @23
                int dr = q / n - p / n + n - 1; // @24
                int dc = q % n - p % n + n - 1; // @25
                count[dr][dc] += 1; // @26
                best = max(best, count[dr][dc]); // @27
            }
        }
        return best; // @30
    }
};
%%
auto a=in.grid(),b=in.grid();
in.check(int(a.size()) >= 1 && int(a.size()) <= 6 && int(b.size()) == int(a.size()) && int(a[0].size()) == int(a.size()) && int(b[0].size()) == int(a.size()),"需要同尺寸的方阵。");
for(const auto& g:{a,b})for(auto& row:g)for(int x:row)in.range(x,0,1);


return s.largestOverlap(a,b);
