class Solution {
public:
    vector<int> sortedSquares(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans = vector<int>(n); // @7
        int left = 0; // @8
        int right = n - 1; // @9
        for (int i = n - 1; i > -1; --i) { // @10
            int a = nums[left] * nums[left]; // @11
            int b = nums[right] * nums[right]; // @12
            if (a > b) { // @13
                ans[i] = a; // @14
                left += 1; // @15
            } else { // @16
                ans[i] = b; // @17
                right -= 1; // @18
            }
        }
        return ans; // @21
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
