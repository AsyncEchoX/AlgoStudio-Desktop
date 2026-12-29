class Solution {
public:
    int combinationSum4(const vector<int>& nums, int target) { // @5
        int n = int(nums.size()); // @6
        vector<int> dp(target + 1); // @7
        dp[0] = 1; // @8
        for (int s = 1; s <= target; ++s) { // @9
            for (int i = 0; i < n; ++i) { // @10
                int x = nums[i]; // @11
                if (x <= s) { // @12
                    dp[s] += dp[s - x]; // @13
                }
            }
        }
        return dp[target]; // @17
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,8);
for(int z:a) in.range(z,1,100);
int b=in.range(in.num(),1,25);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"候选数必须不同。");
return s.combinationSum4(a, b);
