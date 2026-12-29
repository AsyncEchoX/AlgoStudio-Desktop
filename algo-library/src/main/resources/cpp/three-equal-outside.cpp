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
        int left = 0; // @14
        int right = int(nums.size()) - 1; // @15
        int first = nums[left]; // @16
        int last = nums[right]; // @17
        while (left + 1 < right && first != target) { // @18
            left += 1; // @19
            first += nums[left]; // @20
        }
        while (left + 1 < right && last != target) { // @22
            right -= 1; // @23
            last += nums[right]; // @24
        }
        return left + 1 < right && first == target && last == target; // @26
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 60, "nums 长度应在 0 到 60 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.canThreePartsEqualSum(nums);
