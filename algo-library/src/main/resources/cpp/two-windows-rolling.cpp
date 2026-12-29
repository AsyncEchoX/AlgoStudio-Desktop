class Solution {
public:
    int maxSumTwoNoOverlap(vector<int>& nums, int firstLen, int secondLen) { // @5
        int ab = ordered(nums, firstLen, secondLen); // @6
        int ba = ordered(nums, secondLen, firstLen); // @7
        return std::max(ab, ba); // @8
    }

    int ordered(vector<int>& nums, int leftLen, int rightLen) { // @11
        int leftSum = 0; // @12
        int rightSum = 0; // @13
        for (int j = 0; j < leftLen; ++j) { // @14
            leftSum += nums[j]; // @15
        }
        for (int j = leftLen; j < leftLen + rightLen; ++j) { // @17
            rightSum += nums[j]; // @18
        }
        int bestLeft = leftSum; // @20
        int best = leftSum + rightSum; // @21
        for (int end = leftLen + rightLen; end < int(nums.size()); ++end) { // @22
            int split = end - rightLen; // @23
            leftSum += nums[split] - nums[split - leftLen]; // @24
            bestLeft = std::max(bestLeft, leftSum); // @25
            rightSum += nums[end] - nums[split]; // @26
            best = std::max(best, bestLeft + rightSum); // @27
        }
        return best; // @29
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
