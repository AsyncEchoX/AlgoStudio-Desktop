class Solution {
public:
    vector<vector<int>> combinationSum2(vector<int>& nums, int target) { // @5
        sort(nums.begin(), nums.end()); // @6
        vector<int> path = vector<int>(); // @7
        vector<vector<int>> ans = vector<vector<int>>(); // @8
        choose(nums, 0, target, path, ans); // @9
        return ans; // @10
    }

    void choose(vector<int>& nums, int start, int remain, vector<int>& path, vector<vector<int>>& ans) { // @13
        if (remain == 0) { // @14
            ans.push_back(path); // @15
            return; // @16
        }
        for (int i = start; i < int(nums.size()); ++i) { // @18
            if (nums[i] > remain) { // @19
                break; // @20
            }
            if (i > start && nums[i] == nums[i - 1]) { // @22
                continue; // @23
            }
            path.push_back(nums[i]); // @25
            choose(nums, i + 1, remain - nums[i], path, ans); // @26
            path.pop_back(); // @27
        }
        return; // @29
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
