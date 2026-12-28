class Solution {
public:
    int maximalSquare(vector<vector<char>>& a) { // @5
        int m = int(a.size()), n = m == 0 ? 0 : int(a[0].size()); // @6
        int best = 0; // @7
        vector<vector<int>> sum(m + 1, vector<int>(n + 1)); // @8
        for (int i = 1; i <= m; i++) { // @9
            for (int j = 1; j <= n; j++) { // @10
                int v = a[i - 1][j - 1] - '0'; // @11
                sum[i][j] = sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1] + v; // @12
            }
        }
        int lo = 1, hi = min(m, n); // @15
        while (lo <= hi) { // @16
            int k = lo + (hi - lo) / 2; // @17
            bool found = false; // @18
            for (int i = k; i <= m && !found; i++) { // @19
                for (int j = k; j <= n; j++) { // @20
                    int total = sum[i][j] - sum[i - k][j] - sum[i][j - k] + sum[i - k][j - k]; // @21
                    if (total == k * k) { // @22
                        found = true; // @23
                        break; // @24
                    }
                }
            }
            if (found) { // @28
                best = k; // @29
                lo = k + 1; // @30
            } else { // @31
                hi = k - 1; // @32
            }
        }
        return best * best; // @35
    }
};
%%
auto a=in.chars();
in.check(a.size()<=16,"最多 16 行");
for(auto& row:a) in.check(row.size()<=16 && all_of(row.begin(),row.end(),[](char x){ return x=='0'||x=='1'; }),"只接受 0 和 1");
return s.maximalSquare(a);
