class Solution {
public:
    int search(vector<int>& nums, int target) { // @5
        int left = 0; // @6
        int right = int(nums.size()); // @7
        int best = -1; // @8
        while (left < right) { // @9
            if (nums[left] == target) { // @10
                return left; // @11
            }
            int mid = left + (right - left) / 2; // @13
            if (nums[mid] == target) { // @14
                best = mid; // @15
                right = mid; // @16
                continue; // @17
            }
            if (nums[left] == nums[mid]) { // @19
                left += 1; // @20
                continue; // @21
            }
            if (nums[left] < nums[mid]) { // @23
                if (nums[left] < target && target < nums[mid]) { // @24
                    right = mid; // @25
                } else { // @26
                    left = mid + 1; // @27
                }
            } else { // @29
                if (nums[mid] < target && target <= nums[right - 1]) { // @30
                    left = mid + 1; // @31
                } else { // @32
                    right = mid; // @33
                }
            }
        }
        return best; // @37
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
