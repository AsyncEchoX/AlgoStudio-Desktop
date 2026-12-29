class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) { // @5
        sort(nums.begin(), nums.end()); // @6
        int n = int(nums.size()); // @7
        vector<vector<int>> ans = vector<vector<int>>(); // @8
        for (int i = 0; i < n - 3; ++i) { // @9
            if (i > 0 && nums[i] == nums[i - 1]) { // @10
                continue; // @11
            }
            for (int j = i + 1; j < n - 2; ++j) { // @13
                if (j > i + 1 && nums[j] == nums[j - 1]) { // @14
                    continue; // @15
                }
                int left = j + 1; // @17
                int right = n - 1; // @18
                while (left < right) { // @19
                    long long total = static_cast<long long>(nums[i]) + nums[j] + nums[left] + nums[right]; // @20
                    if (total < target) { // @21
                        left += 1; // @22
                        continue; // @23
                    }
                    if (total > target) { // @25
                        right -= 1; // @26
                        continue; // @27
                    }
                    ans.push_back(vector<int>{nums[i], nums[j], nums[left], nums[right]}); // @29
                    int x = nums[left]; // @30
                    int y = nums[right]; // @31
                    while (left < right && nums[left] == x) { // @32
                        left += 1; // @33
                    }
                    while (left < right && nums[right] == y) { // @35
                        right -= 1; // @36
                    }
                }
            }
        }
        return ans; // @41
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 16, "nums 长度应在 0 到 16 之间。"s);
for (int item : nums) {
    in.check(-1000000000 <= item && item <= 1000000000, "nums 每个值应在 -1000000000 至 1000000000 之间。"s);
}
in.check(-1000000000 <= target && target <= 1000000000, "target 取值为 -1000000000 至 1000000000。"s);
return s.fourSum(nums, target);
