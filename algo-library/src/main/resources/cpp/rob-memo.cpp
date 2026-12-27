class Solution {
public:
    int rob(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> memo(n + 1, -1); // @7,8 用 −1 区分还没求出的前缀与合法的 0 金额
        memo[0] = 0; // @9
        if (n > 0) { // @10
            memo[1] = nums[0]; // @11
        }
        int answer = dfs(nums, n, memo); // @13
        return answer; // @14
    }
private:
    int dfs(const vector<int>& a, int i, vector<int>& memo) { // @17 同一份缓存由所有递归层共享
        if (memo[i] >= 0) { // @18
            return memo[i]; // @19
        }
        int take = dfs(a, i - 2, memo) + a[i - 1]; // @21
        int skip = dfs(a, i - 1, memo); // @22
        memo[i] = max(take, skip); // @23
        return memo[i]; // @24
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 80, "请输入 0～80 个整数");
for (int x : a) in.range(x, 0, 10000000);
return s.rob(a);
