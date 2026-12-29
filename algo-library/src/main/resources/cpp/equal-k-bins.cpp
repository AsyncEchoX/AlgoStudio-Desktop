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
        sort(nums.begin(), nums.end()); // @13
        vector<int> buckets = vector<int>(k); // @14
        bool possible = allocate(nums, int(nums.size()) - 1, buckets, total / k); // @15
        return possible; // @16
    }

    bool allocate(vector<int>& nums, int pos, vector<int>& buckets, int goal) { // @19
        if (pos < 0) { // @20
            return true; // @21
        }
        for (int i = 0; i < int(buckets.size()); ++i) { // @23
            if (buckets[i] + nums[pos] > goal) { // @24
                continue; // @25
            }
            buckets[i] += nums[pos]; // @27
            bool ok = allocate(nums, pos - 1, buckets, goal); // @28
            if (ok) { // @29
                return true; // @30
            }
            buckets[i] -= nums[pos]; // @32
            if (buckets[i] == 0) { // @33
                break; // @34
            }
        }
        return false; // @37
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
