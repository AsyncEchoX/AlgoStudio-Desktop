class Solution {
public:
    int minimumIncompatibility(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        int width = n / k; // @7
        int size = 1 << n; // @8
        int full = size - 1; // @9
        vector<vector<int>> dp(size, vector<int>(n)); // @10
        for (int mask = 0; mask < size; ++mask) { // @11
            for (int j = 0; j < n; ++j) { // @12
                dp[mask][j] = 1000; // @13
            }
        }
        for (int i = 0; i < n; ++i) { // @16
            dp[1 << i][i] = 0; // @17
        }
        for (int mask = 1; mask < full; ++mask) { // @19
            bool fresh = __builtin_popcount(mask) % width == 0; // @20
            for (int j = 0; j < n; ++j) { // @21
                if (dp[mask][j] < 1000) { // @22
                    for (int i = 0; i < n; ++i) { // @23
                        if ((mask & (1 << i)) == 0 && (fresh || nums[i] > nums[j])) { // @24
                            int add = 0; // @25
                            if (fresh == false) { // @26
                                add = nums[i] - nums[j]; // @27
                            }
                            int next = mask | (1 << i); // @29
                            if (dp[mask][j] + add < dp[next][i]) { // @30
                                dp[next][i] = dp[mask][j] + add; // @31
                            }
                        }
                    }
                }
            }
        }
        int ans = 1000; // @38
        for (int i = 0; i < n; ++i) { // @39
            ans = min(ans, dp[full][i]); // @40
        }
        if (ans == 1000) { // @42
            return -1; // @43
        }
        return ans; // @45
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,10);
for(int z:a) in.range(z,1,10);
int b=in.range(in.num(),1,10);
in.check(a.size()%b==0,"分组必须等大。"); for(int x:a) in.range(x,1,int(a.size()));
return s.minimumIncompatibility(a, b);
