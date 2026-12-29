class Solution {
public:
    int longestArithSeqLength(vector<int>& nums) { // @5
        int best = std::min(1, int(nums.size())); // @6
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            if (int(nums.size()) - i <= best) { // @8
                break; // @9
            }
            for (int j = i + 1; j < int(nums.size()); ++j) { // @11
                long long diff = static_cast<long long>(nums[j]) - nums[i]; // @12
                int prev = nums[j]; // @13
                int length = 2; // @14
                for (int p = j + 1; p < int(nums.size()); ++p) { // @15
                    if (static_cast<long long>(nums[p]) - prev == diff) { // @16
                        length += 1; // @17
                        prev = nums[p]; // @18
                    }
                }
                best = std::max(best, length); // @21
            }
        }
        return best; // @24
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 17, "nums 长度应在 0 到 17 之间。"s);
for (int item : nums) {
    in.check(-2147483648LL <= item && item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。"s);
}
return s.longestArithSeqLength(nums);
