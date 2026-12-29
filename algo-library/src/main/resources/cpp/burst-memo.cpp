class Solution {
public:
    int maxCoins(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = vector<int>(n + 2); // @7
        a[0] = 1; // @8
        a[n + 1] = 1; // @9
        for (int i = 0; i < n; ++i) { // @10
            a[i + 1] = nums[i]; // @11
        }
        vector<vector<int>> memo = vector<vector<int>>(n + 2, vector<int>(n + 2)); // @13
        for (int i = 0; i < n + 2; ++i) { // @14
            fill(memo[i].begin(), memo[i].end(), -1); // @15
        }
        int best = solveRange(a, 0, n + 1, memo); // @17
        return best; // @18
    }

    int solveRange(vector<int>& a, int left, int right, vector<vector<int>>& memo) { // @21
        if (left + 1 >= right) { // @22
            return 0; // @23
        }
        if (memo[left][right] >= 0) { // @25
            return memo[left][right]; // @26
        }
        int best = 0; // @28
        for (int last = left + 1; last < right; ++last) { // @29
            int before = solveRange(a, left, last, memo); // @30
            int after = solveRange(a, last, right, memo); // @31
            best = std::max(best, before + after + a[left] * a[last] * a[right]); // @32
        }
        memo[left][right] = best; // @34
        return best; // @35
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 13, "nums 长度应在 0 到 13 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 100, "nums 每个值应在 0 至 100 之间。"s);
}
return s.maxCoins(nums);
