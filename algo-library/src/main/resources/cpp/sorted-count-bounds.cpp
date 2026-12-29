class Solution {
public:
    int search(vector<int>& nums, int target) { // @5
        int left = boundary(nums, target, false); // @6
        int right = boundary(nums, target, true); // @7
        return right - left; // @8
    }

    int boundary(vector<int>& nums, int target, bool upper) { // @11
        int low = 0; // @12
        int high = int(nums.size()); // @13
        while (low < high) { // @14
            int mid = low + (high - low) / 2; // @15
            if (nums[mid] < target || upper && nums[mid] == target) { // @16
                low = mid + 1; // @17
            } else { // @18
                high = mid; // @19
            }
        }
        return low; // @22
    }
};
%%
auto nums = in.ints();
auto target = in.num();
in.check(int(nums.size()) <= 80, "数组最多 80 项。"s);
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] <= nums[z], "输入需要非递减。"s);
}
return s.search(nums, target);
