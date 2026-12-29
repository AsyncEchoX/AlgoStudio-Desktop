class Solution {
public:
    int maximizeSweetness(const vector<int>& sweetness, int k) { // @5
        int n = int(sweetness.size()); // @6
        int groups = k + 1; // @7
        vector<int> prefix(n + 1); // @8
        vector<vector<int>> dp(groups + 1, vector<int>(n + 1)); // @9
        for (int i = 1; i <= n; ++i) { // @10
            prefix[i] = prefix[i - 1] + sweetness[i - 1]; // @11
            dp[1][i] = prefix[i]; // @12
        }
        for (int g = 2; g <= groups; ++g) { // @14
            for (int i = g; i <= n; ++i) { // @15
                for (int j = g - 1; j < i; ++j) { // @16
                    int last = prefix[i] - prefix[j]; // @17
                    int value = min(dp[g - 1][j], last); // @18
                    dp[g][i] = max(dp[g][i], value); // @19
                }
            }
        }
        return dp[groups][n]; // @23
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,16);
for(int z:a) in.range(z,1,100000);
int b=in.range(in.num(),0,15);
in.range(b,0,int(a.size())-1);
return s.maximizeSweetness(a, b);
