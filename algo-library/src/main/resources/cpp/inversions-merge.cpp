class Solution {
public:
    int reversePairs(vector<int>& nums) { // @5
        vector<int> buffer = vector<int>(int(nums.size())); // @6
        int total = count(nums, buffer, 0, int(nums.size())); // @7
        return total; // @8
    }

    int count(vector<int>& nums, vector<int>& buffer, int left, int right) { // @11
        if (right - left <= 1) { // @12
            return 0; // @13
        }
        int mid = (left + right) / 2; // @15
        int total = count(nums, buffer, left, mid); // @16
        total += count(nums, buffer, mid, right); // @17
        int i = left; // @18
        int j = mid; // @19
        for (int k = left; k < right; ++k) { // @20
            if (i < mid && (j == right || nums[i] <= nums[j])) { // @21
                buffer[k] = nums[i]; // @22
                i += 1; // @23
            } else { // @24
                total += mid - i; // @25
                buffer[k] = nums[j]; // @26
                j += 1; // @27
            }
        }
        for (int k = left; k < right; ++k) { // @30
            nums[k] = buffer[k]; // @31
        }
        return total; // @33
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.reversePairs(nums);
