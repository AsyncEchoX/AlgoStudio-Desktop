class Solution {
public:
    int search(vector<int>& nums, int target) { // @5
        int splitAt = int(nums.size()); // @6
        for (int i = 1; i < int(nums.size()); ++i) { // @7
            if (nums[i] < nums[i - 1]) { // @8
                splitAt = i; // @9
                break; // @10
            }
        }
        int first = lowerSearch(nums, 0, splitAt, target); // @13
        if (first >= 0) { // @14
            return first; // @15
        }
        int second = lowerSearch(nums, splitAt, int(nums.size()), target); // @17
        return second; // @18
    }

    int lowerSearch(vector<int>& nums, int start, int end, int target) { // @21
        int low = start; // @22
        int high = end; // @23
        while (low < high) { // @24
            int mid = (low + high) / 2; // @25
            if (nums[mid] < target) { // @26
                low = mid + 1; // @27
            } else { // @28
                high = mid; // @29
            }
        }
        return low < end && nums[low] == target ? low : -1; // @32
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 80, "nums 长度应在 0 到 80 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
int drops = 0;
for (int iIn = 0; iIn < int(nums.size()); ++iIn) {
    if (nums[iIn] > nums[(iIn + 1) % int(nums.size())]) {
        drops += 1;
    }
}
in.check(drops <= 1, "数组必须由非递减序列循环旋转而成。"s);
return s.search(nums, target);
