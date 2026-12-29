class Solution {
public:
    vector<int> nextGreaterElements(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans = vector<int>(n); // @7
        fill(ans.begin(), ans.end(), -1); // @8
        for (int i = 0; i < n; ++i) { // @9
            for (int step = 1; step < n; ++step) { // @10
                int j = (i + step) % n; // @11
                if (nums[j] > nums[i]) { // @12
                    ans[i] = nums[j]; // @13
                    break; // @14
                }
            }
        }
        return ans; // @18
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.nextGreaterElements(nums);
