class Solution {
public:
    vector<vector<int>> subsetsWithDup(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        vector<vector<int>> result = vector<vector<int>>(); // @7
        vector<int> path = vector<int>(); // @8
        collect(nums, int(nums.size()), path, result); // @9
        return result; // @10
    }

    void collect(vector<int>& nums, int end, vector<int>& path, vector<vector<int>>& result) { // @13
        if (end == 0) { // @14
            vector<int> subset = path; // @15
            reverse(subset.begin(), subset.end()); // @16
            result.push_back(subset); // @17
            return; // @18
        }
        int start = end - 1; // @20
        while (start > 0 && nums[start - 1] == nums[end - 1]) { // @21
            start -= 1; // @22
        }
        int count = end - start; // @24
        collect(nums, start, path, result); // @25
        for (int k = 0; k < count; ++k) { // @26
            path.push_back(nums[start]); // @27
            collect(nums, start, path, result); // @28
        }
        for (int k = 0; k < count; ++k) { // @30
            path.pop_back(); // @31
        }
        return; // @33
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 8, "nums 长度应在 0 到 8 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.subsetsWithDup(nums);
