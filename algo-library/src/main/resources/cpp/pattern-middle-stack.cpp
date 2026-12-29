class Solution {
public:
    bool find132pattern(vector<int>& nums) { // @5
        vector<int> stack = vector<int>(); // @6
        long long middle = -2147483648LL; // @7
        for (int i = int(nums.size()) - 1; i > -1; --i) { // @8
            if (nums[i] < middle) { // @9
                return true; // @10
            }
            while (int(stack.size()) > 0 && stack.back() < nums[i]) { // @12
                middle = stack.back(); // @13
                stack.pop_back(); // @14
            }
            stack.push_back(nums[i]); // @16
        }
        return false; // @18
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.find132pattern(nums);
