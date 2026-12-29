class Solution {
public:
    long long maxMinProduct(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<long long> prefix = vector<long long>(n + 1); // @7
        for (int i = 0; i < n; ++i) { // @8
            prefix[i + 1] = prefix[i] + nums[i]; // @9
        }
        vector<int> stack = vector<int>(); // @11
        long long best = 0LL; // @12
        for (int right = 0; right < n + 1; ++right) { // @13
            while (int(stack.size()) > 0 && (right == n || nums[stack.back()] >= nums[right])) { // @14
                int pos = stack.back(); // @15
                stack.pop_back(); // @16
                int left = int(stack.size()) == 0 ? 0 : stack.back() + 1; // @17
                long long total = prefix[right] - prefix[left]; // @18
                best = std::max(best, total * nums[pos]); // @19
            }
            if (right < n) { // @21
                stack.push_back(right); // @22
            }
        }
        return best; // @25
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 1 到 48 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 100000000, "nums 每个值应在 0 至 100000000 之间。"s);
}
return s.maxMinProduct(nums);
