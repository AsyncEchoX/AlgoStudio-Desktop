class Solution {
public:
    int shortestSubarray(vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<long long> prefix = vector<long long>(n + 1); // @7
        deque<int> queue = deque<int>(); // @8
        queue.push_back(0); // @9
        int best = n + 1; // @10
        for (int end = 1; end < n + 1; ++end) { // @11
            prefix[end] = prefix[end - 1] + nums[end - 1]; // @12
            while (int(queue.size()) > 0 && prefix[end] - prefix[queue.front()] >= k) { // @13
                int start = queue.front(); // @14
                best = std::min(best, end - start); // @15
                queue.pop_front(); // @16
            }
            while (int(queue.size()) > 0 && prefix[queue.back()] >= prefix[end]) { // @18
                queue.pop_back(); // @19
            }
            queue.push_back(end); // @21
        }
        return best <= n ? best : -1; // @23
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 0 到 64 之间。"s);
for (int item : nums) {
    in.check(-100000 <= item && item <= 100000, "nums 每个值应在 -100000 至 100000 之间。"s);
}
in.check(1 <= k && k <= 1000000000, "k 取值为 1 至 1000000000。"s);
return s.shortestSubarray(nums, k);
