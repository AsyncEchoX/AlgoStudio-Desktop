class Solution {
public:
    vector<int> findClosestElements(vector<int>& nums, int k, int x) { // @5
        int left = 0; // @6
        int right = int(nums.size()) - k; // @7
        while (left < right) { // @8
            int mid = (left + right) / 2; // @9
            if (x - nums[mid] > nums[mid + k] - x) { // @10
                left = mid + 1; // @11
            } else { // @12
                right = mid; // @13
            }
        }
        vector<int> answer = vector<int>(); // @16
        for (int i = left; i < left + k; ++i) { // @17
            answer.push_back(nums[i]); // @18
        }
        return answer; // @20
    }
};
%%
auto nums = in.ints();
auto k = in.num();
auto x = in.num();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 80, "nums 长度应在 1 到 80 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
for (int z = 1; z < int(nums.size()); ++z) {
    in.check(nums[z - 1] <= nums[z], "输入需要非递减。"s);
}
in.check(1 <= k && k <= int(nums.size()), "k 需要位于 1 和数组长度之间。"s);
in.check(-1000000 <= x && x <= 1000000, "x 取值为 -1000000 至 1000000。"s);
return s.findClosestElements(nums, k, x);
