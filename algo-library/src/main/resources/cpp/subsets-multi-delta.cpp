class Solution {
public:
    vector<vector<int>> subsetsWithDup(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        vector<vector<int>> result = vector<vector<int>>(); // @7
        result.push_back(vector<int>()); // @8
        int previous = 0; // @9
        for (int i = 0; i < int(nums.size()); ++i) { // @10
            int size = int(result.size()); // @11
            int start = i > 0 && nums[i] == nums[i - 1] ? previous : 0; // @12
            for (int j = start; j < size; ++j) { // @13
                vector<int> subset = result[j]; // @14
                subset.push_back(nums[i]); // @15
                result.push_back(subset); // @16
            }
            previous = size; // @18
        }
        return result; // @20
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 8, "nums 长度应在 0 到 8 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.subsetsWithDup(nums);
