class Solution {
public:
    vector<int> sortedSquares(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans = vector<int>(n); // @7
        int right = 0; // @8
        while (right < n && nums[right] < 0) { // @9
            right += 1; // @10
        }
        int left = right - 1; // @12
        for (int i = 0; i < n; ++i) { // @13
            if (right == n || left >= 0 && -nums[left] <= nums[right]) { // @14
                ans[i] = nums[left] * nums[left]; // @15
                left -= 1; // @16
            } else { // @17
                ans[i] = nums[right] * nums[right]; // @18
                right += 1; // @19
            }
        }
        return ans; // @22
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-46340 <= item && item <= 46340, "nums 每个值应在 -46340 至 46340 之间。"s);
}
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] <= nums[z], "输入需要非递减。"s);
}
return s.sortedSquares(nums);
