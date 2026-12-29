class Solution {
public:
    int longestSubarray(vector<int>& nums, int limit) { // @5
        deque<int> high = deque<int>(); // @6
        deque<int> low = deque<int>(); // @7
        int left = 0; // @8
        int best = 0; // @9
        for (int right = 0; right < int(nums.size()); ++right) { // @10
            while (int(high.size()) > 0 && nums[high.back()] <= nums[right]) { // @11
                high.pop_back(); // @12
            }
            while (int(low.size()) > 0 && nums[low.back()] >= nums[right]) { // @14
                low.pop_back(); // @15
            }
            high.push_back(right); // @17
            low.push_back(right); // @18
            while (static_cast<long long>(nums[high.front()]) - nums[low.front()] > limit) { // @19
                if (high.front() == left) { // @20
                    high.pop_front(); // @21
                }
                if (low.front() == left) { // @23
                    low.pop_front(); // @24
                }
                left += 1; // @26
            }
            best = std::max(best, right - left + 1); // @28
        }
        return best; // @30
    }
};
%%
auto nums = in.ints();
auto limit = in.num();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 1 到 48 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
in.check(0 <= limit && limit <= 2147483647, "limit 取值为 0 至 2147483647。"s);
return s.longestSubarray(nums, limit);
