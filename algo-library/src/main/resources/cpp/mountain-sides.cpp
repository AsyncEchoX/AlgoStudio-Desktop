class Solution {
public:
    int findInMountainArray(vector<int>& nums, int target) { // @5
        int left = 0; // @6
        int right = int(nums.size()) - 1; // @7
        while (left < right) { // @8
            int mid = (left + right) / 2; // @9
            if (nums[mid] < nums[mid + 1]) { // @10
                left = mid + 1; // @11
            } else { // @12
                right = mid; // @13
            }
        }
        int peak = left; // @16
        int first = find(nums, target, 0, peak + 1, true); // @17
        if (first >= 0) { // @18
            return first; // @19
        }
        int second = find(nums, target, peak + 1, int(nums.size()), false); // @21
        return second; // @22
    }

    int find(vector<int>& nums, int target, int left, int right, bool rising) { // @25
        while (left < right) { // @26
            int mid = (left + right) / 2; // @27
            int value = nums[mid]; // @28
            if (value == target) { // @29
                return mid; // @30
            }
            if ((value < target) == rising) { // @32
                left = mid + 1; // @33
            } else { // @34
                right = mid; // @35
            }
        }
        return -1; // @38
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(3 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 3 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。"s);
}
in.check(0 <= target && target <= 1000000000, "target 取值为 0 至 1000000000。"s);
int peakCheck = 1;
while (peakCheck < int(nums.size()) && nums[peakCheck - 1] < nums[peakCheck]) {
    peakCheck += 1;
}
in.check(1 < peakCheck && peakCheck < int(nums.size()), "峰值不能在端点。"s);
for (int jIn = peakCheck; jIn < int(nums.size()); ++jIn) {
    in.check(nums[jIn] < nums[jIn - 1], "越过峰值后必须严格下降。"s);
}
return s.findInMountainArray(nums, target);
