class Solution {
public:
    bool canPartitionKSubsets(vector<int>& nums, int k) { // @5
        int total = 0; // @6
        for (int x : nums) { // @7
            total += x; // @8
        }
        if (total % k != 0) { // @10
            return false; // @11
        }
        int goal = total / k; // @13
        vector<bool> failed = vector<bool>(1 << int(nums.size())); // @14
        bool success = fillGroup(nums, goal, 0, 0, failed); // @15
        return success; // @16
    }

    bool fillGroup(vector<int>& nums, int goal, int mask, int used, vector<bool>& failed) { // @19
        if (mask == int(failed.size()) - 1) { // @20
            return true; // @21
        }
        if (bool(failed[mask])) { // @23
            return false; // @24
        }
        for (int i = 0; i < int(nums.size()); ++i) { // @26
            int bit = 1 << i; // @27
            bool unavailable = (mask & bit) != 0 || used + nums[i] > goal; // @28
            if (unavailable) { // @29
                continue; // @30
            }
            int after = (used + nums[i]) % goal; // @32
            bool ok = fillGroup(nums, goal, mask | bit, after, failed); // @33
            if (ok) { // @34
                return true; // @35
            }
        }
        failed[mask] = true; // @38
        return false; // @39
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 9, "nums 长度应在 1 到 9 之间。"s);
for (int item : nums) {
    in.check(1 <= item && item <= 10000, "nums 每个值应在 1 至 10000 之间。"s);
}
in.check(1 <= k && k <= int(nums.size()), "子集个数应介于 1 与元素总数之间。"s);
return s.canPartitionKSubsets(nums, k);
