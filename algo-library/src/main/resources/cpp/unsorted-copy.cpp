class Solution {
public:
    int findUnsortedSubarray(vector<int>& nums) { // @5
        vector<int> ordered = nums; // @6
        sort(ordered.begin(), ordered.end()); // @7
        int left = 0; // @8
        int right = int(nums.size()) - 1; // @9
        while (left <= right && nums[left] == ordered[left]) { // @10
            left += 1; // @11
        }
        while (right >= left && nums[right] == ordered[right]) { // @13
            right -= 1; // @14
        }
        int length = right - left + 1; // @16
        return length; // @17
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.findUnsortedSubarray(nums);
