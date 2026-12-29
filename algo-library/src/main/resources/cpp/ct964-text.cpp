class Solution {
public:
    string largestNumber(const vector<int>& cost, int target) { // @5
        string digits = "123456789"; // @6
        vector<string> dp(target + 1); // @7
        fill(dp.begin(), dp.end(), ""); // @8
        for (int b = 1; b <= target; ++b) { // @9
            for (int j = 0; j < 9; ++j) { // @10
                int prev = b - cost[j]; // @11
                if (prev == 0 || (prev > 0 && !dp[prev].empty())) { // @12
                    string candidate = dp[prev] + digits[j]; // @13
                    bool longer = int(candidate.size()) > int(dp[b].size()); // @14
                    bool greater = candidate.size() == dp[b].size() && candidate > dp[b]; // @15
                    if (longer || greater) { // @16
                        dp[b] = candidate; // @17
                    }
                }
            }
        }
        if (dp[target].empty()) { // @22
            return "0"; // @23
        }
        return dp[target]; // @25
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),9,9);
for(int z:a) in.range(z,1,5000);
int b=in.range(in.num(),1,160);
return s.largestNumber(a, b);
