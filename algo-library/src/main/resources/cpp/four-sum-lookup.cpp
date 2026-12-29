class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) { // @5
        sort(nums.begin(), nums.end()); // @6
        int n = int(nums.size()); // @7
        unordered_map<int, int> last = unordered_map<int, int>(); // @8
        vector<vector<int>> ans = vector<vector<int>>(); // @9
        for (int i = 0; i < n; ++i) { // @10
            last[nums[i]] = i; // @11
        }
        for (int i = 0; i < n - 3; ++i) { // @13
            if (i > 0 && nums[i] == nums[i - 1]) { // @14
                continue; // @15
            }
            for (int j = i + 1; j < n - 2; ++j) { // @17
                if (j > i + 1 && nums[j] == nums[j - 1]) { // @18
                    continue; // @19
                }
                for (int k = j + 1; k < n - 1; ++k) { // @21
                    if (k > j + 1 && nums[k] == nums[k - 1]) { // @22
                        continue; // @23
                    }
                    long long need = static_cast<long long>(target) - nums[i] - nums[j] - nums[k]; // @25
                    if ((-1000000000 <= need && need <= 1000000000) && (last.contains(static_cast<int>(need)) ? last.at(static_cast<int>(need)) : -1) > k) { // @26
                        ans.push_back(vector<int>{nums[i], nums[j], nums[k], static_cast<int>(need)}); // @27
                    }
                }
            }
        }
        return ans; // @32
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
