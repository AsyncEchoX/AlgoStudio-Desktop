class Solution {
public:
    vector<int> nextGreaterElements(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> ans = vector<int>(n); // @7
        fill(ans.begin(), ans.end(), -1); // @8
        vector<int> stack = vector<int>(); // @9
        for (int step = 0; step < 2 * n; ++step) { // @10
            int i = step % n; // @11
            while (int(stack.size()) > 0 && nums[stack.back()] < nums[i]) { // @12
                int pos = stack.back(); // @13
                stack.pop_back(); // @14
                ans[pos] = nums[i]; // @15
            }
            if (step < n) { // @17
                stack.push_back(i); // @18
            }
        }
        return ans; // @21
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.nextGreaterElements(nums);
