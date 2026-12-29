class Solution {
public:
    vector<int> sumRanges(vector<int>& nums, vector<vector<int>>& queries) { // @5
        vector<int> prefix = vector<int>(int(nums.size()) + 1); // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            prefix[i + 1] = prefix[i] + nums[i]; // @8
        }
        vector<int> ans = vector<int>(); // @10
        for (const auto& query : queries) { // @11
            int left = query[0]; // @12
            int right = query[1]; // @13
            ans.push_back(prefix[right + 1] - prefix[left]); // @14
        }
        return ans; // @16
    }
};
%%
auto nums = in.ints();
auto queries = in.grid();
in.check(1 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 1 到 64 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
in.check(int(queries.size()) <= 24, "一次最多输入 24 个区间。"s);
for (const auto& query : queries) {
    in.check(int(query.size()) == 2 && (0 <= query[0] && query[0] <= query[1] && query[1] < int(nums.size())), "每组应为合法的左右下标，且左端不超过右端。"s);
}
return s.sumRanges(nums, queries);
