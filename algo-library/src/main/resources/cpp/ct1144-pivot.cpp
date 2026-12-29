class Solution {
public:
    int stoneGameV(const vector<int>& stoneValue) { // @5
        int n = int(stoneValue.size()); // @6
        vector<int> sum(n + 1); // @7
        for (int i = 0; i < n; ++i) { // @8
            sum[i + 1] = sum[i] + stoneValue[i]; // @9
        }
        vector<vector<int>> left(n, vector<int>(n)); // @11
        vector<vector<int>> right(n, vector<int>(n)); // @12
        int ans = 0; // @13
        for (int l = n - 1; l >= 0; --l) { // @14
            left[l][l] = stoneValue[l]; // @15
            right[l][l] = stoneValue[l]; // @16
            int p = l - 1; // @17
            for (int r = l + 1; r < n; ++r) { // @18
                int value = sum[r + 1] - sum[l]; // @19
                while (p + 1 < r && 2 * (sum[p + 2] - sum[l]) <= value) { // @20
                    ++p; // @21
                }
                int score = 0; // @23
                if (p >= l) { // @24
                    score = left[l][p]; // @25
                }
                int q = p + 2; // @27
                if (2 * (sum[p + 1] - sum[l]) == value) { // @28
                    q = p + 1; // @29
                }
                if (q <= r) { // @31
                    score = max(score, right[q][r]); // @32
                }
                int gain = value + score; // @34
                left[l][r] = max(left[l][r - 1], gain); // @35
                right[l][r] = max(right[l + 1][r], gain); // @36
                ans = score; // @37
            }
        }
        return ans; // @40
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,40);
for(int z:a) in.range(z,1,1000000);
return s.stoneGameV(a);
