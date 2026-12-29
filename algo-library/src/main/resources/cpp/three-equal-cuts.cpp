class Solution {
public:
    bool canThreePartsEqualSum(vector<int>& nums) { // @5
        int total = 0; // @6
        for (int value : nums) { // @7
            total += value; // @8
        }
        if (int(nums.size()) < 3 || total % 3 != 0) { // @10
            return false; // @11
        }
        int target = total / 3; // @13
        int parts = 0; // @14
        int current = 0; // @15
        for (int i = 0; i < int(nums.size()) - 1; ++i) { // @16
            current += nums[i]; // @17
            if (current == target) { // @18
                parts += 1; // @19
                current = 0; // @20
                if (parts == 2) { // @21
                    return true; // @22
                }
            }
        }
        return false; // @26
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 60, "nums 长度应在 0 到 60 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.canThreePartsEqualSum(nums);
