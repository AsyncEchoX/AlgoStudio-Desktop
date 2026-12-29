class Solution {
public:
    vector<int> maxSumOfThreeSubarrays(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        int m = n - k + 1; // @7
        vector<int> sum(m); // @8
        int value = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            value += nums[i]; // @11
            if (i >= k) { // @12
                value -= nums[i - k]; // @13
            }
            if (i >= k - 1) { // @15
                sum[i - k + 1] = value; // @16
            }
        }
        vector<vector<int>> dp(4, vector<int>(n + 1)); // @19
        for (int c = 1; c <= 3; ++c) { // @20
            int last = n - c * k; // @21
            for (int i = last; i >= 0; --i) { // @22
                dp[c][i] = sum[i] + dp[c - 1][i + k]; // @23
                if (i < last) { // @24
                    dp[c][i] = max(dp[c][i], dp[c][i + 1]); // @25
                }
            }
        }
        vector<int> ans(3); // @29
        int pos = 0; // @30
        int c = 3; // @31
        while (c > 0) { // @32
            int take = sum[pos] + dp[c - 1][pos + k]; // @33
            if (take == dp[c][pos]) { // @34
                ans[3 - c] = pos; // @35
                pos += k; // @36
                --c; // @37
            } else { // @38
                ++pos; // @39
            }
        }
        return ans; // @42
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),3,100);
for(int z:a) in.range(z,1,65535);
int b=in.range(in.num(),1,33);
in.check(3*b<=a.size(),"需要容纳三个窗口。");
return s.maxSumOfThreeSubarrays(a, b);
