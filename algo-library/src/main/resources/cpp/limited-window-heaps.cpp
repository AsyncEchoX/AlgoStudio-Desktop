class Solution {
public:
    int longestSubarray(vector<int>& nums, int limit) { // @5
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> high = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @6
        priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>> low = priority_queue<vector<int>, vector<vector<int>>, greater<vector<int>>>(); // @7
        int left = 0; // @8
        int best = 0; // @9
        for (int right = 0; right < int(nums.size()); ++right) { // @10
            high.push(vector<int>{~nums[right], right}); // @11
            low.push(vector<int>{nums[right], right}); // @12
            while (static_cast<long long>(~high.top()[0]) - low.top()[0] > limit) { // @13
                left += 1; // @14
                while (high.top()[1] < left) { // @15
                    high.pop(); // @16
                }
                while (low.top()[1] < left) { // @18
                    low.pop(); // @19
                }
            }
            best = std::max(best, right - left + 1); // @22
        }
        return best; // @24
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
