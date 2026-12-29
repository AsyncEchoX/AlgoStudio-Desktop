class Solution {
public:
    int findMin(vector<int>& nums) { // @5
        int left = 0; // @6
        int right = int(nums.size()) - 1; // @7
        while (left < right) { // @8
            int mid = (left + right) / 2; // @9
            if (nums[mid] > nums[right]) { // @10
                left = mid + 1; // @11
            } else { // @12
                right = mid; // @13
            }
        }
        return nums[left]; // @16
    }
};
%%
auto nums = in.ints();
in.check(int(nums.size()) > 0, "数组不能为空。"s);
return s.findMin(nums);
