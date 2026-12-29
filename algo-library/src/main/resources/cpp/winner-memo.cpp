class Solution {
public:
    bool predictTheWinner(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<vector<bool>> known = vector<vector<bool>>(n, vector<bool>(n)); // @7
        vector<vector<int>> memo = vector<vector<int>>(n, vector<int>(n)); // @8
        int result = score(nums, 0, n - 1, known, memo); // @9
        return result >= 0; // @10
    }

    int score(vector<int>& nums, int left, int right, vector<vector<bool>>& known, vector<vector<int>>& memo) { // @13
        if (left == right) { // @14
            return nums[left]; // @15
        }
        if (bool(known[left][right])) { // @17
            return memo[left][right]; // @18
        }
        int a = score(nums, left + 1, right, known, memo); // @20
        int b = score(nums, left, right - 1, known, memo); // @21
        memo[left][right] = std::max(nums[left] - a, nums[right] - b); // @22
        known[left][right] = true; // @23
        return memo[left][right]; // @24
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 20, "nums 长度应在 1 到 20 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 10000000, "nums 每个值应在 0 至 10000000 之间。"s);
}
return s.predictTheWinner(nums);
