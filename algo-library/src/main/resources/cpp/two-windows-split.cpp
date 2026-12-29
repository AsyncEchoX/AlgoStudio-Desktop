class Solution {
public:
    int maxSumTwoNoOverlap(vector<int>& nums, int firstLen, int secondLen) { // @5
        int n = int(nums.size()); // @6
        vector<int> prefix = vector<int>(n + 1); // @7
        for (int i = 0; i < n; ++i) { // @8
            prefix[i + 1] = prefix[i] + nums[i]; // @9
        }
        vector<int> bestRight = vector<int>(n + 1); // @11
        for (int i = n - firstLen; i > -1; --i) { // @12
            int window = prefix[i + firstLen] - prefix[i]; // @13
            bestRight[i] = std::max(bestRight[i + 1], window); // @14
        }
        int bestLeft = 0; // @16
        int ans = 0; // @17
        for (int start = 0; start < n - secondLen + 1; ++start) { // @18
            int end = start + secondLen; // @19
            int current = prefix[end] - prefix[start]; // @20
            if (start >= firstLen) { // @21
                bestLeft = std::max(bestLeft, prefix[start] - prefix[start - firstLen]); // @22
                ans = std::max(ans, current + bestLeft); // @23
            }
            if (end + firstLen <= n) { // @25
                ans = std::max(ans, current + bestRight[end]); // @26
            }
        }
        return ans; // @29
    }
};
%%
auto nums = in.ints();
auto firstLen = in.num();
auto secondLen = in.num();
in.check(2 <= int(nums.size()) && int(nums.size()) <= 64, "nums 长度应在 2 到 64 之间。"s);
for (int item : nums) {
    in.check(0 <= item && item <= 100000, "nums 每个值应在 0 至 100000 之间。"s);
}
in.check(firstLen > 0 && secondLen > 0 && firstLen <= int(nums.size()) && secondLen <= int(nums.size()) - firstLen, "两段必须非空且能同时放入数组。"s);
return s.maxSumTwoNoOverlap(nums, firstLen, secondLen);
