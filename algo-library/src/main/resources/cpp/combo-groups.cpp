class Solution {
public:
    vector<vector<int>> combinationSum2(vector<int>& nums, int target) { // @5
        sort(nums.begin(), nums.end()); // @6
        vector<int> path = vector<int>(); // @7
        vector<vector<int>> ans = vector<vector<int>>(); // @8
        dfs(nums, 0, target, path, ans); // @9
        return ans; // @10
    }

    void dfs(vector<int>& nums, int pos, int remain, vector<int>& path, vector<vector<int>>& ans) { // @13
        if (remain == 0) { // @14
            ans.push_back(path); // @15
            return; // @16
        }
        if (pos == int(nums.size()) || nums[pos] > remain) { // @18
            return; // @19
        }
        int end = pos + 1; // @21
        while (end < int(nums.size()) && nums[end] == nums[pos]) { // @22
            end += 1; // @23
        }
        int take = std::min(end - pos, remain / nums[pos]); // @25
        for (int i = 0; i < take; ++i) { // @26
            path.push_back(nums[pos]); // @27
        }
        for (int count = take; count > -1; --count) { // @29
            dfs(nums, end, remain - count * nums[pos], path, ans); // @30
            if (count > 0) { // @31
                path.pop_back(); // @32
            }
        }
        return; // @35
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 10, "nums 长度应在 0 到 10 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 100, "nums 每个值应在 1 至 100 之间。"s);
}
in.check(0 <= target && target <= 100, "target 取值为 0 至 100。"s);
return s.combinationSum2(nums, target);
