class Solution {
public:
    int rob(const vector<int>& nums) { // @5 只读引用传入所有房屋的金额
        int n = int(nums.size()); // @6 房屋总数
        vector<int> dp(n + 1, 0); // @7 为长度为 0 到 n 的前缀各留一格
        dp[0] = 0; // @8
        if (n > 0) { // @9
            dp[1] = dp[0] + nums[0]; // @10
        }
        for (int i = 2; i <= n; ++i) { // @12
            int take = dp[i - 2] + nums[i - 1]; // @13
            int skip = dp[i - 1]; // @14
            dp[i] = max(take, skip); // @15
        }
        vector<int> picked; // @17 额外练习，从最后一格恢复一组最优下标
        int i = n; // @18
        while (i > 0) { // @19
            if (dp[i] == dp[i - 1]) { // @20
                --i; // @21
            } else { // @22
                picked.push_back(i - 1); // @23 记下选中房屋的零基下标
                i = max(0, i - 2); // @24
            }
        }
        reverse(picked.begin(), picked.end()); // @27 逆向回溯的结果需要翻转为升序
        return dp[n]; // @28
    }
};
%%
auto nums = in.ints();
in.check(nums.size() <= 80, "最多演示 80 间房");
for (int x : nums) in.range(x, 0, 10000000);
return s.rob(nums);
