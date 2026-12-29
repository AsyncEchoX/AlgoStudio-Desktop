class Solution {
public:
    int maxSubarraySumCircular(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> prefix = vector<int>(2 * n + 1); // @7
        deque<int> queue = deque<int>(); // @8
        queue.push_back(0); // @9
        int best = nums[0]; // @10
        for (int i = 1; i < 2 * n + 1; ++i) { // @11
            prefix[i] = prefix[i - 1] + nums[(i - 1) % n]; // @12
            while (queue.front() < i - n) { // @13
                queue.pop_front(); // @14
            }
            best = std::max(best, prefix[i] - prefix[queue.front()]); // @16
            while (int(queue.size()) > 0 && prefix[queue.back()] >= prefix[i]) { // @17
                queue.pop_back(); // @18
            }
            queue.push_back(i); // @20
        }
        return best; // @22
    }
};
%%
auto nums = in.ints();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 1 到 48 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.maxSubarraySumCircular(nums);
