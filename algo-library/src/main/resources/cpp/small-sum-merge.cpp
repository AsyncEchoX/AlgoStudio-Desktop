class Solution {
public:
    long long smallSum(vector<int>& nums) { // @5
        vector<int> temp = vector<int>(int(nums.size())); // @6
        long long total = divide(nums, temp, 0, int(nums.size())); // @7
        return total; // @8
    }

    long long divide(vector<int>& nums, vector<int>& temp, int left, int right) { // @11
        if (right - left < 2) { // @12
            return 0LL; // @13
        }
        int mid = (left + right) / 2; // @15
        long long first = divide(nums, temp, left, mid); // @16
        long long second = divide(nums, temp, mid, right); // @17
        long long total = first + second; // @18
        int i = left; // @19
        int j = mid; // @20
        for (int pos = left; pos < right; ++pos) { // @21
            if (i < mid && (j == right || nums[i] < nums[j])) { // @22
                total += static_cast<long long>(nums[i]) * (right - j); // @23
                temp[pos] = nums[i]; // @24
                i += 1; // @25
            } else { // @26
                temp[pos] = nums[j]; // @27
                j += 1; // @28
            }
        }
        for (int pos = left; pos < right; ++pos) { // @31
            nums[pos] = temp[pos]; // @32
        }
        return total; // @34
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 36, "nums 长度应在 0 到 36 之间。"s);
for (int item : nums) {
    in.check(-2000000000 <= item && item <= 2000000000, "nums 每个值应在 -2000000000 至 2000000000 之间。"s);
}
return s.smallSum(nums);
