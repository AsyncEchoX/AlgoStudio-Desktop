class Solution {
public:
    int triangleNumber(vector<int>& nums) { // @5
        sort(nums.begin(), nums.end()); // @6
        int count = 0; // @7
        for (int k = int(nums.size()) - 1; k > 1; --k) { // @8
            int left = 0; // @9
            int right = k - 1; // @10
            while (left < right) { // @11
                if (nums[left] + nums[right] > nums[k]) { // @12
                    count += right - left; // @13
                    right -= 1; // @14
                } else { // @15
                    left += 1; // @16
                }
            }
        }
        return count; // @20
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 32, "nums 长度应在 0 到 32 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 100000, "nums 每个值应在 0 至 100000 之间。"s);
}
return s.triangleNumber(nums);
